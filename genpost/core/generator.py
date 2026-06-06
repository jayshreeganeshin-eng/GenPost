"""Content Generator for GenPost - AI-powered post creation"""

import random
from typing import List, Dict, Any, Optional
from datetime import datetime
import hashlib

class ContentGenerator:
    """Generates engaging social media content"""
    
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
        ]
    }
    
    TOPICS = {
        "technology": [
            "AI is revolutionizing how we work and live",
            "The future of tech is here and it's amazing",
            "New gadgets are making life easier every day",
            "Coding skills are more valuable than ever",
            "Cloud computing is transforming businesses"
        ],
        "motivation": [
            "Every day is a new opportunity to grow",
            "Your only limit is your mind",
            "Success starts with believing in yourself",
            "Small steps lead to big changes",
            "Keep pushing forward, you're doing great"
        ],
        "news": [
            "Major developments happening worldwide",
            "Stay informed about what matters",
            "Today's headlines you need to know",
            "Breaking stories shaping our world",
            "Important updates for everyone"
        ],
        "lifestyle": [
            "Balance is key to a happy life",
            "Self-care isn't selfish, it's essential",
            "Healthy habits start with small choices",
            "Find joy in the little things",
            "Wellness is a journey, not a destination"
        ],
        "business": [
            "Innovation drives success in any industry",
            "Customer satisfaction is everything",
            "Teamwork makes the dream work",
            "Adaptability is crucial in today's market",
            "Value creation is the heart of business"
        ]
    }
    
    EMOJIS = ["🚀", "✨", "💡", "🔥", "🌟", "💪", "🎯", "📈", "💼", "🎉", "❤️", "😊", "👍", "🙌", "💫"]
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.default_tone = self.config.get("default_tone", "friendly")
        self.include_emojis = self.config.get("include_emojis", True)
        self.auto_hashtags = self.config.get("auto_hashtags", True)
    
    def generate_post(self, topic: str = "technology", platform: str = "twitter", 
                      tone: Optional[str] = None, custom_content: Optional[str] = None) -> str:
        """Generate a post for specified platform"""
        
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
        elif tone == "enthusiastic":
            content = content + "!" * random.randint(1, 2)
            if self.include_emojis:
                content = random.choice(self.EMOJIS) + " " + content
        
        # Format post
        post = template.format(content=content)
        
        # Add extra emojis if enabled
        if self.include_emojis and platform in ["instagram", "facebook", "telegram"]:
            extra_emoji = random.choice(self.EMOJIS)
            post = f"{extra_emoji} {post}"
        
        return post
    
    def generate_batch(self, count: int = 5, topic: str = "technology", 
                       platforms: Optional[List[str]] = None) -> List[Dict[str, str]]:
        """Generate multiple posts"""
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
        """Generate relevant hashtags"""
        hashtag_map = {
            "technology": ["#Tech", "#Innovation", "#AI", "#Digital", "#Future"],
            "motivation": ["#Motivation", "#Success", "#Inspiration", "#Goals", "#Mindset"],
            "news": ["#News", "#Breaking", "#CurrentEvents", "#World", "#Update"],
            "lifestyle": ["#Lifestyle", "#Wellness", "#Health", "#Balance", "#SelfCare"],
            "business": ["#Business", "#Entrepreneur", "#Leadership", "#Growth", "#Strategy"]
        }
        
        base_tags = hashtag_map.get(topic, hashtag_map["technology"])
        selected = random.sample(base_tags, min(count, len(base_tags)))
        return selected
    
    def generate_video_script(self, topic: str, duration_seconds: int = 30) -> str:
        """Generate a simple video script"""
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
    
    def get_trending_topics(self) -> List[str]:
        """Get list of trending topics"""
        return list(self.TOPICS.keys())
