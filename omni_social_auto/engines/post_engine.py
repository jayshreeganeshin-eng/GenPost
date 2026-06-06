"""
OMNI SOCIAL AUTO - Post Engine
Generates text posts, captions, scripts for all platforms
100% FREE with smart templates
"""

import random
from datetime import datetime
from typing import List, Dict, Any


class PostEngine:
    """Generate social media posts with smart templates"""
    
    # Platform-specific templates
    TEMPLATES = {
        'telegram': [
            "🚀 {content}\n\n{hashtags}",
            "💡 Did you know? {content}\n\n{hashtags}",
            "🔥 Hot topic: {content}\n\nJoin the conversation! {hashtags}",
            "✨ {content}\n\nWhat do you think? 👇\n\n{hashtags}",
            "📢 Breaking: {content}\n\n{hashtags}"
        ],
        'discord': [
            "👋 Hey everyone! {content}\n\n{hashtags}",
            "💬 Discussion time: {content}\n\n{hashtags}",
            "🎉 Check this out: {content}\n\n{hashtags}",
            "🤔 Question: {content}\n\n{hashtags}"
        ],
        'twitter': [
            "{content}\n\n{hashtags}",
            "🧵 Thread: {content}\n\n{hashtags}",
            "Just discovered: {content} 🤯\n\n{hashtags}",
            "Hot take: {content}\n\n{hashtags}"
        ],
        'instagram': [
            "{content}\n\n.\n.\n.\n{hashtags}",
            "✨ {content} ✨\n\n{hashtags}",
            "📸 {content}\n\n{hashtags}",
            "Loving this! {content}\n\n{hashtags}"
        ],
        'youtube': [
            "{content}\n\n{hashtags}",
            "New video alert! 🎬 {content}\n\n{hashtags}",
            "Watch now: {content}\n\n{hashtags}"
        ],
        'linkedin': [
            "Professional insight: {content}\n\n{hashtags}",
            "Industry update: {content}\n\n{hashtags}",
            "Career tip: {content}\n\n{hashtags}"
        ],
        'facebook': [
            "{content}\n\n{hashtags}",
            "Share if you agree! {content}\n\n{hashtags}",
            "Community post: {content}\n\n{hashtags}"
        ],
        'tiktok': [
            "{content}\n\n{hashtags}",
            "Trending now: {content}\n\n{hashtags}",
            "You need to see this! {content}\n\n{hashtags}"
        ],
        'reddit': [
            "{content}\n\n{hashtags}",
            "AMA about: {content}\n\n{hashtags}",
            "Discussion: {content}\n\n{hashtags}"
        ]
    }
    
    # Hashtags by topic
    HASHTAGS = {
        'technology': ['#Tech', '#Innovation', '#AI', '#Future', '#Coding', '#Software', '#Digital', '#TechNews'],
        'motivation': ['#Motivation', '#Inspiration', '#Success', '#Mindset', '#Goals', '#PositiveVibes', '#Growth', '#Hustle'],
        'news': ['#News', '#Breaking', '#CurrentEvents', '#WorldNews', '#Update', '#Trending', '#Headlines'],
        'lifestyle': ['#Lifestyle', '#Wellness', '#Health', '#Fitness', '#Travel', '#Food', '#Fashion', '#Life'],
        'business': ['#Business', '#Entrepreneur', '#Startup', '#Marketing', '#Finance', '#Leadership', '#Success', '#Economy'],
        'entertainment': ['#Entertainment', '#Movies', '#Music', '#Gaming', '#Fun', '#Memes', '#Viral'],
        'education': ['#Education', '#Learning', '#Knowledge', '#Study', '#Teaching', '#School', '#University']
    }
    
    # Emojis by tone
    EMOJIS = {
        'friendly': ['😊', '👋', '✨', '💖', '🌟', '😄', '🎉'],
        'professional': ['💼', '📊', '📈', '✅', '🎯', '💡', '🤝'],
        'casual': ['😎', '👍', '🔥', '💯', '🙌', '😂', '🎊'],
        'enthusiastic': ['🚀', '⚡', '💥', '🎆', '🌈', '💫', '🎪']
    }
    
    def generate(self, topic: str, platform: str, tone: str = 'friendly',
                include_hashtags: bool = True, include_emojis: bool = True) -> str:
        """Generate a social media post"""
        
        # Get content based on topic
        content = self._generate_content(topic, tone)
        
        # Add emojis if enabled
        if include_emojis and tone in self.EMOJIS:
            emoji = random.choice(self.EMOJIS[tone])
            content = f"{emoji} {content}"
        
        # Get template
        templates = self.TEMPLATES.get(platform, self.TEMPLATES['telegram'])
        template = random.choice(templates)
        
        # Generate hashtags
        hashtags = ""
        if include_hashtags:
            hashtag_list = self.HASHTAGS.get(topic, self.HASHTAGS['technology'])
            hashtags = " ".join(random.sample(hashtag_list, min(5, len(hashtag_list))))
        
        # Format post
        post = template.format(content=content, hashtags=hashtags)
        
        return post
    
    def _generate_content(self, topic: str, tone: str) -> str:
        """Generate content based on topic and tone"""
        
        content_templates = {
            'technology': [
                "AI is revolutionizing how we work and live. The future is here!",
                "New programming frameworks are making development faster than ever.",
                "Cloud computing continues to transform business operations globally.",
                "Cybersecurity is more important than ever in our digital age.",
                "Machine learning models are becoming incredibly sophisticated."
            ],
            'motivation': [
                "Every expert was once a beginner. Keep practicing!",
                "Your only limit is your mind. Break free and achieve greatness!",
                "Success is not final, failure is not fatal: it is the courage to continue.",
                "Believe in yourself and all that you are.",
                "The only way to do great work is to love what you do."
            ],
            'news': [
                "Breaking: Major developments in global markets today.",
                "Update: New policies announced affecting millions.",
                "Today's top story: Innovation meets tradition.",
                "Developing: Experts weigh in on recent events."
            ],
            'lifestyle': [
                "Balance is key to a happy and healthy life.",
                "Small changes can lead to big transformations.",
                "Take time to appreciate the little things today.",
                "Wellness is a journey, not a destination."
            ],
            'business': [
                "Entrepreneurship is about solving problems creatively.",
                "Market trends show promising growth in tech sector.",
                "Leadership is about empowering others to succeed.",
                "Innovation drives business success in competitive markets."
            ]
        }
        
        contents = content_templates.get(topic, content_templates['technology'])
        return random.choice(contents)
    
    def generate_video_script(self, topic: str, duration_seconds: int = 60) -> Dict[str, Any]:
        """Generate a video script"""
        
        words_per_minute = 150
        total_words = (duration_seconds / 60) * words_per_minute
        
        intro_templates = [
            "Hey everyone! Welcome back to the channel.",
            "What's up, friends? Today we're talking about something amazing.",
            "Hello and welcome! You won't believe what we're covering today."
        ]
        
        outro_templates = [
            "Thanks for watching! Don't forget to like and subscribe.",
            "That's all for today! See you in the next video.",
            "Hope you enjoyed! Drop a comment below and subscribe for more."
        ]
        
        script = {
            "title": f"Amazing {topic.title()} Video",
            "duration": duration_seconds,
            "estimated_words": int(total_words),
            "intro": random.choice(intro_templates),
            "main_points": [
                f"Point 1: Key insight about {topic}",
                f"Point 2: Why {topic} matters today",
                f"Point 3: Future of {topic}",
                f"Point 4: Practical tips for {topic}"
            ],
            "outro": random.choice(outro_templates),
            "call_to_action": "Like, comment, and subscribe for more content!",
            "hashtags": self.HASHTAGS.get(topic, ['#Content'])[:5]
        }
        
        return script
    
    def generate_youtube_package(self, keyword: str) -> Dict[str, Any]:
        """Generate complete YouTube SEO package"""
        
        title_templates = [
            f"The Ultimate Guide to {keyword}",
            f"{keyword} Explained in 10 Minutes",
            f"Everything You Need to Know About {keyword}",
            f"How to Master {keyword} Fast",
            f"{keyword} Secrets Nobody Tells You"
        ]
        
        description = f"""🎬 Welcome to this comprehensive video about {keyword}!

In this video, you'll discover:
✅ Key concepts about {keyword}
✅ Practical tips and tricks
✅ Common mistakes to avoid
✅ Advanced techniques

📌 Timestamps:
0:00 - Introduction
1:00 - Basics of {keyword}
3:00 - Advanced Tips
7:00 - Common Mistakes
9:00 - Conclusion

🔔 Don't forget to SUBSCRIBE for more content like this!

#{" #".join(keyword.split()[:3])}
"""
        
        tags = [
            keyword,
            f"{keyword} tutorial",
            f"{keyword} guide",
            f"learn {keyword}",
            f"{keyword} explained",
            f"{keyword} tips",
            f"{keyword} tricks",
            f"how to {keyword}"
        ]
        
        return {
            "title": random.choice(title_templates),
            "description": description,
            "tags": tags,
            "category": "Education",
            "thumbnail_prompt": f"Eye-catching thumbnail about {keyword} with bold text",
            "keywords": keyword.split()
        }


# Initialize instance
post_engine = PostEngine()
