#!/usr/bin/env python3
"""
Setup Wizard - One-time interactive setup for GenPost Infinity
Makes setup easy and fun! 🎉
"""

import json
from pathlib import Path
from typing import Dict, List


def print_welcome():
    """Print welcome message"""
    welcome = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║   🎉  Welcome to GenPost Infinity Setup!                  ║
    ║                                                           ║
    ║   Let's get you set up in just a few minutes!             ║
    ║                                                           ║
    ║   Free to Free, Online to Online, Generate to Post! ❤️   ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(welcome)


def ask_platforms() -> Dict:
    """Ask user which platforms to enable"""
    print("\n📱 STEP 1: Choose Your Platforms\n")
    print("Which platforms would you like to use? (Enter numbers, comma-separated)\n")
    
    platforms = [
        ("telegram", "Telegram Bot (FREE - No API key needed!)", True),
        ("discord", "Discord Bot (FREE - No API key needed!)", True),
        ("twitter", "Twitter/X API (Requires API keys)", False),
        ("facebook", "Facebook Graph API (Requires API keys)", False),
        ("instagram", "Instagram API (Requires API keys)", False),
        ("linkedin", "LinkedIn API (Requires API keys)", False),
        ("tiktok", "TikTok API (Requires API keys)", False),
        ("youtube", "YouTube Data API (Requires API keys)", False),
        ("reddit", "Reddit API (Free with OAuth)", False),
        ("pinterest", "Pinterest API (Requires API keys)", False)
    ]
    
    for i, (name, desc, free) in enumerate(platforms, 1):
        badge = "🆓" if free else "🔑"
        print(f"  {i}. {badge} {name}: {desc}")
    
    print("\n  💡 Recommended for beginners: Telegram and Discord (completely free!)")
    
    choice = input("\nEnter platform numbers (e.g., 1,2 or 'all'): ").strip()
    
    selected = {}
    if choice.lower() == 'all':
        selected = {name: {"enabled": True, "method": "bot" if free else "api"} 
                   for name, desc, free in platforms}
    else:
        try:
            indices = [int(x.strip()) for x in choice.split(',')]
            for i in indices:
                if 1 <= i <= len(platforms):
                    name, desc, free = platforms[i-1]
                    selected[name] = {
                        "enabled": True,
                        "method": "bot" if free else "api",
                        "credentials": {}
                    }
        except ValueError:
            print("⚠️  Invalid input. Enabling Telegram and Discord by default.")
            selected = {
                "telegram": {"enabled": True, "method": "bot", "credentials": {}},
                "discord": {"enabled": True, "method": "bot", "credentials": {}}
            }
    
    return selected


def ask_schedule() -> Dict:
    """Ask about posting schedule"""
    print("\n⏰ STEP 2: Set Your Posting Schedule\n")
    print("When would you like to post automatically?\n")
    
    presets = {
        "1": ["09:00", "12:00", "18:00"],  # Morning, Noon, Evening
        "2": ["08:00", "17:00"],            # Work hours
        "3": ["11:00", "19:00"],            # Late morning & evening
        "4": ["06:00", "12:00", "18:00", "22:00"]  # Frequent
    }
    
    print("  1. 🌅 Morning, Noon, Evening (9AM, 12PM, 6PM) - RECOMMENDED")
    print("  2. 💼 Work Hours (8AM, 5PM)")
    print("  3. 🌙 Late Schedule (11AM, 7PM)")
    print("  4. ⚡ Frequent (6AM, 12PM, 6PM, 10PM)")
    print("  5. ✏️ Custom")
    
    choice = input("\nChoose preset (1-5): ").strip()
    
    if choice == "5":
        times = input("Enter times (HH:MM, comma-separated): ").strip()
        schedule_times = [t.strip() for t in times.split(',')]
    else:
        schedule_times = presets.get(choice, presets["1"])
    
    timezone = input("\nEnter your timezone (default: UTC): ").strip() or "UTC"
    
    return {
        "default_times": schedule_times,
        "timezone": timezone,
        "enabled": True,
        "smart_timing": True
    }


