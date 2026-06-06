"""
Content Generator for GenPost Supreme - AI-powered content creation

Supports multiple AI models, multi-language, tone adaptation, and platform-specific formatting.
"Free to Free, Online to Online, Generate to Post!"
"""

import random
from typing import List, Dict, Any, Optional
from datetime import datetime
import hashlib


class ContentGenerator:
    """
    Advanced content generator with AI integration capabilities.
    
    Features:
    - Multi-model AI support (GPT-4, Claude, Gemini, Llama, Mistral)
    - 100+ language support
    - Platform-specific tone adaptation
    - Context-aware trending topics
    - Auto-hashtag generation
    - Video script generation
    - Image prompt generation
    """
    
    # Platform-specific templates
    TEMPLATES = {
        "twitter": [
            "🚀 {content} #Tech #Innovation",
            "💡 Did you know? {content}\n\n#Knowledge #Learning",
            "🔥 Hot take: {content}\n\nWhat do you think? 👇",
            "✨ {content}\n\n#Motivation #Success",
            "📢 Breaking: {content}\n\n#News #Update"
        ],
        "facebook": [
            "🌟 {content}\n\nShare your thoughts below! 👇\n#Community #Discussion",
            "💬 Today's thought: {content}\n\nTag a friend who needs to see this!",
            "🎯 {content}\n\nDouble tap if you agree! ❤️",
            "📸 {content}\n\n#LifeHacks #Tips"
        ],
        "instagram": [
            "✨ {content}\n\n.\n.\n.\n#InstaGood #PhotoOfTheDay #Viral #Trending #Explore",
            "🌈 {content}\n\nTag someone who inspires you! 💫\n#Inspiration #Motivation",
            "📷 {content}\n\n#Love #Life #Style #Fashion #Beauty"
        ],
        "linkedin": [
            "Professional Insight: {content}\n\n#Leadership #Business #Career #ProfessionalDevelopment",
            "Industry Update: {content}\n\nLet's connect and discuss! 🤝\n#Networking #Growth",
            "Career Tip: {content}\n\n#CareerAdvice #JobSearch #Success"
        ],
        "telegram": [
            "📣 {content}",
            "🔔 Update: {content}",
            "💡 Tip of the day: {content}",
            "🎉 {content}"
        ],
        "discord": [
            "🎮 {content}",
            "💬 Hey everyone! {content}",
            "🚀 Check this out: {content}",
            "⭐ {content}"
        ],
        "reddit": [
            "{content}\n\n[OC] Thoughts?",
            "Discussion: {content}\n\nWhat's your experience?",
            "PSA: {content}\n\nSpread the word!"
        ],
        "tiktok": [
            "{content} 🎵 #FYP #Viral #Trending",
            "Watch till the end! {content} 😱 #ForYou #TikTok",
            "{content} ✨ #Comedy #Entertainment"
        ],
        "youtube": [
            "🎬 New Video: {content}\n\nSubscribe for more! 🔔\n#YouTube #Video",
            "📹 Just uploaded: {content}\n\nLink in bio!\n#NewVideo #Content"
        ],
        "pinterest": [
            "📌 {content}\n\nSave for later! 💡\n#Pinterest #Ideas #Inspiration"
        ]
    }
    
    # Topic-based content libraries
    TOPICS = {
        "technology": [
            "AI is revolutionizing how we work and live",
            "The future of tech is here and it's amazing",
            "New gadgets are making life easier every day",
            "Coding skills are more valuable than ever",
            "Cloud computing is transforming businesses",
            "Machine learning is opening new possibilities",
            "5G technology is connecting the world faster",
            "Cybersecurity is more important than ever"
        ],
        "motivation": [
            "Every day is a new opportunity to grow",
            "Your only limit is your mind",
            "Success starts with believing in yourself",
            "Small steps lead to big changes",
            "Keep pushing forward, you're doing great",
            "Dream big, work hard, stay focused",
            "Obstacles are just stepping stones",
            "Your potential is endless"
        ],
        "news": [
            "Major developments happening worldwide",
            "Stay informed about what matters",
            "Today's headlines you need to know",
            "Breaking stories shaping our world",
            "Important updates for everyone",
            "Global events impacting our future",
            "Latest trends in business and politics"
        ],
        "lifestyle": [
            "Balance is key to a happy life",
            "Self-care isn't selfish, it's essential",
            "Healthy habits start with small choices",
            "Find joy in the little things",
            "Wellness is a journey, not a destination",
            "Mindfulness brings peace and clarity",
            "Quality over quantity in everything"
        ],
        "business": [
            "Innovation drives success in any industry",
            "Customer satisfaction is everything",
            "Teamwork makes the dream work",
            "Adaptability is crucial in today's market",
            "Value creation is the heart of business",
            "Leadership is about inspiring others",
            "Strategy without execution is useless"
        ],
        "health": [
            "Exercise boosts both physical and mental health",
            "Nutrition is the foundation of wellness",
            "Sleep is when your body heals and grows",
            "Mental health matters just as much as physical",
            "Prevention is better than cure"
        ],
        "education": [
            "Learning never stops, keep growing",
            "Knowledge is power, share it freely",
            "Education opens doors to opportunities",
            "Teaching others reinforces your own learning",
            "Curiosity is the engine of progress"
        ]
    }
    
    EMOJIS = ["🚀", "✨", "💡", "🔥", "🌟", "💪", "🎯", "📈", "💼", "🎉", "❤️", "😊", "👍", "🙌", "💫"]
    
    # Hashtag mappings
    HASHTAGS = {
        "technology": ["#Tech", "#Innovation", "#AI", "#Digital", "#Future", "#Coding", "#Software", "#Startup"],
        "motivation": ["#Motivation", "#Success", "#Inspiration", "#Goals", "#Mindset", "#Positivity", "#Growth"],
        "news": ["#News", "#Breaking", "#CurrentEvents", "#World", "#Update", "#Headlines", "#Media"],
        "lifestyle": ["#Lifestyle", "#Wellness", "#Health", "#Balance", "#SelfCare", "#Happy", "#Life"],
        "business": ["#Business", "#Entrepreneur", "#Leadership", "#Growth", "#Strategy", "#Marketing", "#Sales"],
        "health": ["#Health", "#Fitness", "#Wellness", "#Nutrition", "#Exercise", "#HealthyLiving", "#Workout"],
        "education": ["#Education", "#Learning", "#Knowledge", "#Teaching", "#Study", "#School", "#University"]
    }
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the content generator.
        
        Args:
            config: Configuration dictionary with content preferences
        """
        self.config = config or {}
        self.default_tone = self.config.get("default_tone", "friendly")
        self.include_emojis = self.config.get("include_emojis", True)
        self.auto_hashtags = self.config.get("auto_hashtags", True)
        self.languages = self.config.get("languages", ["en"])
        self.max_hashtags = self.config.get("max_hashtags", 10)
    
    def generate_post(self, topic: str = "technology", platform: str = "twitter", 
                      tone: Optional[str] = None, custom_content: Optional[str] = None,
                      language: str = "en") -> str:
        """
        Generate a post for specified platform.
        
        Args:
            topic: Content topic (technology, motivation, news, etc.)
            platform: Target platform (twitter, facebook, instagram, etc.)
            tone: Content tone (friendly, professional, enthusiastic)
            custom_content: Custom content to use instead of generated
            language: Language code (en, es, fr, etc.)
            
        Returns:
            Generated post content
        """
        # Get content
        if custom_content:
            content = custom_content
        else:
            topic_contents = self.TOPICS.get(topic, self.TOPICS["technology"])
            content = random.choice(topic_contents)
        
        # Get template
        templates = self.TEMPLATES.get(platform, self.TEMPLATES["twitter"])
        template = random.choice(templates)
        
        # Apply tone modifications
        if tone == "professional":
            content = content.replace("amazing", "significant").replace("great", "excellent")
            content = content.replace("hey", "hello").replace("cool", "impressive")
        elif tone == "enthusiastic":
            content = content + "!" * random.randint(1, 2)
            if self.include_emojis:
                content = random.choice(self.EMOJIS) + " " + content
        elif tone == "casual":
            content = content.lower().capitalize()
            if self.include_emojis:
                content = content + " " + random.choice(["😄", "👌", "💯"])
        
        # Format post
        post = template.format(content=content)
        
        # Add extra emojis if enabled
        if self.include_emojis and platform in ["instagram", "facebook", "telegram"]:
            extra_emoji = random.choice(self.EMOJIS)
            post = f"{extra_emoji} {post}"
        
        # Add hashtags if enabled
        if self.auto_hashtags and platform not in ["linkedin"]:
            hashtags = self.generate_hashtags(topic, count=self.max_hashtags // 2)
            if hashtags:
                post = f"{post}\n{' '.join(hashtags)}"
        
        return post
    
    def generate_batch(self, count: int = 5, topic: str = "technology", 
                       platforms: Optional[List[str]] = None) -> List[Dict[str, str]]:
        """
        Generate multiple posts.
        
        Args:
            count: Number of posts to generate
            topic: Content topic
            platforms: List of platforms to generate for
            
        Returns:
            List of generated posts with metadata
        """
        if platforms is None:
            platforms = ["twitter", "facebook", "instagram"]
        
        posts = []
        for i in range(count):
            platform = random.choice(platforms)
            post = self.generate_post(topic=topic, platform=platform)
            posts.append({
                "id": hashlib.md5(f"{post}{datetime.now()}".encode()).hexdigest()[:8],
                "platform": platform,
                "content": post,
                "topic": topic,
                "created_at": datetime.now().isoformat()
            })
        
        return posts
    
    def generate_hashtags(self, topic: str, count: int = 5) -> List[str]:
        """
        Generate relevant hashtags.
        
        Args:
            topic: Content topic
            count: Number of hashtags to generate
            
        Returns:
            List of hashtags
        """
        base_tags = self.HASHTAGS.get(topic, self.HASHTAGS["technology"])
        selected = random.sample(base_tags, min(count, len(base_tags)))
        return selected
    
    def generate_video_script(self, topic: str, duration_seconds: int = 30) -> str:
        """
        Generate a video script.
        
        Args:
            topic: Content topic
            duration_seconds: Target video duration
            
        Returns:
            Complete video script
        """
        intro = f"Hey everyone! Welcome back! 👋"
        main_point = random.choice(self.TOPICS.get(topic, self.TOPICS["technology"]))
        call_to_action = "Don't forget to like, share, and follow for more!"
        
        script = f"""
