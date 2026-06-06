"""
Social Media Manager - Main orchestrator for GenPost
Combines all modules for seamless social media posting and video generation
"""

from typing import Optional, Dict, Any, List
from datetime import datetime

from .config_manager import ConfigManager
from .post_generator import PostGenerator
from .api_posters import TwitterAPI, FacebookAPI, InstagramAPI, LinkedInAPI, TikTokAPI
from .web_automation import TelegramBot, DiscordBot, RedditBot
from .video_generator import GoogleColabVideoGen, LocalVideoGenerator, TelegramVideoBot


class SocialMediaManager:
    """Main manager class for all social media operations"""
    
    def __init__(self, config_path: str = "config.json"):
        """
        Initialize SocialMediaManager
        
        Args:
            config_path: Path to configuration file
        """
        self.config = ConfigManager(config_path)
        self.post_generator = PostGenerator()
        
        # Initialize API clients
        self.api_clients = {}
        self._initialize_api_clients()
        
        # Initialize video generators
        self.colab_gen = GoogleColabVideoGen()
        self.local_gen = LocalVideoGenerator()
    
    def _initialize_api_clients(self):
        """Initialize API clients from config"""
        # Twitter
        twitter_key = self.config.get_api_key("twitter")
        if twitter_key:
            try:
                self.api_clients["twitter"] = TwitterAPI(
                    api_key=twitter_key,
                    api_secret=self.config.get("api_keys.twitter_secret", ""),
                    access_token=self.config.get("api_keys.twitter_access_token", ""),
                    access_token_secret=self.config.get("api_keys.twitter_access_token_secret", "")
                )
            except Exception as e:
                print(f"Warning: Could not initialize Twitter API: {e}")
        
        # Facebook
        facebook_token = self.config.get_api_key("facebook")
        if facebook_token:
            try:
                self.api_clients["facebook"] = FacebookAPI(
                    access_token=facebook_token,
                    page_id=self.config.get("facebook.page_id")
                )
            except Exception as e:
                print(f"Warning: Could not initialize Facebook API: {e}")
        
        # Instagram
        instagram_token = self.config.get_api_key("instagram")
        if instagram_token:
            try:
                self.api_clients["instagram"] = InstagramAPI(
                    access_token=instagram_token,
                    instagram_business_account_id=self.config.get("instagram.business_account_id", "")
                )
            except Exception as e:
                print(f"Warning: Could not initialize Instagram API: {e}")
        
        # LinkedIn
        linkedin_token = self.config.get_api_key("linkedin")
        if linkedin_token:
            try:
                self.api_clients["linkedin"] = LinkedInAPI(access_token=linkedin_token)
            except Exception as e:
                print(f"Warning: Could not initialize LinkedIn API: {e}")
    
    def generate_post(
        self,
        topic: str,
        platform: str = "twitter",
        tone: str = "friendly",
        content: Optional[str] = None,
        include_hashtags: bool = True
    ) -> str:
        """
        Generate a post for any platform
        
        Args:
            topic: Main topic
            platform: Target platform
            tone: Post tone
            content: Specific content (optional)
            include_hashtags: Whether to include hashtags
            
        Returns:
            Generated post text
        """
        return self.post_generator.generate_post(
            topic=topic,
            platform=platform,
            tone=tone,
            content=content,
            include_hashtags=include_hashtags
        )
    
    def post_with_api(
        self,
        platform: str,
        content: str,
        api_key: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Post to platform using API
        
        Args:
            platform: Platform name
            content: Content to post
            api_key: API key (optional, uses config if not provided)
            **kwargs: Additional platform-specific arguments
            
        Returns:
            Posting result
        """
        # Use provided API key or get from config
        if api_key:
            self.config.set_api_key(platform, api_key)
            self._initialize_api_clients()
        
        if platform not in self.api_clients:
            return {
                "success": False,
                "error": f"No API client configured for {platform}. Please add API key to config."
            }
        
        client = self.api_clients[platform]
        
        try:
            result = client.post(content, **kwargs)
            return result
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def post_without_api(
        self,
        platform: str,
        content: str,
        credentials: Dict[str, str],
        **kwargs
    ) -> Dict[str, Any]:
        """
        Post to platform without official API (using bots/automation)
        
        Args:
            platform: Platform name
            content: Content to post
            credentials: Platform credentials
            **kwargs: Additional arguments
            
        Returns:
            Posting result
        """
        if platform == "telegram":
            bot_token = credentials.get("bot_token")
            chat_id = credentials.get("chat_id")
            
            if not bot_token or not chat_id:
                return {"success": False, "error": "Missing bot_token or chat_id"}
            
            bot = TelegramBot(bot_token)
            return bot.send_message(chat_id, content)
        
        elif platform == "discord":
            bot_token = credentials.get("bot_token")
            channel_id = credentials.get("channel_id")
            
            if not bot_token or not channel_id:
                return {"success": False, "error": "Missing bot_token or channel_id"}
            
            bot = DiscordBot(bot_token)
            return bot.send_message(channel_id, content)
        
        elif platform == "reddit":
            client_id = credentials.get("client_id")
            client_secret = credentials.get("client_secret")
            user_agent = credentials.get("user_agent", "GenPost Bot")
            subreddit = credentials.get("subreddit")
            
            if not all([client_id, client_secret, subreddit]):
                return {"success": False, "error": "Missing required credentials"}
            
            bot = RedditBot(client_id, client_secret, user_agent)
            return bot.post_submission(subreddit, title=content[:100], content=content)
        
        else:
            return {
                "success": False,
                "error": f"Platform {platform} not supported for non-API posting"
            }
    
    def generate_video(
        self,
        method: str = "google_colab",
        script: str = "",
        images: Optional[List[str]] = None,
        audio: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Generate video using specified method
        
        Args:
            method: Generation method (google_colab, local, telegram)
            script: Video script
            images: List of image paths
            audio: Audio file path
            **kwargs: Additional arguments
            
        Returns:
            Video generation result
        """
        images = images or []
        
        if method == "google_colab":
            notebook_path = self.colab_gen.create_notebook(
                script=script,
                images=images,
                **kwargs
            )
            return self.colab_gen.generate_from_colab(notebook_path)
        
        elif method == "local":
            return self.local_gen.create_video(
                images=images,
                audio=audio,
                **kwargs
            )
        
        elif method == "telegram":
            bot_token = kwargs.get("bot_token", self.config.get("telegram.bot_token"))
            if not bot_token:
                return {"success": False, "error": "Telegram bot token required"}
            
            tg_video_bot = TelegramVideoBot(bot_token)
            return tg_video_bot.start_video_generation(
                user_id=kwargs.get("user_id"),
                template=kwargs.get("template", "slideshow"),
                images=images,
                caption=script
            )
        
        else:
            return {
                "success": False,
                "error": f"Unknown video generation method: {method}"
            }
    
    def schedule_post(
        self,
        platform: str,
        content: str,
        scheduled_time: datetime,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Schedule a post for future publishing
        
        Args:
            platform: Platform name
            content: Content to post
            scheduled_time: When to post
            **kwargs: Additional arguments
            
        Returns:
            Scheduling result
        """
        # Prepare the post
        scheduled_data = self.post_generator.schedule_post_content(
            topic="scheduled",
            platform=platform,
            scheduled_time=scheduled_time
        )
        scheduled_data["content"] = content
        
        # In a real implementation, you'd save this to a database
        # and have a scheduler check for posts to publish
        return {
            "success": True,
            "message": f"Post scheduled for {scheduled_time}",
            "scheduled_data": scheduled_data
        }
    
    def generate_batch_posts(
        self,
        topics: List[str],
        platforms: List[str],
        count: int = 1,
        **kwargs
    ) -> Dict[str, List[str]]:
        """
        Generate multiple posts at once
        
        Args:
            topics: List of topics
            platforms: List of platforms
            count: Posts per topic/platform
            **kwargs: Additional arguments
            
        Returns:
            Dictionary of posts by platform
        """
        return self.post_generator.generate_batch_posts(
            topics=topics,
            platforms=platforms,
            count=count,
            **kwargs
        )
    
    def cross_post(
        self,
        content: str,
        platforms: List[str],
        **kwargs
    ) -> Dict[str, Dict[str, Any]]:
        """
        Post same content to multiple platforms
        
        Args:
            content: Content to post
            platforms: List of platforms
            **kwargs: Additional arguments
            
        Returns:
            Results for each platform
        """
        results = {}
        
        for platform in platforms:
            # Try API first
            if platform in self.api_clients:
                result = self.post_with_api(platform, content, **kwargs)
            else:
                result = {
                    "success": False,
                    "error": f"No API configured for {platform}"
                }
            
            results[platform] = result
        
        return results
    
    def get_platform_status(self) -> Dict[str, bool]:
        """Get status of all platform connections"""
        status = {}
        
        for platform, client in self.api_clients.items():
            try:
                authenticated = client.authenticate()
                status[platform] = authenticated
            except:
                status[platform] = False
        
        return status
