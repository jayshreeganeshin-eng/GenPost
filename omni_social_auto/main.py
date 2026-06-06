"""
OMNI SOCIAL AUTO - Main Entry Point
The God-Mode CLI for complete social media automation
100% FREE | Users First | Lifetime Access
"""

import argparse
import sys
from pathlib import Path
from datetime import datetime
import json

from omni_social_auto.utils import config_manager, logger
from omni_social_auto.core.orchestrator import OmniOrchestrator


def print_banner() -> None:
    """Print beautiful banner."""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║        🌟 OMNI SOCIAL AUTO - GOD MODE ACTIVATED 🌟       ║
    ║                                                           ║
    ║     Free to Free | Online to Online | Generate to Post   ║
    ║                                                           ║
    ║          ❤️  Built for Users, Forever FREE  ❤️            ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def cmd_setup(args: argparse.Namespace) -> int:
    """Run setup wizard."""
    print("\n🎯 Starting One-Time Setup Wizard...\n")
    success = config_manager.setup_wizard()
    if success:
        print("\n✅ Setup complete! You can now use --auto to start automation.")
    return 0 if success else 1


def cmd_status(args: argparse.Namespace) -> int:
    """Show system status."""
    print("\n📊 SYSTEM STATUS\n")
    print("="*60)
    
    # Config status
    config_exists = Path("config.json").exists()
    print(f"📋 Configuration: {'✅ Loaded' if config_exists else '❌ Not found (run --setup)'}")
    
    if config_exists:
        cfg = config_manager.config
        print(f"   • User: {cfg.get('user', {}).get('name', 'Unknown')}")
        print(f"   • Timezone: {cfg.get('schedule', {}).get('timezone', 'UTC')}")
        
        # Platform status
        print("\n🌐 Enabled Platforms:")
        platforms = cfg.get('platforms', {})
        for platform, config in platforms.items():
            if config.get('enabled'):
                status = "✅" if config.get('bot_token') or config.get('use_free_mode') else "⚠️  No token"
                print(f"   {status} {platform.capitalize()}")
        
        # Schedule
        times = cfg.get('schedule', {}).get('default_times', [])
        print(f"\n⏰ Scheduled Times: {', '.join(times)}")
        
        # Automation
        auto = cfg.get('automation', {})
        print(f"\n🤖 Automation:")
        print(f"   • Auto-start: {'✅' if auto.get('auto_start') else '❌'}")
        print(f"   • Drive Backup: {'✅' if auto.get('backup_to_drive') else '❌'}")
        print(f"   • Email Reports: {'✅' if auto.get('email_reports') else '❌'}")
    
    # Directory structure
    print("\n📁 Directories:")
    dirs = ['output_videos', 'output_images', 'data', 'logs', 'templates']
    for d in dirs:
        exists = Path(d).exists()
        print(f"   {'✅' if exists else '❌'} {d}")
    
    print("\n" + "="*60)
    return 0


def cmd_generate(args: argparse.Namespace) -> int:
    """Generate content."""
    print("\n🎨 Generating Content...\n")
    
    orchestrator = OmniOrchestrator()
    
    if args.type == 'post':
        result = orchestrator.generate_post(
            topic=args.topic,
            platform=args.platform,
            tone=args.tone,
            count=args.count
        )
        print(f"\n✅ Generated {len(result)} post(s)")
        for i, post in enumerate(result, 1):
            print(f"\n--- Post {i} ---")
            print(post)
    
    elif args.type == 'video':
        result = orchestrator.generate_video_script(
            topic=args.topic,
            duration=args.duration
        )
        print("\n✅ Video Script Generated:")
        print(json.dumps(result, indent=2))
    
    elif args.type == 'image':
        result = orchestrator.generate_image_prompt(
            topic=args.topic,
            style=args.style
        )
        print("\n✅ Image Prompt Generated:")
        print(result)
    
    elif args.type == 'youtube-package':
        result = orchestrator.generate_youtube_package(
            keyword=args.keyword
        )
        print("\n✅ YouTube Package Generated:")
        print(json.dumps(result, indent=2))
    
    return 0


def cmd_video(args: argparse.Namespace) -> int:
    """Generate video."""
    print(f"\n🎬 Creating Video (Method: {args.method})...\n")
    
    orchestrator = OmniOrchestrator()
    
    if args.method == 'colab':
        notebook_path = orchestrator.create_colab_notebook(
            script=args.script or "Amazing Video Content",
            output_name=args.output
        )
        print(f"\n✅ Colab Notebook Created: {notebook_path}")
        print("📝 Open it in Google Colab and run all cells!")
    
    elif args.method == 'local':
        video_path = orchestrator.create_local_video(
            script=args.script or "Sample Video",
            output_name=args.output
        )
        print(f"\n✅ Video Created: {video_path}")
    
    return 0


def cmd_colab(args: argparse.Namespace) -> int:
    """Create Colab notebook."""
    print("\n🔬 Creating Google Colab Notebook...\n")
    
    orchestrator = OmniOrchestrator()
    notebook_path = orchestrator.create_colab_notebook(
        script=args.script or "AI-Generated Video",
        output_name=args.output or "generated_video.mp4"
    )
    
    print(f"\n✅ Notebook created: {notebook_path}")
    print("\n📝 NEXT STEPS:")
    print("1. Go to https://colab.research.google.com/")
    print("2. Upload the notebook")
    print("3. Run all cells (Runtime > Run all)")
    print("4. Download your generated video!")
    print("\n🆓 100% FREE GPU acceleration!")
    
    return 0


