#!/usr/bin/env python3
"""
GenPost - Main Entry Point
"Free to Free, Online to Online, Generate to Post!"

A completely FREE, open-source social media automation suite.
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

from .utils.config import get_config
from .core.manager import GenPostManager
from .core.generator import ContentGenerator


def cmd_setup(args: argparse.Namespace) -> None:
    """Run non-interactive setup for automated environments."""
    print("\n🚀 GenPost One-Time Setup\n")
    
    config = get_config()
    
    # Check if running in non-interactive mode (CI/CD, containers, etc.)
    non_interactive = not sys.stdin.isatty() or getattr(args, 'non_interactive', False)
    
    if non_interactive:
        _setup_non_interactive(config)
        return
    
    _setup_interactive(config)


def _setup_non_interactive(config) -> None:
    """Configure for non-interactive environments."""
    print("ℹ️ Running in non-interactive mode - skipping credential prompts")
    print("   Configure platform credentials manually in config.json or via environment variables\n")
    
    # Enable default free platforms without credentials
    print("Enabling default free platforms...")
    config.set("platforms.telegram.enabled", True)
    config.set("platforms.discord.enabled", True)
    config.set("platforms.twitter.enabled", True)
    config.set("platforms.linkedin.enabled", True)
    
    # Mark as setup complete
    config.mark_setup_complete()
    
    print("\n✅ Setup complete!")
    print("   Note: Add your bot tokens in config.json before using posting features")
    print("   Run with --generate to start creating content immediately\n")
    
    print("Configure your platforms (leave blank to skip):\n")
    
    # Telegram setup (recommended - free!)
    print("✈️ TELEGRAM (Recommended - 100% Free!)")
    try:
        tg_token = input("   Bot Token (from @BotFather): ").strip()
        if tg_token:
            config.set("platforms.telegram.bot_token", tg_token)
            config.set("platforms.telegram.enabled", True)
            channel_id = input("   Channel ID (optional): ").strip()
            if channel_id:
                config.set("platforms.telegram.channel_id", channel_id)
        
        # Discord setup
        print("\n🎮 DISCORD")
        dc_token = input("   Bot Token: ").strip()
        if dc_token:
            config.set("platforms.discord.bot_token", dc_token)
            config.set("platforms.discord.enabled", True)
            channel_id = input("   Channel ID: ").strip()
            if channel_id:
                config.set("platforms.discord.channel_id", channel_id)
        
        # Twitter (optional)
        print("\n🐦 TWITTER (Optional)")
        tw_token = input("   Bearer Token (optional): ").strip()
        if tw_token:
            config.set("platforms.twitter.bearer_token", tw_token)
            config.set("platforms.twitter.use_api", True)
        
        # Scheduler setup
        print("\n⏰ SCHEDULER")
        print(f"   Current times: {config.get('scheduler.post_times')}")
        times_input = input("   New times (comma-separated, e.g., 09:00,14:00,20:00): ").strip()
        if times_input:
            times = [t.strip() for t in times_input.split(",")]
            config.set("scheduler.post_times", times)
        
        # Save configuration
        config.mark_setup_complete()
        
        print("\n✅ Setup complete! Run with --auto to start automatic posting\n")
    except EOFError:
        # Handle piped input or non-interactive environments
        print("\n⚠️ Interactive input not available")
        print("   Run with --setup --non-interactive for automated setup\n")


def cmd_auto(args):
    """Run auto scheduler"""
    print("\n🤖 Starting GenPost Auto Scheduler...\n")
    
    from .core.manager import GenPostManager
    from .scheduler.auto_scheduler import AutoScheduler
    from .utils.config import get_config
    
    config = get_config()
    
    if not config.is_setup_complete():
        print("⚠️ Setup not complete! Run with --setup first")
        sys.exit(1)
    
    manager = GenPostManager()
    scheduler = AutoScheduler(config)
    
    def post_callback():
        return manager.run_scheduler_once()
    
    try:
        scheduler.start(post_callback)
        
        # Keep running
        while True:
            time.sleep(60)
            
    except KeyboardInterrupt:
        print("\n\n⏹️ Stopping scheduler...")
        scheduler.stop()
        print("👋 Goodbye!")


def cmd_post(args):
    """Generate and post content"""
    from .core.manager import GenPostManager
    
    manager = GenPostManager()
    
    # Get custom content from args.post
    custom_content = args.post if hasattr(args, 'post') else None
    
    if args.platform == "all":
        results = manager.post_to_all_enabled(args.topic, custom_content)
        print(f"\n📊 Posted to {len(results)} platforms")
    else:
        result = manager.generate_and_post(args.topic, args.platform, custom_content)
        print(f"\n✅ Done!")


def cmd_generate(args):
    """Generate content without posting"""
    from .core.generator import ContentGenerator
    from .utils.config import get_config
    
    config = get_config()
    generator = ContentGenerator(config.get("content", {}))
    
    # Get custom content if provided
    custom_content = getattr(args, 'content', None)
    
    if args.type == "post":
        content = generator.generate_post(args.topic, args.platform, custom_content=custom_content)
        print(f"\n📝 Generated {args.platform} post:\n")
        print(content)
        
    elif args.type == "batch":
        posts = generator.generate_batch(args.count, args.topic, args.platforms)
        print(f"\n📝 Generated {len(posts)} posts:\n")
        for i, post in enumerate(posts, 1):
            print(f"{i}. [{post['platform']}] {post['content']}\n")
    
    elif args.type == "video":
        script = generator.generate_video_script(args.topic, args.duration)
        print(f"\n🎬 Video Script:\n")
        print(script)


def cmd_colab(args):
    """Create Google Colab notebook"""
    from .core.manager import GenPostManager
    
    manager = GenPostManager()
    notebook_path = manager.create_colab_notebook(args.topic)
    
    print(f"\n📓 Notebook created: {notebook_path}")
    print("   Upload to Google Colab and run to generate videos!\n")


def cmd_status(args):
    """Show system status"""
    from .core.manager import GenPostManager
    
    manager = GenPostManager()
    status = manager.get_status()
    
    print("\n📊 GenPost Status\n")
    print(f"   Setup Complete: {'✅ Yes' if status['setup_complete'] else '❌ No'}")
    print(f"   Enabled Platforms: {', '.join(status['enabled_platforms']) or 'None'}")
    print(f"   Total Posts: {status['total_posts']}")
    print(f"   Scheduler: {'✅ Enabled' if status['scheduler_enabled'] else '❌ Disabled'}")
    print(f"   Next Post: {status['next_post_time']}")
    print(f"   Config: {status['config_path']}\n")


def main():
    parser = argparse.ArgumentParser(
        description="GenPost - Free Social Media Automation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --setup                    # Run one-time setup
  %(prog)s --auto                     # Start auto scheduler
  %(prog)s --post "Hello" -p twitter  # Post to Twitter
  %(prog)s --generate --type batch    # Generate multiple posts
  %(prog)s --colab                    # Create Colab notebook
  %(prog)s --status                   # Show status
        """
    )
    
    parser.add_argument("--setup", action="store_true", help="Run one-time setup")
    parser.add_argument("--auto", action="store_true", help="Start auto scheduler")
    parser.add_argument("--post", type=str, help="Content to post")
    parser.add_argument("-p", "--platform", type=str, default="twitter", 
                        help="Platform (twitter, telegram, discord, all)")
    parser.add_argument("-t", "--topic", type=str, default="technology",
                        help="Topic (technology, motivation, news, etc.)")
    
    parser.add_argument("--generate", action="store_true", help="Generate content")
    parser.add_argument("--type", type=str, choices=["post", "batch", "video"],
                        default="post", help="Generation type")
    parser.add_argument("--count", type=int, default=5, help="Number of posts for batch")
    parser.add_argument("--platforms", type=str, nargs="+", 
                        default=["twitter", "facebook", "instagram"],
                        help="Platforms for batch generation")
    parser.add_argument("--duration", type=int, default=30, help="Video duration in seconds")
    
    parser.add_argument("--colab", action="store_true", help="Create Colab notebook")
    parser.add_argument("--status", action="store_true", help="Show system status")
    
    parser.add_argument("-c", "--config", type=str, default="config.json",
                        help="Config file path")
    
    args = parser.parse_args()
    
    # Handle commands
    if args.setup:
        cmd_setup(args)
    elif args.auto:
        cmd_auto(args)
    elif args.post:
        cmd_post(args)
    elif args.generate:
        cmd_generate(args)
    elif args.colab:
        cmd_colab(args)
    elif args.status:
        cmd_status(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
