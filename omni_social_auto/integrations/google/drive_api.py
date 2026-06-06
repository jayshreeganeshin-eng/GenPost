"""
OMNI SOCIAL AUTO - Google Drive Integration
Free tier integration for storing videos, images, logs, and backups
"""

import os
import io
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any
import json

try:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload
    from googleapiclient.errors import HttpError
    GOOGLE_AVAILABLE = True
except ImportError:
    GOOGLE_AVAILABLE = False

from omni_social_auto.utils.logger import logger


class GoogleDriveAPI:
    """Google Drive integration for free cloud storage"""
    
    SCOPES = ['https://www.googleapis.com/auth/drive.file']
    
    def __init__(self, credentials_file: str = None):
        self.creds = None
        self.service = None
        self.credentials_file = credentials_file
        self.folder_id = None
        
        if not GOOGLE_AVAILABLE:
            logger.warning("Google API libraries not installed. Install with: pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib")
            return
    
    def authenticate(self) -> bool:
        """Authenticate with Google Drive"""
        if not GOOGLE_AVAILABLE:
            return False
        
        try:
            if os.path.exists('token.json'):
                self.creds = Credentials.from_authorized_user_file('token.json', self.SCOPES)
            
            if not self.creds or not self.creds.valid:
                if self.creds and self.creds.expired and self.creds.refresh_token:
                    self.creds.refresh(Request())
                else:
                    if not self.credentials_file:
                        logger.error("No credentials file provided")
                        return False
                    
                    flow = InstalledAppFlow.from_client_secrets_file(
                        self.credentials_file, self.SCOPES)
                    self.creds = flow.run_local_server(port=0)
                
                with open('token.json', 'w') as token:
                    token.write(self.creds.to_json())
            
            self.service = build('drive', 'v3', credentials=self.creds)
            logger.info("✅ Google Drive authenticated successfully")
            return True
            
        except Exception as e:
            logger.error(f"❌ Google Drive authentication failed: {e}")
            return False
    
    def create_folder(self, folder_name: str, parent_id: str = None) -> Optional[str]:
        """Create a folder in Google Drive"""
        if not self.service:
            return None
        
        try:
            file_metadata = {
                'name': folder_name,
                'mimeType': 'application/vnd.google-apps.folder'
            }
            
            if parent_id:
                file_metadata['parents'] = [parent_id]
            
            folder = self.service.files().create(body=file_metadata, fields='id').execute()
            folder_id = folder.get('id')
            logger.info(f"✅ Created folder: {folder_name} (ID: {folder_id})")
            return folder_id
            
        except HttpError as error:
            logger.error(f"❌ Error creating folder: {error}")
            return None
    
    def upload_file(self, file_path: str, folder_id: str = None, description: str = "") -> Optional[str]:
        """Upload a file to Google Drive"""
        if not self.service:
            return None
        
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                logger.error(f"File not found: {file_path}")
                return None
            
            file_metadata = {'name': file_path.name}
            if folder_id:
                file_metadata['parents'] = [folder_id]
            if description:
                file_metadata['description'] = description
            
            media = MediaFileUpload(str(file_path), resumable=True)
            
            file = self.service.files().create(
                body=file_metadata,
                media_body=media,
                fields='id, webViewLink'
            ).execute()
            
            file_id = file.get('id')
            file_url = file.get('webViewLink')
            
            logger.info(f"✅ Uploaded: {file_path.name} (ID: {file_id})")
            logger.info(f"🔗 View link: {file_url}")
            
            return file_id
            
        except HttpError as error:
            logger.error(f"❌ Error uploading file: {error}")
            return None
    
    def download_file(self, file_id: str, destination_path: str = None) -> bool:
        """Download a file from Google Drive"""
        if not self.service:
            return False
        
        try:
            request = self.service.files().get_media(fileId=file_id)
            
            if not destination_path:
                file_info = self.service.files().get(fileId=file_id, fields='name').execute()
                destination_path = file_info.get('name')
            
            fh = io.FileIO(destination_path, 'wb')
            downloader = MediaIoBaseDownload(fh, request)
            
            done = False
            while done is False:
                status, done = downloader.next_chunk()
                logger.info(f"Download progress: {int(status.progress() * 100)}%")
            
            logger.info(f"✅ Downloaded to: {destination_path}")
            return True
            
        except HttpError as error:
            logger.error(f"❌ Error downloading file: {error}")
            return False
    
    def list_files(self, folder_id: str = None, query: str = None) -> List[Dict[str, Any]]:
        """List files in Google Drive"""
        if not self.service:
            return []
        
        try:
            if folder_id:
                query = f"'{folder_id}' in parents and trashed=false"
            elif query:
                query = f"{query} and trashed=false"
            else:
                query = "trashed=false"
            
            results = self.service.files().list(
                q=query,
                pageSize=100,
                fields="files(id, name, mimeType, size, createdTime, webViewLink)"
            ).execute()
            
            files = results.get('files', [])
            logger.info(f"Found {len(files)} files")
            return files
            
        except HttpError as error:
            logger.error(f"❌ Error listing files: {error}")
            return []
    
    def backup_directory(self, dir_path: str, folder_name: str = None) -> Optional[str]:
        """Backup an entire directory to Google Drive"""
        if not self.service:
            return None
        
        try:
            dir_path = Path(dir_path)
            if not dir_path.exists():
                logger.error(f"Directory not found: {dir_path}")
                return None
            
            if not folder_name:
                folder_name = f"Backup_{dir_path.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            # Create main folder
            main_folder_id = self.create_folder(folder_name)
            if not main_folder_id:
                return None
            
            # Upload all files
            uploaded_count = 0
            for file_path in dir_path.rglob("*"):
                if file_path.is_file():
                    # Create subfolder structure
                    relative_path = file_path.relative_to(dir_path)
                    current_folder_id = main_folder_id
                    
                    # Create subfolders if needed
                    for parent in relative_path.parents[:-1]:
                        folder_name_sub = parent.name
                        # Check if folder exists
                        folders = self.list_files(folder_id=current_folder_id, 
                                                 query=f"name='{folder_name_sub}' and mimeType='application/vnd.google-apps.folder'")
                        if folders:
                            current_folder_id = folders[0]['id']
                        else:
                            current_folder_id = self.create_folder(folder_name_sub, current_folder_id)
                    
                    # Upload file
                    self.upload_file(str(file_path), current_folder_id)
                    uploaded_count += 1
            
            logger.info(f"✅ Backup complete: {uploaded_count} files uploaded to {folder_name}")
            return main_folder_id
            
        except Exception as e:
            logger.error(f"❌ Backup failed: {e}")
            return None
    
    def share_file(self, file_id: str, email: str, role: str = 'reader') -> bool:
        """Share a file with someone"""
        if not self.service:
            return False
        
        try:
            permission = {
                'type': 'user',
                'role': role,
                'emailAddress': email
            }
            
            self.service.permissions().create(
                fileId=file_id,
                body=permission
            ).execute()
            
            logger.info(f"✅ Shared file {file_id} with {email}")
            return True
            
        except HttpError as error:
            logger.error(f"❌ Error sharing file: {error}")
            return False


# Initialize instance
drive_api = GoogleDriveAPI()
