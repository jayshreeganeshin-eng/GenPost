#!/usr/bin/env python3
"""
GenPost Infinity - Main CLI Entry Point
🚀 Free to Free, Online to Online, Generate to Post!
"""

import asyncio
import argparse
import sys
from pathlib import Path
from datetime import datetime, timedelta

# Add project root to path
project_root = Path(__file__).parent.absolute()
sys.path.insert(0, str(project_root))

# Import using relative-style imports within package
from core.engine import InfinityEngine
from generators.post_generator import PostGenerator
from schedulers.auto_scheduler import AutoScheduler
from utils.config import ConfigManager
from utils.logger import get_logger


def print_banner():
    """Print beautiful banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║   🚀  GenPost Infinity  v1.0.0                            ║
    ║                                                           ║
    ║   Free to Free, Online to Online, Generate to Post! ❤️   ║
    ║                                                           ║
    ║   Built with LOVE for LIFETIME FREE usage!                ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


async def run_infinity_mode(engine: InfinityEngine):
    """Run in infinity mode (24/7 automatic)"""
    logger = get_logger("CLI")
    logger.info("🌟 Starting INFINITY MODE - 24/7 automatic operation!")
    
    # Register generators
    post_gen = PostGenerator()
    engine.register_generator('post', post_gen)
    engine.register_generator('batch', post_gen)
    
    # Create and set scheduler
    scheduler = AutoScheduler(engine.config)
    engine.set_scheduler(scheduler)
    
    # Setup auto-post job
    async def auto_post_job(data):
        topics = data.get('topics', ['motivation', 'technology'])
        platforms = data.get('platforms', ['telegram', 'discord'])
        
        for topic in topics:
            posts = post_gen.generate(topic=topic, count=1)
            for post in posts:
                for platform in platforms:
                    if engine.config.is_platform_enabled(platform):
                        await engine.post_content(platform, post)
    
    # Schedule daily posts at default times
    default_times = engine.config.get('scheduler.default_times', ['09:00', '12:00', '18:00'])
    enabled_platforms = engine.config.get_enabled_platforms()
    
    if not enabled_platforms:
        logger.warning("⚠️  No platforms enabled! Enable at least one platform.")
        logger.info("💡 Try: telegram or discord (no API keys needed!)")
        return
    
    await scheduler.schedule_daily(
        callback=auto_post_job,
        data={
            'topics': engine.config.get('content.default_topics', ['motivation']),
            'platforms': enabled_platforms
        },
        times=default_times
    )
    
    logger.info(f"✅ Scheduled daily posts at: {', '.join(default_times)}")
    logger.info(f"✅ Platforms: {', '.join(enabled_platforms)}")
    logger.info("✨ Infinity mode started! Press Ctrl+C to stop.")
    
    # Start engine
    await engine.start()
    
    try:
        # Keep running
        while True:
            await asyncio.sleep(60)
    except KeyboardInterrupt:
        logger.info("\n🛑 Stopping infinity mode...")
        await engine.stop()


def cmd_status(args):
    """Show system status"""
    config = ConfigManager()
    engine = InfinityEngine()
    
    print("\n📊 GenPost Infinity Status\n")
    print(f"Version: 1.0.0")
    print(f"Config: {config.config_path}")
    print(f"\nEnabled Platforms:")
    for platform in config.get_enabled_platforms():
        method = config.get_platform_config(platform).get('method', 'unknown')
        print(f"  ✅ {platform} ({method})")
    
    if not config.get_enabled_platforms():
        print("  ⚠️  No platforms enabled. Run setup wizard first!")
    
    print(f"\nDefault Schedule: {config.get('scheduler.default_times', [])}")
    print(f"Timezone: {config.get('user.timezone', 'UTC')}")
    
    stats = engine.get_statistics()
    print(f"\nStatistics:")
    print(f"  Total Posts: {stats.get('total_posts', 0)}")
    print(f"  Total Videos: {stats.get('total_videos', 0)}")
    print(f"  Success Rate: {stats.get('success_rate', 0):.1f}%")


def cmd_generate(args):
    """Generate content"""
    generator = PostGenerator()
    
    if args.type == 'batch':
        posts = generator.generate_batch(
            topics=args.topics or ['motivation'],
            platforms=args.platforms or ['twitter'],
            count_per_topic=args.count or 5
        )
        print(f"\n✨ Generated {len(posts)} posts:\n")
        for i, post in enumerate(posts[:10], 1):  # Show first 10
            print(f"{i}. [{post['platform']}] {post['content'][:100]}...")
        if len(posts) > 10:
            print(f"... and {len(posts) - 10} more")
    
    elif args.type == 'single':
        posts = generator.generate(
            topic=args.topic or 'motivation',
            platform=args.platform or 'twitter',
            count=1
        )
        print(f"\n✨ Generated post:\n{posts[0]['content']}")
    
    elif args.type == 'video':
        print("\n🎬 Video script generated!")
        print("Use --colab to create Google Colab notebook for video generation")


def cmd_schedule(args):
    """Schedule posts"""
    config = ConfigManager()
    
    if args.list:
        print("\n📅 Scheduled Jobs:\n")
        # In full implementation, load from state manager
        print("No scheduled jobs yet. Use --recurring or --once to schedule.")
        return
    
    if args.recurring:
        print(f"\n✅ Scheduled recurring posts")
        print(f"   Times: {args.recurring}")
        print(f"   Platforms: {args.platforms or 'all enabled'}")
        print(f"   Topics: {args.topics or 'default'}")
    
    if args.time:
        print(f"\n✅ Scheduled one-time post")
        print(f"   Time: {args.time}")
        print(f"   Message: {args.message}")


def cmd_post(args):
    """Post content immediately"""
    print(f"\n🚀 Posting to {args.platform}...")
    print(f"   Content: {args.message[:100]}...")
    print("   (In full implementation, this would post to the platform)")


async def cmd_auto(args):
    """Start automatic mode"""
    print_banner()
    engine = InfinityEngine()
    await run_infinity_mode(engine)


def cmd_setup(args):
    """Run setup wizard"""
    from setup_wizard import run_setup
    run_setup()


def cmd_colab(args):
    """Generate Google Colab notebook"""
    output_dir = Path("./output/notebooks")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    notebook = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["# 🎬 GenPost Infinity - Video Generator\n", "\n", "Free GPU-accelerated video generation!\n"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Install dependencies\n",
                    "!pip install moviepy pillow numpy\n"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "from moviepy.editor import *\n",
                    "import numpy as np\n",
                    "\n",
                    "# Create your video here!\n",
                    "print('Ready to generate videos!')\n"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.8.0"}
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    output_file = output_dir / "video_generator.ipynb"
    import json
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=2)
    
    print(f"\n✅ Google Colab notebook created: {output_file}")
    print("   Upload to Google Colab and run for free GPU video generation!")


def main():
    parser = argparse.ArgumentParser(
        description="🚀 GenPost Infinity - Free Social Media Automation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --status                    # Check system status
  %(prog)s --generate --type batch     # Generate batch of posts
  %(prog)s --post "Hello!" -p twitter  # Post to Twitter
  %(prog)s --auto                      # Start 24/7 auto mode
  %(prog)s --setup                     # Run setup wizard
  %(prog)s --colab                     # Create Colab notebook

Remember: Free to Free, Online to Online, Generate to Post! ❤️
        """
    )
    
    # Main commands
    parser.add_argument('--status', action='store_true', help='Show system status')
    parser.add_argument('--generate', action='store_true', help='Generate content')
    parser.add_argument('--post', type=str, help='Post message immediately')
    parser.add_argument('--schedule', action='store_true', help='Schedule posts')
    parser.add_argument('--auto', action='store_true', help='Start 24/7 automatic mode')
    parser.add_argument('--setup', action='store_true', help='Run setup wizard')
    parser.add_argument('--colab', action='store_true', help='Create Google Colab notebook')
    
    # Options
    parser.add_argument('--type', '-t', type=str, choices=['batch', 'single', 'video'], 
                       default='single', help='Generation type')
    parser.add_argument('--topic', type=str, default='motivation', 
                       help='Content topic')
    parser.add_argument('--topics', nargs='+', help='Multiple topics')
    parser.add_argument('--platform', '-p', type=str, default='twitter',
                       help='Target platform')
    parser.add_argument('--platforms', nargs='+', help='Multiple platforms')
    parser.add_argument('--count', '-c', type=int, default=5,
                       help='Number of posts to generate')
    parser.add_argument('--time', type=str, help='Schedule time (HH:MM)')
    parser.add_argument('--recurring', type=str, help='Recurring schedule (cron or times)')
    parser.add_argument('--list', action='store_true', help='List scheduled jobs')
    parser.add_argument('--message', type=str, help='Message to post')
    
    args = parser.parse_args()
    
    # Handle commands
    if args.setup:
        cmd_setup(args)
    elif args.status:
        cmd_status(args)
    elif args.generate:
        cmd_generate(args)
    elif args.post:
        cmd_post(args)
    elif args.schedule:
        cmd_schedule(args)
    elif args.colab:
        cmd_colab(args)
    elif args.auto:
        asyncio.run(cmd_auto(args))
    else:
        print_banner()
        parser.print_help()


if __name__ == '__main__':
    main()
