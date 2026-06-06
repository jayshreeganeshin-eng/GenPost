"""
GenPost - Social Media Auto-Poster & Content Generator
Main package initialization
"""

__version__ = "1.0.0"
__author__ = "GenPost Community"
__license__ = "MIT"

from .social_poster import SocialMediaManager
from .post_generator import PostGenerator
from .api_posters import TwitterAPI, FacebookAPI, InstagramAPI, LinkedInAPI, TikTokAPI
from .web_automation import TelegramBot, DiscordBot, RedditBot
from .video_generator import VideoGenerator, GoogleColabVideoGen, LocalVideoGenerator, TelegramVideoBot
from .config_manager import ConfigManager

__all__ = [
    'SocialMediaManager',
    'PostGenerator',
    'TwitterAPI',
    'FacebookAPI',
    'InstagramAPI',
    'LinkedInAPI',
    'TikTokAPI',
    'TelegramBot',
    'DiscordBot',
    'RedditBot',
    'VideoGenerator',
    'GoogleColabVideoGen',
    'LocalVideoGenerator',
    'TelegramVideoBot',
    'ConfigManager'
]
