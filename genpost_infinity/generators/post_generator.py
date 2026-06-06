"""
Post Generator - AI-powered content generation for all platforms
"""

import random
from datetime import datetime
from typing import Dict, List, Optional
from pathlib import Path


class PostGenerator:
    """Generates engaging social media posts"""
    
    # Topic-based templates
    TEMPLATES = {
        "motivation": [
            "💪 {quote}\n\n#Motivation #Success #Mindset",
            "🌟 Today's reminder: {message}\n\n#Inspiration #Growth",
            "🔥 {wisdom}\n\nWhat's your goal today? 👇\n\n#Goals #Hustle",
            "✨ Believe in yourself! {affirmation}\n\n#PositiveVibes #BelieveInYourself",
            "🚀 {action_tip}\n\nStart now! ⏰\n\n#TakeAction #NoExcuses"
        ],
        "technology": [
            "🤖 {tech_news}\n\n#AI #Technology #Innovation",
            "💡 Did you know? {tech_fact}\n\n#TechFacts #Learning",
            "🔧 New tool alert: {tool_name} - {description}\n\n#DevTools #Productivity",
            "📱 Tech tip: {tip}\n\n#TechTips #LifeHack",
            "🌐 The future is here: {future_tech}\n\n#FutureTech #Innovation"
        ],
        "news": [
            "📰 Breaking: {headline}\n\n#News #Breaking",
            "🗞️ Today's top story: {story}\n\n#CurrentEvents #News",
            "⚡ Update: {update}\n\n#NewsUpdate #StayInformed",
            "🌍 World news: {world_news}\n\n#WorldNews #Global",
            "📊 Trending: {trending_topic}\n\n#Trending #Viral"
        ],
        "lifestyle": [
            "🌸 {lifestyle_tip}\n\n#Lifestyle #Wellness",
            "☕ Morning vibes: {morning_thought}\n\n#MorningRoutine #SelfCare",
            "🧘‍♀️ Remember to: {wellness_reminder}\n\n#MentalHealth #Balance",
            "🍎 Health tip: {health_tip}\n\n#HealthyLiving #Wellness",
            "🎨 Find joy in: {joy_suggestion}\n\n#Happiness #Joy"
        ],
        "business": [
            "💼 Business insight: {insight}\n\n#Business #Entrepreneurship",
            "📈 Market update: {market_news}\n\n#Finance #Investing",
            "🎯 Strategy tip: {strategy}\n\n#BusinessStrategy #Growth",
            "💰 Money tip: {money_tip}\n\n#FinancialFreedom #Money",
            "🤝 Networking tip: {networking_tip}\n\n#Networking #Career"
        ]
    }
    
    # Platform-specific optimizations
    PLATFORM_SPECS = {
        "twitter": {"max_length": 280, "hashtag_limit": 3, "supports_threads": True},
        "facebook": {"max_length": 63206, "hashtag_limit": 5, "supports_long_form": True},
        "instagram": {"max_length": 2200, "hashtag_limit": 30, "supports_captions": True},
        "linkedin": {"max_length": 3000, "hashtag_limit": 5, "professional_tone": True},
        "tiktok": {"max_length": 2200, "video_focused": True, "trend_oriented": True},
        "youtube": {"title_max": 100, "description_max": 5000, "tag_limit": 500},
        "reddit": {"max_length": 40000, "markdown_support": True, "subreddit_specific": True},
        "telegram": {"max_length": 4096, "supports_markdown": True, "supports_media": True},
        "discord": {"max_length": 2000, "supports_embeds": True, "supports_reactions": True},
        "pinterest": {"max_length": 500, "image_focused": True, "seo_important": True}
    }
    
    def __init__(self):
        self.quotes = self._load_quotes()
        self.facts = self._load_facts()
    
    def _load_quotes(self) -> Dict[str, List[str]]:
        """Load motivational quotes by category"""
        return {
            "motivation": [
                "The only way to do great work is to love what you do.",
                "Believe you can and you're halfway there.",
                "Success is not final, failure is not fatal.",
                "Dream big and dare to fail.",
                "Your limitation—it's only your imagination."
            ],
            "business": [
                "Innovation distinguishes between a leader and a follower.",
                "The best time to plant a tree was 20 years ago. The second best time is now.",
                "Opportunities don't happen. You create them.",
                "Don't be afraid to give up the good to go for the great."
            ],
            "technology": [
                "Technology is best when it brings people together.",
                "It's not a bug – it's an undocumented feature.",
                "Simplicity is the soul of efficiency.",
                "Code is like humor. When you have to explain it, it's bad."
            ]
        }
    
    def _load_facts(self) -> Dict[str, List[str]]:
        """Load interesting facts"""
        return {
            "technology": [
                "The first computer virus was created in 1983.",
                "Python is named after Monty Python, not the snake.",
                "The average person spends 2.5 hours on social media daily.",
                "90% of the world's data was created in the last 2 years."
            ],
            "general": [
                "Honey never spoils.",
                "Octopuses have three hearts.",
                "Bananas are berries, but strawberries aren't.",
                "A group of flamingos is called a 'flamboyance'."
            ]
        }
    
    def generate(self, topic: str = "motivation", platform: str = "twitter", 
                 tone: str = "friendly", count: int = 1) -> List[Dict]:
        """Generate posts for specified topic and platform"""
        
        if topic not in self.TEMPLATES:
            topic = "motivation"
        
        templates = self.TEMPLATES[topic]
        posts = []
        
        for i in range(count):
            template = random.choice(templates)
            post_content = self._fill_template(template, topic, tone)
            
            # Optimize for platform
            optimized = self._optimize_for_platform(post_content, platform)
            
            posts.append({
                "content": optimized["text"],
                "platform": platform,
                "topic": topic,
                "tone": tone,
                "hashtags": optimized.get("hashtags", []),
                "metadata": {
                    "generated_at": datetime.now().isoformat(),
                    "character_count": len(optimized["text"]),
                    "template_used": template[:50]
                }
            })
        
        return posts
    
    def _fill_template(self, template: str, topic: str, tone: str) -> str:
        """Fill template placeholders with content"""
        replacements = {
            "{quote}": random.choice(self.quotes.get(topic, self.quotes["motivation"])),
            "{message}": self._generate_message(topic, tone),
            "{wisdom}": self._generate_wisdom(topic),
            "{affirmation}": self._generate_affirmation(tone),
            "{action_tip}": self._generate_action_tip(topic),
            "{tech_news}": "AI continues to revolutionize industries worldwide",
            "{tech_fact}": random.choice(self.facts.get("technology", ["Tech is amazing!"])),
            "{tool_name}": "GenPost Infinity",
            "{description}": "Free social media automation for everyone",
            "{tip}": "Automate your social media posting to save time",
            "{future_tech}": "AI-powered content creation is the future",
            "{headline}": "Major breakthrough announced today",
            "{story}": "Developers worldwide embrace open-source tools",
            "{update}": "New features rolling out globally",
            "{world_news}": "Global collaboration reaches new heights",
            "{trending_topic}": "#FreeToFree is trending",
            "{lifestyle_tip}": "Take 5 minutes today for mindfulness",
            "{morning_thought}": "Every morning is a fresh start",
            "{wellness_reminder}": "Drink water and take breaks",
            "{health_tip}": "Walk 30 minutes daily for better health",
            "{joy_suggestion}": "Small moments of gratitude",
            "{insight}": "Customer focus drives business success",
            "{market_news}": "Markets show positive growth trends",
            "{strategy}": "Focus on value creation first",
            "{money_tip}": "Save at least 20% of income",
            "{networking_tip}": "Help others without expecting returns"
        }
        
        result = template
        for placeholder, value in replacements.items():
            result = result.replace(placeholder, value)
        
        return result
    
    def _generate_message(self, topic: str, tone: str) -> str:
        """Generate contextual message"""
        messages = {
            "motivation": ["Keep pushing forward!", "You've got this!", "Every step counts!"],
            "technology": ["Innovation never stops!", "The future is exciting!", "Build something amazing!"],
            "news": ["Stay informed!", "Knowledge is power!", "Share the news!"],
            "lifestyle": ["Live your best life!", "Balance is key!", "Enjoy the journey!"],
            "business": ["Success awaits!", "Grow your empire!", "Value creates value!"]
        }
        return random.choice(messages.get(topic, ["Great things ahead!"]))
    
    def _generate_wisdom(self, topic: str) -> str:
        """Generate wisdom quote"""
        wisdoms = {
            "motivation": ["Persistence beats talent when talent doesn't persist.", 
                          "Your only competition is who you were yesterday.",
                          "Small progress is still progress."],
            "technology": ["Code is poetry written for machines.",
                          "The best interface is no interface.",
                          "Debug twice, code once."],
            "business": ["Revenue is vanity, profit is sanity.",
                        "Culture eats strategy for breakfast.",
                        "Customers first, profits follow."]
        }
        return random.choice(wisdoms.get(topic, ["Wisdom comes with experience."]))
    
    def _generate_affirmation(self, tone: str) -> str:
        """Generate positive affirmation"""
        affirmations = [
            "I am capable of achieving great things.",
            "Today I choose happiness and productivity.",
            "I attract positive energy and opportunities.",
            "My potential is limitless.",
            "I am grateful for this moment."
        ]
        return random.choice(affirmations)
    
    def _generate_action_tip(self, topic: str) -> str:
        """Generate actionable tip"""
        tips = {
            "motivation": ["Write down 3 goals for today.", "Do one thing that scares you.", "Help someone else succeed."],
            "technology": ["Learn one new tech concept today.", "Refactor old code.", "Contribute to open source."],
            "business": ["Reach out to a potential client.", "Review your metrics.", "Plan next week's priorities."]
        }
        return random.choice(tips.get(topic, ["Take one small step forward."]))
    
    def _optimize_for_platform(self, text: str, platform: str) -> Dict:
        """Optimize content for specific platform"""
        specs = self.PLATFORM_SPECS.get(platform, {})
        
        # Extract hashtags
        hashtags = [word for word in text.split() if word.startswith('#')]
        
        # Limit hashtags based on platform
        hashtag_limit = specs.get("hashtag_limit", 10)
        if len(hashtags) > hashtag_limit:
            hashtags = hashtags[:hashtag_limit]
            # Remove extra hashtags from text
            for tag in hashtags[hashtag_limit:]:
                text = text.replace(tag, "")
        
        # Truncate if too long
        max_length = specs.get("max_length", 10000)
        if len(text) > max_length:
            text = text[:max_length-3] + "..."
        
        return {
            "text": text.strip(),
            "hashtags": hashtags
        }
    
    def generate_batch(self, topics: List[str], platforms: List[str], 
                       count_per_topic: int = 5) -> List[Dict]:
        """Generate batch of posts for multiple topics and platforms"""
        all_posts = []
        
        for topic in topics:
            for platform in platforms:
                posts = self.generate(topic, platform, count=count_per_topic)
                all_posts.extend(posts)
        
        return all_posts
    
    def generate_seo_metadata(self, title: str, description: str, 
                              platform: str = "youtube") -> Dict:
        """Generate SEO metadata for content"""
        
        # Generate tags based on content
        keywords = set(title.lower().split() + description.lower().split())
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for'}
        tags = [word for word in keywords if word not in stop_words and len(word) > 3]
        
        # Platform-specific optimization
        if platform == "youtube":
            return {
                "title": title[:100],
                "description": description[:5000],
                "tags": tags[:50],
                "category": "Education",
                "thumbnail_suggestion": f"Thumbnail for: {title}"
            }
        elif platform == "pinterest":
            return {
                "title": title[:100],
                "description": description[:500],
                "board_suggestions": tags[:5],
                "pin_tags": tags[:20]
            }
        
        return {"tags": tags, "keywords": list(keywords - stop_words)}
