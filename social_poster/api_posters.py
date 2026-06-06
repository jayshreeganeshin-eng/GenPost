"""
API Posters Module
Handles posting to social media platforms using official APIs
"""

import requests
from typing import Optional, Dict, Any, List
from abc import ABC, abstractmethod


class BaseAPI(ABC):
    """Base class for all API posters"""
    
    def __init__(self, api_key: str, api_secret: Optional[str] = None):
        """
        Initialize base API
        
        Args:
            api_key: API key for the platform
            api_secret: API secret (optional)
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = ""
        self.session = requests.Session()
    
    @abstractmethod
    def post(self, content: str, **kwargs) -> Dict[str, Any]:
        """Post content to the platform"""
        pass
    
    @abstractmethod
    def authenticate(self) -> bool:
        """Authenticate with the platform"""
        pass


class TwitterAPI(BaseAPI):
    """Twitter/X API integration"""
    
    def __init__(self, api_key: str, api_secret: str, access_token: str, access_token_secret: str):
        """
        Initialize Twitter API
        
        Args:
            api_key: Twitter API key
            api_secret: Twitter API secret
            access_token: Twitter access token
            access_token_secret: Twitter access token secret
        """
        super().__init__(api_key, api_secret)
        self.access_token = access_token
        self.access_token_secret = access_token_secret
        self.base_url = "https://api.twitter.com/2"
    
    def authenticate(self) -> bool:
        """Authenticate with Twitter API"""
        try:
            # OAuth 1.0a authentication
            response = self.session.get(
                f"{self.base_url}/users/me",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                }
            )
            return response.status_code == 200
        except Exception as e:
            print(f"Twitter authentication failed: {e}")
            return False
    
    def post(self, content: str, media_ids: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Post a tweet
        
        Args:
            content: Tweet text
            media_ids: Optional list of media IDs
            
        Returns:
            Response from Twitter API
        """
        payload = {"text": content}
        
        if media_ids:
            payload["media"] = {"media_ids": media_ids}
        
        try:
            response = self.session.post(
                f"{self.base_url}/tweets",
                json=payload,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                }
            )
            
            return {
                "success": response.status_code == 201,
                "response": response.json(),
                "status_code": response.status_code
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "status_code": 500
            }
    
    def post_thread(self, tweets: List[str]) -> Dict[str, Any]:
        """Post a thread of tweets"""
        results = []
        
        for i, tweet in enumerate(tweets):
            if i > 0:
                tweet = f"{tweet} ({i+1}/{len(tweets)})"
            
            result = self.post(tweet)
            results.append(result)
            
            if not result["success"]:
                break
        
        return {
            "success": all(r["success"] for r in results),
            "results": results
        }


class FacebookAPI(BaseAPI):
    """Facebook Graph API integration"""
    
    def __init__(self, access_token: str, page_id: Optional[str] = None):
        """
        Initialize Facebook API
        
        Args:
            access_token: Facebook access token
            page_id: Facebook page ID (optional, for page posts)
        """
        super().__init__(access_token)
        self.page_id = page_id
        self.base_url = "https://graph.facebook.com/v18.0"
    
    def authenticate(self) -> bool:
        """Authenticate with Facebook API"""
        try:
            response = self.session.get(
                f"{self.base_url}/me",
                params={"access_token": self.api_key}
            )
            return response.status_code == 200
        except Exception as e:
            print(f"Facebook authentication failed: {e}")
            return False
    
    def post(self, content: str, photo_url: Optional[str] = None) -> Dict[str, Any]:
        """
        Post to Facebook
        
        Args:
            content: Post content
            photo_url: Optional photo URL
            
        Returns:
            Response from Facebook API
        """
        endpoint = f"{self.base_url}/{self.page_id or 'me'}/feed"
        
        payload = {
            "message": content,
            "access_token": self.api_key
        }
        
        if photo_url:
            payload["link"] = photo_url
        
        try:
            response = self.session.post(endpoint, data=payload)
            
            return {
                "success": response.status_code == 200,
                "response": response.json(),
                "status_code": response.status_code
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "status_code": 500
            }


