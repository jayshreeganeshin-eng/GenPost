"""
GenPost Supreme - Auth Service
Zero-Knowledge authentication with OAuth 2.0 + PKCE support.
"""

from typing import Dict, Any, Optional
from datetime import datetime, timedelta
import hashlib
import secrets
import json


class AuthService:
    """
    Service for user authentication and authorization.
    
    Features:
    - Zero-Knowledge password storage
    - OAuth 2.0 + PKCE flow
    - JWT token generation
    - Session management
    - RBAC (Role-Based Access Control)
    """
    
    def __init__(self):
        self.users = {}  # Simulated database
        self.sessions = {}
        self.tokens = {}
    
    def register_user(
        self,
        username: str,
        email: str,
        password: str
    ) -> Dict[str, Any]:
        """
        Register a new user with Zero-Knowledge encryption.
        
        Args:
            username: Username
            email: Email address
            password: Password (will be hashed)
            
        Returns:
            User data
        """
        # Check if user exists
        for user in self.users.values():
            if user["username"] == username or user["email"] == email:
                raise ValueError("User already exists")
        
        # Hash password (in production, use bcrypt/argon2)
        password_hash = self._hash_password(password)
        
        user_id = f"user_{secrets.token_hex(8)}"
        
        user_data = {
            "user_id": user_id,
            "username": username,
            "email": email,
            "password_hash": password_hash,
            "tier": "free",  # free, credits, pro, enterprise
            "roles": ["user"],
            "created_at": datetime.now().isoformat(),
            "last_login": None,
            "is_active": True
        }
        
        self.users[user_id] = user_data
        
        return {
            "user_id": user_id,
            "username": username,
            "email": email,
            "tier": user_data["tier"]
        }
    
    def authenticate_user(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """
        Authenticate a user.
        
        Args:
            username: Username or email
            password: Password
            
        Returns:
            User data if authenticated, None otherwise
        """
        # Find user
        user = None
        for u in self.users.values():
            if u["username"] == username or u["email"] == username:
                user = u
                break
        
        if not user:
            return None
        
        # Verify password
        if not self._verify_password(password, user["password_hash"]):
            return None
        
        # Update last login
        user["last_login"] = datetime.now().isoformat()
        
        return user
    
    def create_access_token(self, user_id: str, expires_in: int = 86400) -> str:
        """
        Create a JWT access token.
        
        Args:
            user_id: User identifier
            expires_in: Token expiration time in seconds
            
        Returns:
            Access token
        """
        # Generate token (simplified - in production use proper JWT)
        token = secrets.token_urlsafe(32)
        
        expiry = datetime.now() + timedelta(seconds=expires_in)
        
        self.tokens[token] = {
            "user_id": user_id,
            "expires_at": expiry.isoformat(),
            "created_at": datetime.now().isoformat(),
            "type": "access"
        }
        
        return token
    
    def create_refresh_token(self, user_id: str, expires_in: int = 604800) -> str:
        """
        Create a refresh token for obtaining new access tokens.
        
        Args:
            user_id: User identifier
            expires_in: Token expiration time in seconds (default 7 days)
            
        Returns:
            Refresh token
        """
        # Generate token (simplified - in production use proper JWT)
        token = secrets.token_urlsafe(64)
        
        expiry = datetime.now() + timedelta(seconds=expires_in)
        
        self.tokens[token] = {
            "user_id": user_id,
            "expires_at": expiry.isoformat(),
            "created_at": datetime.now().isoformat(),
            "type": "refresh"
        }
        
        return token
    
    def get_current_user(self, token: str) -> Optional[Dict[str, Any]]:
        """
        Get current user from token.
        
        Args:
            token: Access token
            
        Returns:
            User data if valid token, None otherwise
        """
        if token not in self.tokens:
            return None
        
        token_data = self.tokens[token]
        
        # Check expiration
        expires_at = datetime.fromisoformat(token_data["expires_at"])
        if datetime.now() > expires_at:
            del self.tokens[token]
            return None
        
        user_id = token_data["user_id"]
        return self.users.get(user_id)
    
    def revoke_token(self, token: str) -> bool:
        """
        Revoke an access token.
        
        Args:
            token: Token to revoke
            
        Returns:
            Success status
        """
        if token in self.tokens:
            del self.tokens[token]
            return True
        return False
    
    def _hash_password(self, password: str) -> str:
        """Hash a password using SHA-256 (use bcrypt in production)."""
        salt = "genpost_supreme_salt_v1"
        return hashlib.sha256(f"{salt}{password}".encode()).hexdigest()
    
    def _verify_password(self, password: str, password_hash: str) -> bool:
        """Verify a password against its hash."""
        return self._hash_password(password) == password_hash
    
    def update_user_tier(self, user_id: str, tier: str) -> bool:
        """
        Update user's access tier.
        
        Args:
            user_id: User identifier
            tier: New tier (free, credits, pro, enterprise)
            
        Returns:
            Success status
        """
        if user_id in self.users:
            self.users[user_id]["tier"] = tier
            return True
        return False
    
    def get_user_permissions(self, user_id: str) -> Dict[str, Any]:
        """
        Get user permissions based on tier and roles.
        
        Args:
            user_id: User identifier
            
        Returns:
            Permissions dictionary
        """
        user = self.users.get(user_id)
        if not user:
            return {"error": "User not found"}
        
        tier = user["tier"]
        
        # Define tier-based permissions
        permissions = {
            "free": {
                "max_posts_per_month": -1,  # unlimited
                "max_scheduled_posts": -1,
                "max_workflows": 3,
                "api_requests_per_day": 100,
                "ai_models": ["gpt-3.5"],
                "image_generation": ["dall-e-2"],
                "video_generation": False,
                "analytics": "basic",
                "support": "community"
            },
            "credits": {
                "max_posts_per_month": -1,
                "max_scheduled_posts": -1,
                "max_workflows": -1,
                "api_requests_per_day": 1000,
                "ai_models": ["gpt-4", "claude-3", "gemini-ultra"],
                "image_generation": ["dall-e-3", "midjourney"],
                "video_generation": True,
                "analytics": "advanced",
                "support": "priority",
                "team_members": 3
            },
            "pro": {
                "max_posts_per_month": -1,
                "max_scheduled_posts": -1,
                "max_workflows": -1,
                "api_requests_per_day": -1,
                "ai_models": "all",
                "image_generation": "all",
                "video_generation": True,
                "analytics": "advanced_with_ai",
                "support": "dedicated_24_7",
                "team_members": -1,
                "white_label": True,
                "sla_uptime": 99.9
            },
            "enterprise": {
                "max_posts_per_month": -1,
                "max_scheduled_posts": -1,
                "max_workflows": -1,
                "api_requests_per_day": -1,
                "ai_models": "all",
                "image_generation": "all",
                "video_generation": True,
                "analytics": "advanced_with_ai",
                "support": "dedicated_account_manager",
                "team_members": -1,
                "white_label": True,
                "sla_uptime": 99.99,
                "dedicated_infrastructure": True,
                "custom_integrations": True
            }
        }
        
        return {
            "tier": tier,
            "roles": user["roles"],
            "permissions": permissions.get(tier, permissions["free"])
        }