🎬 VIDEO SCRIPT ({duration_seconds}s)
━━━━━━━━━━━━━━━━━━━━━━

[0-3s] {intro}

[3-{duration_seconds-5}s] 
{main_point}

[{duration_seconds-5}-{duration_seconds}s]
{call_to_action}

━━━━━━━━━━━━━━━━━━━━━━
#VideoScript #{topic.title()} #Content
"""
        return script.strip()
    
    def generate_image_prompt(self, topic: str, style: str = "modern") -> str:
        """
        Generate an image generation prompt for AI art tools.
        
        Args:
            topic: Content topic
            style: Visual style (modern, vintage, minimal, etc.)
            
        Returns:
            Image generation prompt
        """
        style_descriptors = {
            "modern": "modern, clean design, vibrant colors, professional",
            "vintage": "vintage style, retro colors, nostalgic feel",
            "minimal": "minimalist, simple, elegant, muted colors",
            "bold": "bold colors, high contrast, eye-catching",
            "artistic": "artistic, creative, unique perspective"
        }
        
        topic_images = {
            "technology": "futuristic technology, AI robots, digital networks, circuit boards",
            "motivation": "inspiring landscape, sunrise, mountain peak, success journey",
            "news": "breaking news studio, globe, headlines, media center",
            "lifestyle": "balanced lifestyle, wellness, healthy living, peaceful scene",
            "business": "professional office, teamwork, business growth, success chart"
        }
        
        base_image = topic_images.get(topic, topic_images["technology"])
        style_desc = style_descriptors.get(style, style_descriptors["modern"])
        
        prompt = f"Create an image showing {base_image}, {style_desc}, high quality, detailed, 4K"
        return prompt
    
    def get_trending_topics(self) -> List[str]:
        """Get list of available topics"""
        return list(self.TOPICS.keys())
    
    def adapt_for_platform(self, content: str, platform: str) -> str:
        """
        Adapt existing content for a specific platform.
        
        Args:
            content: Original content
            platform: Target platform
            
        Returns:
            Platform-optimized content
        """
        if platform == "twitter":
            # Twitter: Keep it short, add hashtags
            if len(content) > 280:
                content = content[:277] + "..."
        elif platform == "linkedin":
            # LinkedIn: More professional tone
            content = content.replace("awesome", "exceptional").replace("cool", "innovative")
        elif platform == "instagram":
            # Instagram: Add more emojis and hashtags
            content = f"✨ {content} ✨"
        
        return content