class InstagramAPI(BaseAPI):
    """Instagram Graph API integration"""
    
    def __init__(self, access_token: str, instagram_business_account_id: str):
        """
        Initialize Instagram API
        
        Args:
            access_token: Instagram access token
            instagram_business_account_id: Instagram Business Account ID
        """
        super().__init__(access_token)
        self.instagram_business_account_id = instagram_business_account_id
        self.base_url = "https://graph.facebook.com/v18.0"
    
    def authenticate(self) -> bool:
        """Authenticate with Instagram API"""
        try:
            response = self.session.get(
                f"{self.base_url}/{self.instagram_business_account_id}",
                params={"access_token": self.api_key}
            )
            return response.status_code == 200
        except Exception as e:
            print(f"Instagram authentication failed: {e}")
            return False
    
    def post(self, caption: str, image_url: str) -> Dict[str, Any]:
        """
        Post to Instagram
        
        Args:
            caption: Post caption
            image_url: URL of the image to post
            
        Returns:
            Response from Instagram API
        """
        try:
            # Step 1: Create media container
            container_response = self.session.post(
                f"{self.base_url}/{self.instagram_business_account_id}/media",
                data={
                    "image_url": image_url,
                    "caption": caption,
                    "access_token": self.api_key
                }
            )
            
            if container_response.status_code != 200:
                return {
                    "success": False,
                    "error": container_response.text,
                    "status_code": container_response.status_code
                }
            
            container_id = container_response.json()["id"]
            
            # Step 2: Publish the container
            publish_response = self.session.post(
                f"{self.base_url}/{self.instagram_business_account_id}/media_publish",
                data={
                    "creation_id": container_id,
                    "access_token": self.api_key
                }
            )
            
            return {
                "success": publish_response.status_code == 200,
                "response": publish_response.json(),
                "status_code": publish_response.status_code
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "status_code": 500
            }


class LinkedInAPI(BaseAPI):
    """LinkedIn API integration"""
    
    def __init__(self, access_token: str, person_urn: Optional[str] = None):
        """
        Initialize LinkedIn API
        
        Args:
            access_token: LinkedIn access token
            person_urn: LinkedIn Person URN (optional)
        """
        super().__init__(access_token)
        self.person_urn = person_urn
        self.base_url = "https://api.linkedin.com/v2"
    
    def authenticate(self) -> bool:
        """Authenticate with LinkedIn API"""
        try:
            response = self.session.get(
                f"{self.base_url}/me",
                headers={"Authorization": f"Bearer {self.api_key}"}
            )
            return response.status_code == 200
        except Exception as e:
            print(f"LinkedIn authentication failed: {e}")
            return False
    
    def post(self, content: str, title: str = "Shared via GenPost") -> Dict[str, Any]:
        """
        Post to LinkedIn
        
        Args:
            content: Post content
            title: Post title
            
        Returns:
            Response from LinkedIn API
        """
        if not self.person_urn:
            # Get person URN
            me_response = self.session.get(
                f"{self.base_url}/me",
                headers={"Authorization": f"Bearer {self.api_key}"}
            )
            self.person_urn = me_response.json()["id"]
        
        payload = {
            "author": f"urn:li:person:{self.person_urn}",
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": content
                    },
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/ugcPosts",
                json=payload,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                    "X-Restli-Protocol-Version": "2.0.0"
                }
            )
            
            return {
                "success": response.status_code == 201,
                "response": response.json(),
                "status_code": response.status_code
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "status_code": 500
            }


class TikTokAPI(BaseAPI):
    """TikTok API integration"""
    
    def __init__(self, client_key: str, client_secret: str, access_token: str):
        """
        Initialize TikTok API
        
        Args:
            client_key: TikTok client key
            client_secret: TikTok client secret
            access_token: TikTok access token
        """
        super().__init__(client_key, client_secret)
        self.access_token = access_token
        self.base_url = "https://open.tiktokapis.com/v2"
    
    def authenticate(self) -> bool:
        """Authenticate with TikTok API"""
        try:
            response = self.session.get(
                f"{self.base_url}/user/info/",
                headers={"Authorization": f"Bearer {self.access_token}"},
                params={"fields": "open_id,display_name"}
            )
            return response.status_code == 200
        except Exception as e:
            print(f"TikTok authentication failed: {e}")
            return False
    
    def post(self, video_path: str, description: str) -> Dict[str, Any]:
        """
        Post video to TikTok
        
        Args:
            video_path: Path to video file
            description: Video description
            
        Returns:
            Response from TikTok API
        """
        # Note: TikTok requires video upload through their specific flow
        # This is a simplified version
        try:
            # Step 1: Initiate upload
            init_response = self.session.post(
                f"{self.base_url}/post/publish/video/init/",
                headers={"Authorization": f"Bearer {self.access_token}"},
                json={
                    "post_info": {
                        "title": description,
                        "privacy_level": "PUBLIC_TO_EVERYONE",
                        "disable_duet": False,
                        "disable_comment": False,
                        "disable_stitch": False
                    }
                }
            )
            
            if init_response.status_code != 200:
                return {
                    "success": False,
                    "error": init_response.text,
                    "status_code": init_response.status_code
                }
            
            upload_url = init_response.json()["data"]["upload_url"]
            publish_id = init_response.json()["data"]["publish_id"]
            
            # Step 2: Upload video (simplified)
            with open(video_path, 'rb') as f:
                upload_response = self.session.put(upload_url, data=f)
            
            # Step 3: Complete upload
            complete_response = self.session.post(
                f"{self.base_url}/post/publish/video/fetch/",
                headers={"Authorization": f"Bearer {self.access_token}"},
                json={"publish_id": publish_id}
            )
            
            return {
                "success": complete_response.status_code == 200,
                "response": complete_response.json(),
                "status_code": complete_response.status_code
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "status_code": 500
            }
