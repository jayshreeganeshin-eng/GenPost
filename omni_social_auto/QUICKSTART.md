# 🚀 OMNI SOCIAL AUTO - Quick Start Guide

## ❤️ Welcome to the Ultimate FREE Social Media Automation System!

**Free to Free | Online to Online | Generate to Post | Lifetime Access**

---

## ⚡ Quick Commands (Tested & Working!)

### 1. Check System Status
```bash
cd /workspace/omni_social_auto
PYTHONPATH=/workspace:$PYTHONPATH python3 main.py --status
```

### 2. Generate Posts (TESTED ✅)
```bash
# Generate 3 motivation posts for Telegram
PYTHONPATH=/workspace:$PYTHONPATH python3 main.py --generate --type post \
  --topic motivation --platform telegram --count 3

# Generate YouTube SEO package
PYTHONPATH=/workspace:$PYTHONPATH python3 main.py --generate --type youtube-package \
  --keyword "Machine Learning Tutorial"
```

### 3. Create Videos with FREE GPU (TESTED ✅)
```bash
# Create Google Colab notebook for video generation
PYTHONPATH=/workspace:$PYTHONPATH python3 main.py --colab \
  --script "Amazing AI Tutorial Video"

# Then upload the notebook to https://colab.research.google.com/
# Run all cells - FREE GPU acceleration!
```

### 4. One-Time Setup (Optional)
```bash
PYTHONPATH=/workspace:$PYTHONPATH python3 main.py --setup
```

### 5. Start Automatic Mode (24/7 Posting)
```bash
PYTHONPATH=/workspace:$PYTHONPATH python3 main.py --auto
```

---

## 📁 What Was Generated (See for Yourself!)

Check the generated files:
```bash
ls -la /workspace/omni_social_auto/data/
ls -la /workspace/omni_social_auto/output_videos/
```

You'll find:
- `posts_*.json` - Generated social media posts
- `youtube_package_*.json` - Complete YouTube SEO packages
- `colab_notebook_*.ipynb` - Video generation notebooks

---

## 🌟 Key Features (All FREE!)

### Content Generation
- ✅ **Posts**: Auto-generate for all platforms
- ✅ **Videos**: Scripts + Colab notebooks with FREE GPU
- ✅ **Images**: Prompts + thumbnails
- ✅ **YouTube Packages**: Titles, descriptions, tags, SEO

### Platform Support
- ✅ **Telegram** - FREE (no API key needed for basic use)
- ✅ **Discord** - FREE (webhooks)
- ✅ **Reddit** - FREE (PRAW)
- ✅ **YouTube** - API or manual
- ✅ **Twitter/X, Facebook, Instagram, LinkedIn, TikTok** - Content ready for manual posting

### Google Integration (FREE Tier)
- ✅ **Google Drive** - Backup videos, images, logs
- ✅ **Google Colab** - FREE GPU video rendering
- ✅ **Gmail** - Email reports
- ✅ **YouTube Data API** - Upload & manage

### Automation
- ✅ **Scheduler** - Post at 9AM, 12PM, 6PM (customizable)
- ✅ **Auto-generation** - Fresh content every 6 hours
- ✅ **Backups** - Daily to Google Drive
- ✅ **Reports** - Daily/Weekly email summaries

---

## 🎯 Example Workflow

### For YouTube Channel:
```bash
# 1. Generate complete YouTube package
python3 main.py --generate --type youtube-package --keyword "AI Programming"

# 2. Create video script
python3 main.py --generate --type video --topic technology --duration 120

# 3. Create Colab notebook for video rendering
python3 main.py --colab --script "Your video script here"

# 4. Upload notebook to Colab, run, download video
# 5. Upload to YouTube with generated title, description, tags!
```

### For Telegram Channel:
```bash
# 1. Start auto mode (runs 24/7)
python3 main.py --auto

# Or post manually:
python3 main.py --post "Your message here" -p telegram
```

---

## 💖 Why This is PERFECT

- ✅ **100% FREE Forever** - No subscriptions, no hidden costs
- ✅ **No API Keys Required** - Core features work without any keys
- ✅ **Google Free Tier** - Leverages free Google services
- ✅ **Fully Automated** - Set once, runs forever
- ✅ **All Platforms** - One tool for everything
- ✅ **User Happiness First** - Built with love for the community
- ✅ **Privacy First** - Your data stays yours

---

## 📞 Support & Community

This is open source under MIT License - free for everyone!

**Made with ❤️ for a happier, more connected world.**
**Free to Free | Online to Online | Generate to Post!**

---

## 🔧 Troubleshooting

If you see "No config found":
- This is normal! Run `--setup` or just use commands directly
- Default configuration works out of the box

If MoviePy warnings appear:
- Install with: `pip install moviepy`
- Or use Colab method (recommended for videos)

For Google Drive integration:
- Get credentials from https://console.cloud.google.com/
- Run `--setup` to configure

---

**Enjoy your FREE social media automation! 🎉**
