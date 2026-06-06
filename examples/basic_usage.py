#!/usr/bin/env python3
"""
GenPost - Example Usage Script
Demonstrates how to use the GenPost library for social media posting and video generation
"""

from social_poster import SocialMediaManager, PostGenerator, ConfigManager


def example_basic_usage():
    """Basic usage example"""
    print("=" * 60)
    print("BASIC USAGE EXAMPLE")
    print("=" * 60)
    
    # Initialize manager
    manager = SocialMediaManager()
    
    # Generate a post
    post = manager.generate_post(
        topic="Artificial Intelligence",
        platform="twitter",
        tone="friendly"
    )
    
    print("\nGenerated Twitter Post:")
    print("-" * 40)
    print(post)
    print("-" * 40)
    
    return post


def example_batch_generation():
    """Batch post generation example"""
    print("\n" + "=" * 60)
    print("BATCH GENERATION EXAMPLE")
    print("=" * 60)
    
    manager = SocialMediaManager()
    
    # Generate multiple posts
    posts = manager.generate_batch_posts(
        topics=["AI", "Technology", "Innovation"],
        platforms=["twitter", "linkedin", "facebook"],
        count=2,
        tone="professional"
    )
    
    print("\nGenerated Posts by Platform:")
    for platform, platform_posts in posts.items():
        print(f"\n{platform.upper()}:")
        for i, post in enumerate(platform_posts, 1):
            print(f"  {i}. {post[:100]}...")
    
    return posts


def example_video_generation():
    """Video generation example"""
    print("\n" + "=" * 60)
    print("VIDEO GENERATION EXAMPLE")
    print("=" * 60)
    
    manager = SocialMediaManager()
    
    # Create Colab notebook for video generation
    result = manager.generate_video(
        method="google_colab",
        script="Welcome to our amazing channel! Today we explore the future of technology.",
        images=["image1.jpg", "image2.jpg", "image3.jpg"],
        duration=30,
        resolution="1080p"
    )
    
    print("\nVideo Generation Result:")
    print(f"Success: {result['success']}")
    print(f"Message: {result.get('message', 'N/A')}")
    if 'notebook_path' in result:
        print(f"Notebook: {result['notebook_path']}")
        print(f"Upload to: {result.get('colab_url', 'Google Colab')}")
    
    return result


def example_telegram_posting():
    """Telegram posting example (without API restrictions)"""
    print("\n" + "=" * 60)
    print("TELEGRAM POSTING EXAMPLE")
    print("=" * 60)
    
    manager = SocialMediaManager()
    
    # Generate post
    post = manager.generate_post(
        topic="Tech News",
        platform="telegram",
        tone="enthusiastic"
    )
    
    print("\nGenerated Telegram Post:")
    print("-" * 40)
    print(post)
    print("-" * 40)
    
    # Note: To actually post, you need credentials
    print("\nTo post to Telegram, provide credentials:")
    print("  credentials = {")
    print("      'bot_token': 'YOUR_BOT_TOKEN',")
    print("      'chat_id': 'YOUR_CHAT_ID'")
    print("  }")
    print("  result = manager.post_without_api('telegram', post, credentials)")
    
    return post


def example_config_management():
    """Configuration management example"""
    print("\n" + "=" * 60)
    print("CONFIGURATION MANAGEMENT EXAMPLE")
    print("=" * 60)
    
    config = ConfigManager()
    
    # Show current config structure
    print("\nCurrent Configuration Structure:")
    print(f"API Keys configured: {[k for k, v in config.config.get('api_keys', {}).items() if v]}")
    print(f"Default video method: {config.get('video_generation.default_method')}")
    print(f"Browser for automation: {config.get('automation.browser')}")
    
    # Set an API key (example only - don't commit real keys!)
    # config.set_api_key("twitter", "your_twitter_api_key")
    
    return config


def main():
    """Run all examples"""
    print("\n🚀 GenPost - Social Media Auto-Poster & Content Generator 🚀")
    print("=" * 60)
    print("Free to free, online to online, generate to post! ❤️")
    print("=" * 60)
    
    try:
        # Run examples
        example_basic_usage()
        example_batch_generation()
        example_video_generation()
        example_telegram_posting()
        example_config_management()
        
        print("\n" + "=" * 60)
        print("✅ All examples completed successfully!")
        print("=" * 60)
        
        print("\n📝 Next Steps:")
        print("1. Create a config.json file with your API keys")
        print("2. Run the examples with real credentials")
        print("3. Start posting to social media!")
        print("\n💡 Remember: Keep your API keys secure!")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        print("\nMake sure all dependencies are installed:")
        print("  pip install -r requirements.txt")


if __name__ == "__main__":
    main()