def cmd_post(args: argparse.Namespace) -> int:
    """Post content."""
    print(f"\n📤 Posting to {args.platform}...\n")
    
    orchestrator = OmniOrchestrator()
    success = orchestrator.post_content(
        content=args.content,
        platform=args.platform,
        media_path=args.media
    )
    
    if success:
        print(f"\n✅ Successfully posted to {args.platform}!")
    else:
        print(f"\n⚠️  Posting failed. Check logs for details.")
    
    return 0 if success else 1


def cmd_auto(args: argparse.Namespace) -> int:
    """Start automatic mode."""
    print("\n🤖 Starting AUTOMATIC MODE...\n")
    print("="*60)
    print("✨ OMNI SOCIAL AUTO is now running 24/7!")
    print("⏰ Posts will be created and published automatically")
    print("📹 Videos will be generated on schedule")
    print("💾 Backups will be saved to Google Drive")
    print("\nPress Ctrl+C to stop\n")
    print("="*60)
    
    orchestrator = OmniOrchestrator()
    orchestrator.start_auto_scheduler()
    
    return 0


def cmd_backup(args: argparse.Namespace) -> int:
    """Backup to Google Drive."""
    print("\n💾 Backing up to Google Drive...\n")
    
    orchestrator = OmniOrchestrator()
    
    if args.target == 'all':
        success = orchestrator.backup_all_to_drive()
    elif args.target == 'videos':
        success = orchestrator.backup_videos_to_drive()
    elif args.target == 'images':
        success = orchestrator.backup_images_to_drive()
    elif args.target == 'logs':
        success = orchestrator.backup_logs_to_drive()
    
    if success:
        print("\n✅ Backup completed successfully!")
    else:
        print("\n⚠️  Backup failed. Make sure Google credentials are configured.")
    
    return 0 if success else 1


def main():
    """Main entry point"""
    print_banner()
    
    parser = argparse.ArgumentParser(
        description='OMNI SOCIAL AUTO - Complete Free Social Media Automation',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --setup                    # One-time setup wizard
  python main.py --status                   # Check system status
  python main.py --generate --type post     # Generate posts
  python main.py --video --method colab     # Create video with Colab
  python main.py --post "Hello" -p telegram # Post to Telegram
  python main.py --auto                     # Start auto mode (24/7)
  python main.py --backup --target all      # Backup everything to Drive

❤ Made with love for FREE automation forever!
        """
    )
    
    # Commands
    parser.add_argument('--setup', action='store_true', help='Run one-time setup wizard')
    parser.add_argument('--status', action='store_true', help='Show system status')
    parser.add_argument('--generate', action='store_true', help='Generate content')
    parser.add_argument('--video', action='store_true', help='Create video')
    parser.add_argument('--colab', action='store_true', help='Create Colab notebook')
    parser.add_argument('--post', type=str, help='Post content immediately')
    parser.add_argument('--auto', action='store_true', help='Start automatic mode (24/7)')
    parser.add_argument('--backup', action='store_true', help='Backup to Google Drive')
    
    # Options
    parser.add_argument('--type', type=str, choices=['post', 'video', 'image', 'youtube-package'], 
                       help='Content type to generate')
    parser.add_argument('--topic', type=str, default='technology', help='Content topic')
    parser.add_argument('--platform', '-p', type=str, 
                       choices=['telegram', 'discord', 'youtube', 'twitter', 'instagram', 'facebook', 'tiktok', 'linkedin', 'reddit'],
                       help='Target platform')
    parser.add_argument('--tone', type=str, default='friendly', 
                       choices=['friendly', 'professional', 'casual', 'enthusiastic'])
    parser.add_argument('--count', type=int, default=5, help='Number of posts to generate')
    parser.add_argument('--method', type=str, choices=['local', 'colab', 'ffmpeg'], default='local',
                       help='Video generation method')
    parser.add_argument('--script', type=str, help='Video script/content')
    parser.add_argument('--output', type=str, help='Output filename')
    parser.add_argument('--media', type=str, help='Media file path for posting')
    parser.add_argument('--keyword', type=str, help='SEO keyword for YouTube package')
    parser.add_argument('--style', type=str, default='realistic', help='Image style')
    parser.add_argument('--duration', type=int, default=60, help='Video duration in seconds')
    parser.add_argument('--target', type=str, choices=['all', 'videos', 'images', 'logs'], default='all',
                       help='Backup target')
    
    args = parser.parse_args()
    
    # Handle commands
    if args.setup:
        return cmd_setup(args)
    elif args.status:
        return cmd_status(args)
    elif args.generate:
        return cmd_generate(args)
    elif args.video:
        return cmd_video(args)
    elif args.colab:
        return cmd_colab(args)
    elif args.post:
        return cmd_post(args)
    elif args.auto:
        return cmd_auto(args)
    elif args.backup:
        return cmd_backup(args)
    else:
        parser.print_help()
        print("\n💡 Tip: Run '--setup' first to configure the system!")
        return 0


if __name__ == '__main__':
    sys.exit(main())
