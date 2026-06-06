"""
Video Generator Module
Handles video generation using various free methods including Google Colab, Telegram, and local processing
"""

import os
import time
from typing import Optional, Dict, Any, List
from pathlib import Path


class VideoGenerator:
    """Base class for video generation"""
    
    def __init__(self):
        self.output_dir = Path("generated_videos")
        self.output_dir.mkdir(exist_ok=True)
    
    def generate(self, **kwargs) -> Dict[str, Any]:
        """Generate video - to be implemented by subclasses"""
        raise NotImplementedError


class GoogleColabVideoGen(VideoGenerator):
    """Generate videos using Google Colab's free GPU"""
    
    def __init__(self):
        super().__init__()
        self.colab_notebook_url = None
    
    def create_notebook(
        self,
        script: str,
        images: List[str],
        music_type: str = "upbeat",
        duration: int = 30,
        resolution: str = "1080p"
    ) -> str:
        """
        Create a Google Colab notebook for video generation
        
        Args:
            script: Video script/narration text
            images: List of image paths/URLs
            music_type: Type of background music
            duration: Video duration in seconds
            resolution: Video resolution
            
        Returns:
            Colab notebook URL
        """
        # Create notebook content
        notebook_content = {
            "cells": [
                {
                    "cell_type": "markdown",
                    "metadata": {},
                    "source": ["# Free Video Generator with GenPost\n"]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": [
                        "# Install required packages\n",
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
                        "from PIL import Image, ImageDraw, ImageFont\n",
                        "import numpy as np\n",
                        "\n",
                        f"# Configuration\n",
                        f"SCRIPT = '''{script}'''\n",
                        f"IMAGES = {images}\n",
                        f"DURATION = {duration}\n",
                        f"RESOLUTION = '{resolution}'\n"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": [
                        "# Create video from images\n",
                        "clips = []\n",
                        "for img_path in IMAGES:\n",
                        "    clip = ImageClip(img_path).set_duration(DURATION / len(IMAGES))\n",
                        "    clips.append(clip)\n",
                        "\n",
                        "video = concatenate_videoclips(clips)\n",
                        "video.write_videofile('output.mp4', fps=24)\n",
                        "print('Video generated successfully!')\n"
                    ]
                }
            ],
            "metadata": {
                "kernelspec": {
                    "display_name": "Python 3",
                    "language": "python",
                    "name": "python3"
                }
            },
            "nbformat": 4,
            "nbformat_minor": 4
        }
        
        # Save notebook
        notebook_path = self.output_dir / "colab_video_gen.ipynb"
        import json
        with open(notebook_path, 'w') as f:
            json.dump(notebook_content, f, indent=2)
        
        print(f"Notebook created: {notebook_path}")
        print("Upload this notebook to Google Colab: https://colab.research.google.com/")
        
        return str(notebook_path)
    
    def generate_from_colab(self, notebook_path: str) -> Dict[str, Any]:
        """
        Execute Colab notebook and download video
        
        Args:
            notebook_path: Path to the Colab notebook
            
        Returns:
            Result with video path
        """
        print(f"Please upload {notebook_path} to Google Colab and run all cells")
        print("Then download the generated video")
        
        return {
            "success": True,
            "message": "Notebook ready for Colab execution",
            "notebook_path": notebook_path,
            "colab_url": "https://colab.research.google.com/"
        }


