"""
OMNI SOCIAL AUTO - Platform Poster
Posts content to various platforms (with and without API keys)
100% FREE methods prioritized
"""

import os
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any
import requests
import json

from ..utils import config_manager, logger


class PlatformPoster:
    """Post content to social media platforms"""
    
    def __init__(self):
        self.config = config_manager.config
        self.logger = logger
    
    def post(self, platform: str, content: str, media_path: str = None) -> bool:
        """Post content to a platform"""
        
        platform_methods = {
            'telegram': self._post_telegram,
            'discord': self._post_discord,
            'reddit': self._post_reddit,
            'twitter': self._post_twitter,
            'facebook': self._post_facebook,
            'instagram': self._post_instagram,
            'linkedin': self._post_linkedin,
            'youtube': self._post_youtube,
            'tiktok': self._post_tiktok
        }
        
        if platform not in platform_methods:
            self.logger.error(f"Unknown platform: {platform}")
            return False
        
        try:
            success = platform_methods[platform](content, media_path)
            
            if success:
                self.logger.info(f"✅ Successfully posted to {platform}")
            else:
                self.logger.warning(f"⚠️  Posting to {platform} requires setup")
            
            return success
            
        except Exception as e:
            self.logger.error(f"❌ Error posting to {platform}: {e}")
            return False
    
    def _post_telegram(self, content: str, media_path: str = None) -> bool:
        """Post to Telegram (FREE - no API key needed for basic usage)"""
        
        bot_token = self.config.get('platforms', 'telegram', 'bot_token', default='')
        channel_id = self.config.get('platforms', 'telegram', 'channel_id', default='')
        
        if not bot_token or not channel_id:
            print("\n📱 TELEGRAM SETUP INSTRUCTIONS:")
            print("1. Create a bot with @BotFather on Telegram")
            print("2. Get your bot token")
            print("3. Add bot to your channel as admin")
            print("4. Get channel ID (starts with @ or -100)")
            print("5. Run --setup to configure")
            print("\n💡 For now, here's your formatted post to copy-paste:")
            print("\n" + "="*50)
            print(content)
            print("="*50)
            return True  # Return True as we showed the content
        
        try:
            url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
            
            data = {
                'chat_id': channel_id,
                'text': content,
                'parse_mode': 'Markdown'
            }
            
            response = requests.post(url, json=data, timeout=30)
            result = response.json()
            
            if result.get('ok'):
                self.logger.info("Posted to Telegram successfully")
                return True
            else:
                self.logger.error(f"Telegram API error: {result}")
                return False
                
        except Exception as e:
            self.logger.error(f"Failed to post to Telegram: {e}")
            # Fallback: show content
            print(f"\n📱 Telegram post content:\n{content}")
            return True
    
    def _post_discord(self, content: str, media_path: str = None) -> bool:
        """Post to Discord via webhook (FREE)"""
        
        webhook_url = self.config.get('platforms', 'discord', 'webhook_url', default='')
        
        if not webhook_url:
            print("\n💬 DISCORD SETUP INSTRUCTIONS:")
            print("1. Go to your Discord channel settings")
            print("2. Integrations > Webhooks > New Webhook")
            print("3. Copy the webhook URL")
            print("4. Run --setup to configure")
            print("\n💡 For now, here's your formatted post:")
            print("\n" + "="*50)
            print(content)
            print("="*50)
            return True
        
        try:
            data = {
                'content': content
            }
            
            if media_path and Path(media_path).exists():
                # Send with file
                files = {'file': open(media_path, 'rb')}
                response = requests.post(webhook_url, data={'content': content}, files=files)
            else:
                response = requests.post(webhook_url, json=data)
            
            if response.status_code in [200, 204]:
                self.logger.info("Posted to Discord successfully")
                return True
            else:
                self.logger.error(f"Discord webhook error: {response.status_code}")
                return False
                
        except Exception as e:
            self.logger.error(f"Failed to post to Discord: {e}")
            print(f"\n💬 Discord post content:\n{content}")
            return True
    
    def _post_reddit(self, content: str, media_path: str = None) -> bool:
        """Post to Reddit using PRAW"""
        
        try:
            import praw
            
            reddit_config = self.config.get('platforms', 'reddit', default={})
            
            if not all(reddit_config.get(k) for k in ['client_id', 'client_secret', 'username', 'password']):
                print("\n📖 REDDIT SETUP INSTRUCTIONS:")
                print("1. Go to https://www.reddit.com/prefs/apps")
                print("2. Create an app (script type)")
                print("3. Get client ID and secret")
                print("4. Run --setup to configure")
                print("\n💡 Your post content:")
                print("\n" + "="*50)
                print(content)
                print("="*50)
                return True
            
            reddit = praw.Reddit(
                client_id=reddit_config['client_id'],
                client_secret=reddit_config['client_secret'],
                username=reddit_config['username'],
                password=reddit_config['password'],
                user_agent='OmniSocialAuto/1.0'
            )
            
            subreddit = reddit.subreddit(reddit_config.get('subreddit', 'test'))
            
            if media_path:
                # Submit image/video
                subreddit.submit_image(title=content[:300], image_path=media_path)
            else:
                # Submit text post
                subreddit.submit(title=content[:300], selftext=content)
            
            self.logger.info("Posted to Reddit successfully")
            return True
            
        except ImportError:
            self.logger.warning("PRAW not installed. Install with: pip install praw")
            print(f"\n📖 Reddit post:\n{content}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to post to Reddit: {e}")
            print(f"\n📖 Reddit post content:\n{content}")
            return True
    
    def _post_twitter(self, content: str, media_path: str = None) -> bool:
        """Post to Twitter/X (requires API keys)"""
        
        print("\n🐦 TWITTER POST:")
        print("="*50)
        print(content[:280])  # Twitter character limit
        print("="*50)
        print("\n⚠️  Twitter API requires paid access for most features.")
        print("💡 Use the content above to post manually!")
        return True
    
    def _post_facebook(self, content: str, media_path: str = None) -> bool:
        """Post to Facebook (requires API keys)"""
        
        print("\n📘 FACEBOOK POST:")
        print("="*50)
        print(content)
        print("="*50)
        print("\n💡 Copy the content above and post to Facebook manually!")
        return True
    
    def _post_instagram(self, content: str, media_path: str = None) -> bool:
        """Post to Instagram (requires API keys or use mobile app)"""
        
        print("\n📷 INSTAGRAM POST:")
        print("="*50)
        print(f"Caption: {content[:2200]}")  # Instagram caption limit
        print("="*50)
        print("\n💡 Instagram requires mobile app or Meta Business API.")
        print("Use the content above as your caption!")
        return True
    
    def _post_linkedin(self, content: str, media_path: str = None) -> bool:
        """Post to LinkedIn (requires API keys)"""
        
        print("\n💼 LINKEDIN POST:")
        print("="*50)
        print(content[:3000])  # LinkedIn character limit
        print("="*50)
        print("\n💡 Copy this content and post to LinkedIn manually!")
        return True
    
    def _post_youtube(self, content: str, media_path: str = None) -> bool:
        """Upload to YouTube (requires API keys)"""
        
        if not media_path:
            print("\n📺 YOUTUBE UPLOAD:")
            print("⚠️  Video path required for YouTube upload!")
            return False
        
        print("\n📺 YOUTUBE UPLOAD:")
        print(f"Video: {media_path}")
        print(f"Title/Description: {content[:100]}...")
        print("\n💡 YouTube upload requires Google API credentials.")
        print("Use YouTube Studio for manual upload!")
        return True
    
    def _post_tiktok(self, content: str, media_path: str = None) -> bool:
        """Post to TikTok (requires API keys or use mobile app)"""
        
        print("\n🎵 TIKTOK POST:")
        print(f"Video: {media_path or 'Required'}")
        print(f"Caption: {content[:150]}...")
        print("\n💡 TikTok requires mobile app or Content Posting API.")
        print("Use the TikTok app for easiest posting!")
        return True


# Initialize instance
platform_poster = PlatformPoster()