def ask_content_preferences() -> Dict:
    """Ask about content preferences"""
    print("\n📝 STEP 3: Content Preferences\n")
    
    topics = [
        "motivation",
        "technology", 
        "news",
        "lifestyle",
        "business"
    ]
    
    print("Available topics:")
    for i, topic in enumerate(topics, 1):
        print(f"  {i}. {topic.capitalize()}")
    
    print("\n💡 Tip: You can change these later!")
    
    choice = input("Select topics (comma-separated numbers or 'all'): ").strip()
    
    if choice.lower() == 'all':
        selected_topics = topics
    else:
        try:
            indices = [int(x.strip()) for x in choice.split(',')]
            selected_topics = [topics[i-1] for i in indices if 1 <= i <= len(topics)]
        except (ValueError, IndexError):
            selected_topics = ["motivation", "technology"]
    
    tone = input("\nDefault tone (friendly/professional/casual/enthusiastic): ").strip() or "friendly"
    
    return {
        "default_topics": selected_topics,
        "default_tone": tone,
        "auto_hashtags": True,
        "batch_size": 10
    }


def ask_video_preferences() -> Dict:
    """Ask about video generation preferences"""
    print("\n🎬 STEP 4: Video Generation\n")
    print("GenPost Infinity can generate videos using Google Colab (FREE GPU!)\n")
    
    method = input("Video generation method (colab/local): ").strip() or "colab"
    duration = input("Default video duration in seconds (30-300): ").strip() or "60"
    
    try:
        duration = int(duration)
        duration = max(30, min(300, duration))
    except ValueError:
        duration = 60
    
    return {
        "default_method": method,
        "default_duration": duration,
        "resolution": "1080p",
        "fps": 30,
        "auto_captions": True
    }


def save_config(config: Dict):
    """Save configuration to file"""
    config_path = Path("./configs/config.json")
    config_path.parent.mkdir(parents=True, exist_ok=True)
    
    from datetime import datetime
    config["created_at"] = datetime.now().isoformat()
    config["updated_at"] = datetime.now().isoformat()
    config["version"] = "1.0.0"
    
    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Configuration saved to: {config_path}")


def run_setup():
    """Run the complete setup wizard"""
    print_welcome()
    
    try:
        # Step 1: Platforms
        platforms = ask_platforms()
        
        # Step 2: Schedule
        schedule = ask_schedule()
        
        # Step 3: Content preferences
        content = ask_content_preferences()
        
        # Step 4: Video preferences
        video = ask_video_preferences()
        
        # Build final config
        config = {
            "user": {
                "name": "User",
                "timezone": schedule["timezone"],
                "language": "en"
            },
            "platforms": platforms,
            "scheduler": schedule,
            "content": content,
            "video": video,
            "storage": {
                "output_dir": "./output",
                "keep_logs_days": 30,
                "backup_enabled": True
            },
            "privacy": {
                "encrypt_credentials": True,
                "analytics_enabled": False,
                "telemetry_enabled": False
            }
        }
        
        # Save configuration
        save_config(config)
        
        # Summary
        print("\n" + "="*60)
        print("🎉 SETUP COMPLETE!\n")
        print("Summary:")
        print(f"  ✅ Enabled Platforms: {', '.join(platforms.keys())}")
        print(f"  ✅ Posting Times: {', '.join(schedule['default_times'])}")
        print(f"  ✅ Topics: {', '.join(content['default_topics'])}")
        print(f"  ✅ Timezone: {schedule['timezone']}")
        print("\n" + "="*60)
        print("\n🚀 Next Steps:\n")
        print("  1. Run: python main.py --status")
        print("  2. Run: python main.py --generate --type batch")
        print("  3. Run: python main.py --auto  (for 24/7 automatic posting!)")
        print("\n💡 Tips:")
        print("  • Edit config anytime: configs/config.json")
        print("  • For Telegram/Discord: No API keys needed!")
        print("  • For other platforms: Add API keys in config file")
        print("\n❤️ Remember: Free to Free, Online to Online, Generate to Post!")
        print("="*60 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup cancelled. You can run it again anytime!")
    except Exception as e:
        print(f"\n❌ Error during setup: {e}")
        print("Please try again or manually edit configs/config.json")


if __name__ == '__main__':
    run_setup()