class LocalVideoGenerator(VideoGenerator):
    """Generate videos locally using MoviePy"""
    
    def __init__(self):
        super().__init__()
    
    def create_video(
        self,
        images: List[str],
        audio: Optional[str] = None,
        duration_per_slide: int = 5,
        output: str = "output.mp4",
        fps: int = 24
    ) -> Dict[str, Any]:
        """
        Create video from images locally
        
        Args:
            images: List of image paths
            audio: Optional audio file path
            duration_per_slide: Duration per image in seconds
            output: Output video filename
            fps: Frames per second
            
        Returns:
            Result with video path
        """
        try:
            from moviepy.editor import ImageClip, concatenate_videoclips, AudioFileClip
            
            # Create clips from images
            clips = []
            for img_path in images:
                if os.path.exists(img_path):
                    clip = ImageClip(img_path).set_duration(duration_per_slide)
                    clips.append(clip)
                else:
                    print(f"Warning: Image not found: {img_path}")
            
            if not clips:
                return {
                    "success": False,
                    "error": "No valid images provided"
                }
            
            # Concatenate clips
            video = concatenate_videoclips(clips)
            
            # Add audio if provided
            if audio and os.path.exists(audio):
                audio_clip = AudioFileClip(audio)
                video = video.set_audio(audio_clip)
            
            # Write video
            output_path = self.output_dir / output
            video.write_videofile(str(output_path), fps=fps)
            
            return {
                "success": True,
                "video_path": str(output_path),
                "message": "Video generated successfully!"
            }
            
        except ImportError:
            return {
                "success": False,
                "error": "MoviePy not installed. Run: pip install moviepy"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def create_slideshow_with_text(
        self,
        slides: List[Dict[str, str]],
        output: str = "slideshow.mp4"
    ) -> Dict[str, Any]:
        """
        Create slideshow with text overlays
        
        Args:
            slides: List of dicts with 'image' and 'text' keys
            output: Output filename
            
        Returns:
            Result with video path
        """
        try:
            from moviepy.editor import ImageClip, TextClip, CompositeVideoClip, concatenate_videoclips
            
            clips = []
            for slide in slides:
                img_clip = ImageClip(slide['image']).set_duration(5)
                
                if 'text' in slide:
                    txt_clip = TextClip(
                        slide['text'],
                        fontsize=70,
                        color='white',
                        bg_color='black'
                    ).set_duration(5)
                    
                    txt_clip = txt_clip.set_pos('center')
                    composite = CompositeVideoClip([img_clip, txt_clip])
                    clips.append(composite)
                else:
                    clips.append(img_clip)
            
            video = concatenate_videoclips(clips)
            output_path = self.output_dir / output
            video.write_videofile(str(output_path), fps=24)
            
            return {
                "success": True,
                "video_path": str(output_path)
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }


class TelegramVideoBot:
    """Telegram bot for video generation and sharing"""
    
    def __init__(self, bot_token: str):
        """
        Initialize Telegram Video Bot
        
        Args:
            bot_token: Telegram Bot Token
        """
        self.bot_token = bot_token
        self.base_url = f"https://api.telegram.org/bot{bot_token}"
    
    def send_video(self, chat_id: str, video_path: str, caption: str = "") -> Dict[str, Any]:
        """
        Send video via Telegram
        
        Args:
            chat_id: Chat ID
            video_path: Path to video file
            caption: Video caption
            
        Returns:
            Response from Telegram API
        """
        import requests
        
        url = f"{self.base_url}/sendVideo"
        
        try:
            with open(video_path, 'rb') as video_file:
                files = {'video': video_file}
                data = {
                    'chat_id': chat_id,
                    'caption': caption
                }
                
                response = requests.post(url, files=files, data=data)
                
                return {
                    "success": response.status_code == 200,
                    "response": response.json(),
                    "status_code": response.status_code
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "status_code": 500
            }
    
    def start_video_generation(
        self,
        user_id: str,
        template: str,
        images: List[str],
        caption: str = ""
    ) -> Dict[str, Any]:
        """
        Start video generation process via Telegram
        
        Args:
            user_id: User's Telegram ID
            template: Video template type
            images: Images to include
            caption: Caption for the video
            
        Returns:
            Status of generation request
        """
        # Send confirmation message
        tg_bot = TelegramBot(self.bot_token)
        message = f"🎬 Starting video generation!\n\nTemplate: {template}\nImages: {len(images)}\n\nThis may take a few minutes..."
        
        result = tg_bot.send_message(user_id, message)
        
        return {
            "success": result["success"],
            "message": "Video generation started",
            "user_id": user_id
        }


class FFmpegOnlineGenerator(VideoGenerator):
    """Generate videos using FFmpeg commands"""
    
    def __init__(self):
        super().__init__()
    
    def create_video_from_images(
        self,
        images: List[str],
        output: str = "ffmpeg_output.mp4",
        framerate: int = 1
    ) -> Dict[str, Any]:
        """
        Create video from images using FFmpeg
        
        Args:
            images: List of image paths
            output: Output filename
            framerate: Framerate for the video
            
        Returns:
            Result with command to run
        """
        # Generate FFmpeg command
        image_pattern = "%d.jpg"
        if len(images) > 0:
            # Rename images to sequential numbers
            for i, img in enumerate(images):
                new_name = f"image_{i:03d}.jpg"
                if os.path.exists(img):
                    os.rename(img, new_name)
            
            image_pattern = "image_%03d.jpg"
        
        ffmpeg_cmd = f"ffmpeg -framerate {framerate} -pattern_type glob -i '{image_pattern}' -c:v libx264 -pix_fmt yuv420p {output}"
        
        return {
            "success": True,
            "ffmpeg_command": ffmpeg_cmd,
            "message": "Run this FFmpeg command to generate video",
            "output_file": output
        }
    
    def add_audio_to_video(
        self,
        video_path: str,
        audio_path: str,
        output: str = "video_with_audio.mp4"
    ) -> Dict[str, Any]:
        """Add audio to existing video"""
        ffmpeg_cmd = f"ffmpeg -i {video_path} -i {audio_path} -c:v copy -c:a aac -shortest {output}"
        
        return {
            "success": True,
            "ffmpeg_command": ffmpeg_cmd,
            "output_file": output
        }
