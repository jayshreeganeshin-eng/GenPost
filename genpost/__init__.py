"""
GenPost - Ultimate Free Social Media Automation
"Free to Free, Online to Online, Generate to Post!"
"""

__version__ = "2.0.0"
__author__ = "GenPost Community"
__license__ = "MIT"

from .core.generator import ContentGenerator
from .core.poster import PlatformPoster
from .core.manager import GenPostManager

__all__ = ["ContentGenerator", "PlatformPoster", "GenPostManager"]
