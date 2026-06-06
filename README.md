# GenPost - Social Media Auto-Poster & Content Generator 🚀

A comprehensive **FREE** tool for generating and posting content to social media platforms with and without API keys. Built with ❤️ for everyone!

## ✨ Features

### 🎯 Post Generation
- Generate text posts for any social media platform
- Support for images, videos, and mixed media
- AI-powered content creation (using free APIs)
- Hashtag generation and optimization
- Multi-language support

### 📱 Platform Support

#### With API Keys:
- Twitter/X
- Facebook
- Instagram
- LinkedIn
- TikTok
- Pinterest

#### Without API Keys (Web Automation):
- Telegram (via bots)
- Discord
- Reddit
- Tumblr
- Medium

### 🎬 Video Generation Methods

1. **Google Colab Integration** - Free GPU-accelerated video rendering
2. **Telegram Bots** - Automated video creation and sharing
3. **FFmpeg Online** - Browser-based video editing
4. **Canva API** - Free tier for template-based videos
5. **MoviePy** - Local video generation
6. **Pillow + OpenCV** - Image-to-video conversion

### 💰 Completely Free Philosophy
- No paid subscriptions required
- Uses free tiers of APIs
- Open-source and community-driven
- Runs entirely online or locally
- Free to free, online to online, generate to post! ❤️

## 🛠️ Installation

```bash
pip install -r requirements.txt
```

## 🚀 Quick Start

### Basic Usage

```python
from social_poster import SocialMediaManager

# Initialize
manager = SocialMediaManager()

# Generate a post
post = manager.generate_post(
    topic="AI technology",
    platform="twitter",
    tone="friendly"
)

# Post with API key
manager.post_with_api(
    platform="twitter",
    content=post,
    api_key="your_api_key"
)

# Post without API key (web automation)
manager.post_without_api(
    platform="reddit",
    content=post,
    credentials={"username": "user", "password": "pass"}
)

# Generate video
video = manager.generate_video(
    method="google_colab",
    script="Your video script here",
    images=["image1.jpg", "image2.jpg"]
)
```

### Advanced Usage

```python
# Batch posting
posts = manager.generate_batch_posts(
    topics=["AI", "Technology", "Future"],
    platforms=["twitter", "linkedin", "facebook"],
    count=5
)

# Schedule posts
manager.schedule_post(
    platform="instagram",
    content=post,
    scheduled_time="2024-01-01 12:00:00"
)

# Generate video from Colab
colab_url = manager.setup_google_colab_video_gen(
    script="Amazing video content",
    music="upbeat",
    duration=30
)
```

## 📋 Configuration

Create a `config.json` file in the root directory:

```json
{
  "api_keys": {
    "twitter": "your_twitter_api_key",
    "facebook": "your_facebook_api_key",
    "instagram": "your_instagram_api_key",
    "linkedin": "your_linkedin_api_key",
    "tiktok": "your_tiktok_api_key"
  },
  "automation": {
    "browser": "chrome",
    "headless": true,
    "delay_between_actions": 2
  },
  "video_generation": {
    "default_method": "google_colab",
    "resolution": "1080p",
    "format": "mp4",
    "fps": 30
  },
  "telegram": {
    "bot_token": "your_bot_token",
    "channel_id": "your_channel_id"
  }
}
```

## 🎬 Video Generation Examples

### Using Google Colab

```python
# Setup Colab notebook for video generation
colab_manager = GoogleColabVideoGen()
notebook_url = colab_manager.create_notebook(
    script="Welcome to our channel!",
    images=["intro.jpg", "content1.jpg", "outro.jpg"],
    music_type="energetic"
)
# Run the notebook and download the video
video_path = colab_manager.execute_and_download(notebook_url)
```

### Using Telegram Bot

```python
# Create a Telegram bot for video generation
tg_bot = TelegramVideoBot(bot_token="YOUR_BOT_TOKEN")
tg_bot.start_video_generation(
    user_id="123456789",
    template="slideshow",
    images=["img1.jpg", "img2.jpg"],
    caption="Check out this amazing video!"
)
```

### Local Video Generation

```python
# Generate video locally using MoviePy
video_gen = LocalVideoGenerator()
video_path = video_gen.create_video(
    images=["slide1.jpg", "slide2.jpg", "slide3.jpg"],
    audio="background_music.mp3",
    duration_per_slide=5,
    output="my_video.mp4"
)
```

## 🔐 Security Notes

- Never commit your API keys to version control
- Use environment variables for sensitive data
- Enable two-factor authentication on all accounts
- Review app permissions regularly

## 🤝 Contributing

Contributions are welcome! This project is built for the community, by the community.

## 📄 License

MIT License - Free for everyone! Spread love and happiness ❤️

## 🌟 Philosophy

> "Free to free, online to online, generate to post"
> 
> This project is dedicated to making social media management accessible to everyone, regardless of budget. We believe in the power of free tools to spread happiness and love across the internet.

---

Made with ❤️ for a happier, more connected world!
