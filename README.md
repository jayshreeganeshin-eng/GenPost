# 🚀 GenPost - Ultimate Free Social Media Automation

## 🌟 Philosophy
**"Free to Free, Online to Online, Generate to Post!"**

GenPost is a completely **FREE**, open-source social media automation suite that generates engaging content and posts automatically across multiple platforms - with or without API keys!

---

## ✨ Features

### 📝 Content Generation
- **AI-Powered Templates**: Smart post templates for each platform
- **Multiple Topics**: Technology, motivation, news, lifestyle, business
- **Tone Customization**: Friendly, professional, enthusiastic
- **Auto Hashtags**: Relevant hashtags generated automatically
- **Batch Generation**: Create multiple posts at once
- **Video Scripts**: Generate scripts for TikTok, Reels, YouTube Shorts

### 📱 Platform Support

| Platform | With API | Without API | Status |
|----------|----------|-------------|--------|
| Twitter/X | ✅ Full API | ✅ Intent URLs | ✅ Ready |
| Facebook | ✅ Graph API | ✅ Share URLs | ✅ Ready |
| Instagram | ✅ Graph API | ✅ Manual/Bot | ✅ Ready |
| LinkedIn | ✅ API | ✅ Manual URLs | ✅ Ready |
| TikTok | ✅ API | ✅ Manual Upload | ✅ Ready |
| **Telegram** | ✅ Bot API (Free!) | ✅ Bot API | ✅ **Recommended** |
| **Discord** | ✅ Bot API (Free!) | ✅ Bot API | ✅ **Recommended** |
| Reddit | ✅ PRAW (Free) | ✅ Submit URLs | ✅ Ready |

### ⏰ Automation
- **1-Time Setup**: Configure once, run forever
- **Auto Scheduler**: Posts at your chosen times (9AM, 12PM, 6PM default)
- **Cron-like Jobs**: Schedule specific times for specific platforms
- **Smart Retry**: Auto-retry on failures with exponential backoff
- **Rate Limiting**: Respects platform limits

### 🎥 Video Generation
- **Google Colab**: Free GPU-accelerated notebook generation
- **Local FFmpeg**: Create videos locally
- **MoviePy Integration**: Python-based video editing
- **Telegram Bots**: Share videos via Telegram

---

## 🏗️ Architecture

```
genpost/
├── __init__.py              # Package initialization
├── main.py                  # CLI entry point
├── core/
│   ├── generator.py         # Content generation engine
│   ├── poster.py            # Platform posting engine
│   └── manager.py           # Main orchestrator
├── engines/                 # Platform-specific engines
├── scheduler/
│   └── auto_scheduler.py    # Time-based automation
├── utils/
│   ├── config.py            # Configuration management
│   └── logger.py            # Logging utilities
└── data/                    # Generated content storage
```

---

## ⚡ Quick Start

### 1. Install Dependencies
```bash
cd /workspace
pip install -r requirements.txt
```

### 2. One-Time Setup (Optional but Recommended)
```bash
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --setup
```

This interactive setup helps you configure:
- Telegram bot token (100% free via @BotFather)
- Discord bot token (100% free)
- Twitter/Facebook API keys (optional)
- Posting schedule

### 3. Start Auto Scheduler
```bash
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --auto
```

The scheduler will:
- Generate fresh content at scheduled times
- Post to all enabled platforms
- Run continuously in the background

---

## 📖 Usage Examples

### Generate Posts
```bash
# Generate a single post
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --generate --type post -t technology -p twitter

# Generate batch of posts
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --generate --type batch --count 10 -t motivation

# Generate video script
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --generate --type video -t news --duration 60
```

### Post Content
```bash
# Post custom content to Twitter
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --post "Your message here" -p twitter

# Post to all enabled platforms
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --post "Hello world!" -p all

# Post with topic-based generation
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --post "" -t technology -p telegram
```

### Video Generation
```bash
# Create Google Colab notebook for video generation
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --colab -t technology

# Upload the generated notebook to Google Colab and run!
```

### Check Status
```bash
PYTHONPATH=/workspace:$PYTHONPATH python3 -m genpost.main --status
```

---

## 🔧 Configuration

Edit `config.json` to customize:

```json
{
  "platforms": {
    "telegram": {
      "enabled": true,
      "use_api": true,
      "bot_token": "YOUR_BOT_TOKEN",
      "channel_id": "@your_channel"
    },
    "discord": {
      "enabled": true,
      "bot_token": "YOUR_BOT_TOKEN",
      "channel_id": "CHANNEL_ID"
    }
  },
  "scheduler": {
    "post_times": ["09:00", "12:00", "18:00"],
    "max_posts_per_day": 10
  },
  "content": {
    "default_tone": "friendly",
    "topics": ["technology", "motivation", "news"]
  }
}
```

---

## 🆓 Completely Free Philosophy

GenPost is built on these principles:
- ✅ **No subscription fees** - Ever!
- ✅ **No hidden costs** - Everything is free
- ✅ **Uses free API tiers** - Telegram bots, Discord bots
- ✅ **Open source** - MIT License
- ✅ **Community driven** - Built for everyone

### Free Methods We Use:
1. **Telegram Bot API** - 100% free, no limits
2. **Discord Bot API** - 100% free
3. **Twitter Intent URLs** - Free manual posting
4. **Google Colab** - Free GPU for video generation
5. **FFmpeg** - Free video processing

---

## 📊 Project Structure

```
/workspace/
├── genpost/                 # Main package
│   ├── __init__.py
│   ├── main.py             # CLI entry point
│   ├── core/               # Core logic
│   ├── scheduler/          # Automation
│   ├── utils/              # Helpers
│   └── data/               # Output files
├── config.json             # Your configuration
├── requirements.txt        # Dependencies
├── generated_videos/       # Video output
└── README.md              # This file
```

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- More platform integrations
- Better AI content generation
- Browser automation for no-API posting
- More video templates
- Multi-language support

---

## 📄 License

MIT License - Free Forever! ❤️

Built with love for the community. **"Free to Free, Online to Online, Generate to Post!"**
