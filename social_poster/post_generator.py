"""
Post Generator Module
Generates engaging social media posts using AI and templates
"""

import random
from typing import List, Dict, Optional, Any
from datetime import datetime


class PostGenerator:
    """Generates social media posts for various platforms"""
    
    def __init__(self):
        """Initialize PostGenerator"""
        self.templates = self._load_templates()
        self.hashtag_sets = self._load_hashtags()
    
    def _load_templates(self) -> Dict[str, List[str]]:
        """Load post templates for different platforms"""
        return {
            "twitter": [
                "🚀 {topic} is changing the game! Here's what you need to know: {content}",
                "Just discovered something amazing about {topic}! 💡 {content}",
                "Hot take: {topic} {content} #Thoughts",
                "Breaking: {content} 📢 This changes everything about {topic}!",
                "Quick thread on {topic}: 🧵 {content}"
            ],
            "facebook": [
                "🌟 Exciting news about {topic}! {content}\n\nWhat are your thoughts? Share below! 👇",
                "Hey friends! Wanted to share this about {topic}: {content}\n\n#Community #Discussion",
                "Did you know? {content}\n\nThis is so relevant to {topic} these days! 🤔",
                "Sharing some insights on {topic}: {content}\n\nFeel free to ask questions!"
            ],
            "instagram": [
                "✨ {content}\n\n.\n.\n.\n#{topic} #instagood #photooftheday",
                "Living for moments like these! 📸 {content}\n\n#{topic} #lifestyle #vibes",
                "New post alert! 🚨 {content}\n\n#{topic} #newpost #trending"
            ],
            "linkedin": [
                "Professional insight on {topic}: {content}\n\n#ProfessionalDevelopment #Industry",
                "Excited to share my thoughts on {topic}: {content}\n\n#Leadership #Innovation",
                "Key takeaway from my research on {topic}: {content}\n\n#Business #Growth"
            ],
            "reddit": [
                "TIL about {topic}: {content}",
                "Discussion: What do you think about {topic}? {content}",
                "Share your experiences with {topic}: {content}"
            ],
            "telegram": [
                "📢 {content}\n\nRead more about {topic}",
                "🔥 Breaking: {content}",
                "💬 Community update: {content}"
            ],
            "discord": [
                "Hey everyone! 👋 {content}",
                "Quick update: {content}",
                "Anyone else interested in {topic}? {content}"
            ]
        }
    
    def _load_hashtags(self) -> Dict[str, List[str]]:
        """Load hashtag sets for different topics"""
        return {
            "technology": ["#tech", "#innovation", "#AI", "#future", "#digital"],
            "business": ["#business", "#entrepreneur", "#startup", "#success", "#growth"],
            "lifestyle": ["#lifestyle", "#wellness", "#motivation", "#inspiration", "#life"],
            "education": ["#education", "#learning", "#knowledge", "#study", "#teaching"],
            "entertainment": ["#entertainment", "#fun", "#movies", "#music", "#art"],
            "sports": ["#sports", "#fitness", "#health", "#workout", "#athlete"],
            "food": ["#food", "#cooking", "#recipe", "#delicious", "#foodie"],
            "travel": ["#travel", "#adventure", "#explore", "#wanderlust", "#vacation"],
            "general": ["#trending", "#viral", "#fyp", "#explore", "#discover"]
        }
    
    def generate_post(
        self,
        topic: str,
        platform: str = "twitter",
        tone: str = "friendly",
        content: Optional[str] = None,
        include_hashtags: bool = True,
        max_length: Optional[int] = None
    ) -> str:
        """
        Generate a social media post
        
        Args:
            topic: Main topic of the post
            platform: Target social media platform
            tone: Tone of the post (friendly, professional, casual, etc.)
            content: Specific content to include (optional)
            include_hashtags: Whether to include hashtags
            max_length: Maximum character length
            
        Returns:
            Generated post text
        """
        # Get template for platform
        platform_templates = self.templates.get(platform, self.templates["twitter"])
        template = random.choice(platform_templates)
        
        # Generate content if not provided
        if not content:
            content = self._generate_content(topic, tone)
        
        # Format post
        post = template.format(topic=topic, content=content)
        
        # Add hashtags if requested
        if include_hashtags:
            hashtags = self._get_hashtags(topic, platform)
            post = f"{post}\n\n{' '.join(hashtags)}"
        
        # Trim if needed
        if max_length and len(post) > max_length:
            post = post[:max_length-3] + "..."
        
        return post
    
    def _generate_content(self, topic: str, tone: str) -> str:
        """Generate content based on topic and tone"""
        content_templates = {
            "friendly": [
                f"I'm really excited about {topic} lately! It's amazing how it's evolving.",
                f"Just wanted to share my love for {topic} with you all!",
                f"Can we talk about how awesome {topic} is? So many great things happening!"
            ],
            "professional": [
                f"The latest developments in {topic} present significant opportunities for growth.",
                f"Industry analysis shows promising trends in {topic} sector.",
                f"Strategic insights into {topic} reveal key market dynamics."
            ],
            "casual": [
                f"So {topic} is pretty cool, ngl 😎",
                f"Been thinking about {topic} a lot lately...",
                f"Random thought: {topic} hits different"
            ],
            "enthusiastic": [
                f"OMG {topic} is absolutely incredible! 🎉",
                f"I can't get enough of {topic} right now! So amazing!",
                f"{topic} is literally the best thing ever! You have to check it out!"
            ]
        }
        
        templates = content_templates.get(tone, content_templates["friendly"])
        return random.choice(templates)
    
    def _get_hashtags(self, topic: str, platform: str) -> List[str]:
        """Get relevant hashtags for topic and platform"""
        # Find matching hashtag category
        topic_lower = topic.lower()
        selected_hashtags = []
        
        for category, hashtags in self.hashtag_sets.items():
            if category in topic_lower:
                selected_hashtags = hashtags
                break
        
        if not selected_hashtags:
            selected_hashtags = self.hashtag_sets["general"]
        
        # Platform-specific adjustments
        if platform == "twitter":
            selected_hashtags = selected_hashtags[:3]  # Twitter works better with fewer hashtags
        elif platform == "instagram":
            selected_hashtags = selected_hashtags + self.hashtag_sets["general"][:5]
        elif platform == "linkedin":
            selected_hashtags = selected_hashtags[:2]  # LinkedIn prefers minimal hashtags
        
        return selected_hashtags
    
    def generate_batch_posts(
        self,
        topics: List[str],
        platforms: List[str],
        count: int = 1,
        **kwargs
    ) -> Dict[str, List[str]]:
        """
        Generate multiple posts for different topics and platforms
        
        Args:
            topics: List of topics
            platforms: List of platforms
            count: Number of posts per topic/platform combination
            **kwargs: Additional arguments for generate_post
            
        Returns:
            Dictionary mapping platform to list of posts
        """
        results = {}
        
        for platform in platforms:
            results[platform] = []
            for topic in topics:
                for _ in range(count):
                    post = self.generate_post(topic=topic, platform=platform, **kwargs)
                    results[platform].append(post)
        
        return results
    
    def generate_post_with_image_caption(
        self,
        topic: str,
        image_description: str,
        platform: str = "instagram",
        **kwargs
    ) -> str:
        """Generate a post specifically for an image"""
        base_post = self.generate_post(topic=topic, platform=platform, **kwargs)
        
        image_captions = [
            f"📷 {image_description}",
            f"Captured: {image_description}",
            f"Visual story: {image_description}"
        ]
        
        caption = random.choice(image_captions)
        return f"{caption}\n\n{base_post}"
    
    def generate_thread(
        self,
        topic: str,
        platform: str = "twitter",
        num_tweets: int = 5
    ) -> List[str]:
        """Generate a thread of connected posts"""
        thread = []
        
        for i in range(num_tweets):
            if i == 0:
                intro = f"Let's dive into {topic} 🧵 1/{num_tweets}"
                content = self._generate_content(topic, "friendly")
                thread.append(f"{intro}\n\n{content}")
            elif i == num_tweets - 1:
                conclusion = f"And that's a wrap on {topic}! What are your thoughts? {num_tweets}/{num_tweets}"
                thread.append(conclusion)
            else:
                content = self._generate_content(topic, "friendly")
                thread.append(f"{content} ({i+1}/{num_tweets})")
        
        return thread
    
    def schedule_post_content(
        self,
        topic: str,
        platform: str,
        scheduled_time: datetime,
        **kwargs
    ) -> Dict[str, Any]:
        """Prepare post content for scheduling"""
        post = self.generate_post(topic=topic, platform=platform, **kwargs)
        
        return {
            "content": post,
            "platform": platform,
            "scheduled_time": scheduled_time.isoformat(),
            "created_at": datetime.now().isoformat(),
            "status": "scheduled"
        }
