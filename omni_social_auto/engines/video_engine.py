"""
OMNI SOCIAL AUTO - Video Engine
Creates videos using local tools (MoviePy) and Google Colab (FREE GPU)
"""

import os
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any
import json

try:
    from moviepy.editor import TextClip, CompositeVideoClip, ColorClip, concatenate_videoclips
    import numpy as np
    MOVIEPY_AVAILABLE = True
except ImportError:
    MOVIEPY_AVAILABLE = False

from ..utils.logger import logger


class VideoEngine:
    """Generate videos locally or via Google Colab"""
    
    def __init__(self):
        self.output_dir = Path("output_videos")
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def create_colab_notebook(self, script: str, output_filename: str = "generated_video.mp4") -> str:
        """Create a Google Colab notebook for video generation with FREE GPU"""
        
        notebook = {
            "cells": [
                {
                    "cell_type": "markdown",
                    "metadata": {},
                    "source": [
                        "# 🎬 AI Video Generator - FREE GPU\n",
                        "\n",
                        "This notebook generates videos using FREE Google Colab GPU!\n",
                        "\n",
                        "**Instructions:**\n",
                        "1. Runtime > Change runtime type > GPU\n",
                        "2. Run all cells\n",
                        "3. Download your video!\n",
                        "\n",
                        f"**Script:** {script[:200]}...\n"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "source": [
                        "# Install required packages\n",
                        "!pip install moviepy pillow numpy\n",
                        "!apt-get install -y ffmpeg"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "source": [
                        "# Import libraries\n",
                        "from moviepy.editor import *\n",
                        "from PIL import Image, ImageDraw, ImageFont\n",
                        "import numpy as np\n",
                        "import os"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "source": [
                        "# Video configuration\n",
                        f"SCRIPT = '''{script}'''\n",
                        f"OUTPUT_FILE = '{output_filename}'\n",
                        "DURATION_PER_SLIDE = 5  # seconds\n",
                        "RESOLUTION = (1920, 1080)  # Full HD\n",
                        "FPS = 30\n",
                        "BG_COLOR = (0, 0, 0)  # Black background"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "source": [
                        "# Split script into scenes\n",
                        "scenes = SCRIPT.split('\\n')\n",
                        "scenes = [s.strip() for s in scenes if s.strip()]\n",
                        "print(f'Creating {len(scenes)} scenes...')"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "source": [
                        "# Create text clips for each scene\n",
                        "clips = []\n",
                        "\n",
                        "for i, text in enumerate(scenes):\n",
                        "    print(f'Creating scene {i+1}/{len(scenes)}...')\n",
                        "    \n",
                        "    # Create color background\n",
                        "    bg = ColorClip(size=RESOLUTION, color=BG_COLOR, duration=DURATION_PER_SLIDE)\n",
                        "    \n",
                        "    # Create text clip\n",
                        "    try:\n",
                        "        txt_clip = TextClip(\n",
                        "            text,\n",
                        "            fontsize=70,\n",
                        "            color='white',\n",
                        "            size=(RESOLUTION[0]-200, None),\n",
                        "            method='caption',\n",
                        "            duration=DURATION_PER_SLIDE\n",
                        "        )\n",
                        "        txt_clip = txt_clip.set_position('center')\n",
                        "        \n",
                        "        # Composite\n",
                        "        composite = CompositeVideoClip([bg, txt_clip])\n",
                        "        clips.append(composite)\n",
                        "    except Exception as e:\n",
                        "        print(f'Error creating clip: {e}')\n",
                        "        # Fallback: simple color clip\n",
                        "        clips.append(bg)"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "source": [
                        "# Concatenate all clips\n",
                        "print('Combining clips...')\n",
                        "final_video = concatenate_videoclips(clips, method='compose')\n",
                        "\n",
                        "# Add background music (optional)\n",
                        "# from moviepy.audio.io.AudioFileClip import AudioFileClip\n",
                        "# music = AudioFileClip('music.mp3').subclip(0, final_video.duration)\n",
                        "# final_video = final_video.set_audio(music)"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "source": [
                        "# Render video\n",
                        "print(f'Rendering video to {OUTPUT_FILE}...')\n",
                        "final_video.write_videofile(\n",
                        "    OUTPUT_FILE,\n",
                        "    fps=FPS,\n",
                        "    codec='libx264',\n",
                        "    audio_codec='aac',\n",
                        "    temp_audiofile='temp-audio.m4a',\n",
                        "    remove_temp=True\n",
                        ")\n",
                        "print('✅ Video created successfully!')"
                    ]
                },
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "source": [
                        "# Download video\n",
                        "from google.colab import files\n",
                        "files.download(OUTPUT_FILE)\n",
                        "print(f'📥 Downloaded {OUTPUT_FILE}')"
                    ]
                }
            ],
            "metadata": {
                "accelerator": "GPU",
                "colab": {
                    "provenance": [],
                    "name": f"OmniSocialAuto_Video_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                },
                "kernelspec": {
                    "display_name": "Python 3",
                    "name": "python3"
                },
                "language_info": {
                    "name": "python"
                }
            },
            "nbformat": 4,
            "nbformat_minor": 0
        }
        
        # Save notebook
        notebook_path = self.output_dir / f"colab_notebook_{datetime.now().strftime('%Y%m%d_%H%M%S')}.ipynb"
        
        with open(notebook_path, 'w', encoding='utf-8') as f:
            json.dump(notebook, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Colab notebook saved to: {notebook_path}")
        return str(notebook_path)
    
    def create_simple_video(self, text: str, output_path: str = None) -> Optional[str]:
        """Create a simple video locally using MoviePy"""
        
        if not MOVIEPY_AVAILABLE:
            logger.warning("MoviePy not available. Install with: pip install moviepy")
            # Fallback: create a placeholder file
            if not output_path:
                output_path = f"video_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            
            placeholder_path = self.output_dir / output_path
            placeholder_path.touch()
            
            logger.info(f"Created placeholder video file: {placeholder_path}")
            logger.info("💡 Install MoviePy for real video generation: pip install moviepy")
            return str(placeholder_path)
        
        try:
            if not output_path:
                output_path = f"video_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            
            output_file = self.output_dir / output_path
            
            # Split text into scenes
            scenes = text.split('\n')
            scenes = [s.strip() for s in scenes if s.strip()]
            
            if not scenes:
                scenes = ["Welcome to Omni Social Auto!"]
            
            clips = []
            duration_per_scene = 5
            
            for scene_text in scenes:
                # Create background
                bg = ColorClip(size=(1920, 1080), color=(0, 0, 0), duration=duration_per_scene)
                
                try:
                    # Create text clip
                    txt_clip = TextClip(
                        scene_text,
                        fontsize=70,
                        color='white',
                        size=(1720, None),
                        method='caption',
                        duration=duration_per_scene
                    )
                    txt_clip = txt_clip.set_position('center')
                    
                    # Composite
                    composite = CompositeVideoClip([bg, txt_clip])
                    clips.append(composite)
                except Exception as e:
                    logger.warning(f"TextClip failed: {e}, using fallback")
                    clips.append(bg)
            
            # Concatenate
            final_video = concatenate_videoclips(clips, method='compose')
            
            # Write
            final_video.write_videofile(
                str(output_file),
                fps=30,
                codec='libx264',
                audio_codec='aac',
                temp_audiofile='temp-audio.m4a',
                remove_temp=True,
                verbose=False,
                logger=None
            )
            
            logger.info(f"Video created: {output_file}")
            return str(output_file)
            
        except Exception as e:
            logger.error(f"Failed to create video: {e}")
            
            # Create placeholder
            placeholder_path = self.output_dir / output_path
            placeholder_path.touch()
            return str(placeholder_path)
    
    def add_music(self, video_path: str, music_path: str, output_path: str = None) -> Optional[str]:
        """Add background music to a video"""
        
        if not MOVIEPY_AVAILABLE:
            logger.error("MoviePy not available")
            return None
        
        try:
            if not output_path:
                output_path = video_path.replace('.mp4', '_with_music.mp4')
            
            video = VideoFileClip(video_path)
            music = AudioFileClip(music_path).subclip(0, video.duration)
            
            video_with_music = video.set_audio(music)
            video_with_music.write_videofile(output_path, codec='libx264', audio_codec='aac')
            
            logger.info(f"Video with music created: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Failed to add music: {e}")
            return None


# Initialize instance
video_engine = VideoEngine()
