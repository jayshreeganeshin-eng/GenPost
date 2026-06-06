"""
OMNI SOCIAL AUTO - Image Engine
Generates images using free AI (HuggingFace) and PIL
"""

import os
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any
import json

try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    from huggingface_hub import InferenceClient
    HF_AVAILABLE = True
except ImportError:
    HF_AVAILABLE = False

from ..utils.logger import logger


class ImageEngine:
    """Generate images using free AI tools"""
    
    def __init__(self):
        self.output_dir = Path("output_images")
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Free HuggingFace token (optional, works without for basic features)
        self.hf_token = os.getenv('HF_TOKEN', None)
        if HF_AVAILABLE and self.hf_token:
            self.client = InferenceClient(token=self.hf_token)
        else:
            self.client = None
    
    def generate_prompt(self, topic: str, style: str = "realistic") -> str:
        """Generate an image prompt based on topic and style"""
        
        style_descriptions = {
            'realistic': 'photorealistic, highly detailed, 8k resolution, professional photography',
            'artistic': 'digital art, creative, vibrant colors, artistic composition',
            'anime': 'anime style, manga inspired, colorful, detailed illustration',
            'minimalist': 'minimalist design, clean lines, simple composition, modern',
            'vintage': 'vintage style, retro aesthetic, film grain, nostalgic',
            'cyberpunk': 'cyberpunk aesthetic, neon lights, futuristic, sci-fi',
            'watercolor': 'watercolor painting, soft edges, artistic, hand-painted look'
        }
        
        topic_prompts = {
            'technology': 'advanced technology, AI robotics, futuristic computers, innovation',
            'motivation': 'inspirational scene, mountain peak sunrise, achievement, success',
            'nature': 'beautiful landscape, natural scenery, peaceful environment',
            'business': 'professional business setting, office, teamwork, corporate',
            'lifestyle': 'modern lifestyle, healthy living, wellness, balance',
            'education': 'learning environment, books, knowledge, study space',
            'entertainment': 'fun and entertainment, music, movies, joy'
        }
        
        style_desc = style_descriptions.get(style, style_descriptions['realistic'])
        topic_desc = topic_prompts.get(topic, topic_prompts['technology'])
        
        prompt = f"{topic_desc}, {style_desc}, high quality, professional"
        
        return prompt
    
    def generate_with_huggingface(self, prompt: str, output_name: str = None) -> Optional[str]:
        """Generate image using HuggingFace free inference API"""
        
        if not HF_AVAILABLE:
            logger.warning("HuggingFace hub not installed")
            return None
        
        if not self.client:
            logger.warning("No HuggingFace token provided. Set HF_TOKEN environment variable.")
            return None
        
        try:
            if not output_name:
                output_name = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            
            output_path = self.output_dir / output_name
            
            # Generate image using Stable Diffusion
            image = self.client.text_to_image(
                prompt,
                model="stabilityai/stable-diffusion-xl-base-1.0"
            )
            
            # Save
            image.save(str(output_path))
            
            logger.info(f"Image generated: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Failed to generate image with HuggingFace: {e}")
            return None
    
    def create_text_image(self, text: str, output_name: str = None, 
                         bg_color: tuple = (0, 0, 0), 
                         text_color: tuple = (255, 255, 255),
                         size: tuple = (1920, 1080)) -> Optional[str]:
        """Create a simple image with text using PIL"""
        
        if not PIL_AVAILABLE:
            logger.warning("PIL not available. Install with: pip install pillow")
            return None
        
        try:
            if not output_name:
                output_name = f"text_image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            
            output_path = self.output_dir / output_name
            
            # Create image
            img = Image.new('RGB', size, color=bg_color)
            draw = ImageDraw.Draw(img)
            
            # Try to use default font, fallback to bitmap font
            try:
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 60)
            except:
                try:
                    font = ImageFont.truetype("arial.ttf", 60)
                except:
                    font = ImageFont.load_default()
            
            # Calculate text position (center)
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            x = (size[0] - text_width) // 2
            y = (size[1] - text_height) // 2
            
            # Draw text
            draw.text((x, y), text, fill=text_color, font=font)
            
            # Save
            img.save(str(output_path))
            
            logger.info(f"Text image created: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Failed to create text image: {e}")
            return None
    
    def create_thumbnail(self, title: str, subtitle: str = "", output_name: str = None) -> Optional[str]:
        """Create a YouTube-style thumbnail"""
        
        if not PIL_AVAILABLE:
            return self.create_text_image(f"{title}\n{subtitle}", output_name)
        
        try:
            if not output_name:
                output_name = f"thumbnail_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            
            output_path = self.output_dir / output_name
            
            # Create image with gradient background
            img = Image.new('RGB', (1280, 720), color=(0, 0, 0))
            draw = ImageDraw.Draw(img)
            
            # Draw gradient-like effect
            for y in range(720):
                r = int(50 + (y / 720) * 100)
                g = int(50 + (y / 720) * 50)
                b = int(100 + (y / 720) * 100)
                draw.line([(0, y), (1280, y)], fill=(r, g, b))
            
            # Load fonts
            try:
                title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 80)
                subtitle_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
            except:
                title_font = ImageFont.load_default()
                subtitle_font = ImageFont.load_default()
            
            # Draw title
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (1280 - title_width) // 2
            title_y = 250
            
            # Add shadow
            draw.text((title_x+3, title_y+3), title, fill=(0, 0, 0), font=title_font)
            draw.text((title_x, title_y), title, fill=(255, 255, 255), font=title_font)
            
            # Draw subtitle
            if subtitle:
                sub_bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
                sub_width = sub_bbox[2] - sub_bbox[0]
                sub_x = (1280 - sub_width) // 2
                sub_y = 400
                
                draw.text((sub_x+2, sub_y+2), subtitle, fill=(0, 0, 0), font=subtitle_font)
                draw.text((sub_x, sub_y), subtitle, fill=(255, 255, 200), font=subtitle_font)
            
            # Save
            img.save(str(output_path))
            
            logger.info(f"Thumbnail created: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Failed to create thumbnail: {e}")
            return None
    
    def resize_for_platform(self, image_path: str, platform: str, output_name: str = None) -> Optional[str]:
        """Resize image for specific platform requirements"""
        
        if not PIL_AVAILABLE:
            logger.error("PIL not available")
            return None
        
        # Platform dimensions
        dimensions = {
            'instagram_post': (1080, 1080),
            'instagram_story': (1080, 1920),
            'youtube_thumbnail': (1280, 720),
            'twitter_post': (1200, 675),
            'facebook_post': (1200, 630),
            'linkedin_post': (1200, 627),
            'tiktok': (1080, 1920),
            'youtube_short': (1080, 1920)
        }
        
        if platform not in dimensions:
            logger.error(f"Unknown platform: {platform}")
            return None
        
        try:
            img = Image.open(image_path)
            
            target_size = dimensions[platform]
            
            # Resize with crop to fit
            img_resized = img.resize(target_size, Image.Resampling.LANCZOS)
            
            if not output_name:
                base_name = Path(image_path).stem
                output_name = f"{base_name}_{platform}{Path(image_path).suffix}"
            
            output_path = self.output_dir / output_name
            img_resized.save(str(output_path))
            
            logger.info(f"Resized for {platform}: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Failed to resize image: {e}")
            return None


# Initialize instance
image_engine = ImageEngine()
