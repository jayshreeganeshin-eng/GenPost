"""
InfinityEngine - Central coordinator for GenPost Infinity
The brain that orchestrates everything!
"""

import asyncio
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional
from pathlib import Path
import sys
import os

# Get the directory containing this file
_current_dir = Path(__file__).parent.absolute()
_project_root = _current_dir.parent.absolute()

# Add project root to path if not already there
if str(_project_root) not in sys.path:
    sys.path.insert(0, str(_project_root))

# Now use absolute imports
from core.state_manager import StateManager
from core.event_bus import EventBus, get_event_bus
from utils.config import ConfigManager
from utils.logger import get_logger


class InfinityEngine:
    """
    Main orchestration engine for GenPost Infinity
    
    Coordinates all components:
    - Content generators
    - Platform posters
    - Scheduler
    - State management
    """
    
    def __init__(self, config_path: str = "./configs/config.json"):
        self.config = ConfigManager(config_path)
        self.state = StateManager()
        self.event_bus = get_event_bus()
        self.logger = get_logger("InfinityEngine")
        
        self._generators = {}
        self._posters = {}
        self._scheduler = None
        self._running = False
        
        self.logger.info("🚀 GenPost Infinity Engine initialized!")
    
    def register_generator(self, name: str, generator):
        """Register a content generator"""
        self._generators[name] = generator
        self.logger.debug(f"Registered generator: {name}")
    
    def register_poster(self, platform: str, poster):
        """Register a platform poster"""
        self._posters[platform] = poster
        self.logger.debug(f"Registered poster for: {platform}")
    
    def set_scheduler(self, scheduler):
        """Set the scheduler instance"""
        self._scheduler = scheduler
    
    async def start(self):
        """Start the infinity engine"""
        if self._running:
            self.logger.warning("Engine already running!")
            return
        
        self._running = True
        self.logger.info("✨ Starting GenPost Infinity Engine...")
        
        # Emit start event
        self.event_bus.publish('engine.started', {
            'timestamp': datetime.now().isoformat(),
            'platforms': self.config.get_enabled_platforms()
        })
        
        # Start scheduler if enabled
        if self.config.get('scheduler.enabled', True) and self._scheduler:
            await self._scheduler.start()
        
        self.logger.info("✅ Engine started successfully!")
    
    async def stop(self):
        """Stop the engine"""
        if not self._running:
            return
        
        self._running = False
        self.logger.info("🛑 Stopping GenPost Infinity Engine...")
        
        # Stop scheduler
        if self._scheduler:
            await self._scheduler.stop()
        
        # Emit stop event
        self.event_bus.publish('engine.stopped', {
            'timestamp': datetime.now().isoformat()
        })
        
        self.logger.info("✅ Engine stopped")
    
    async def generate_content(self, content_type: str, **kwargs) -> Any:
        """Generate content using registered generators"""
        if content_type not in self._generators:
            self.logger.error(f"Generator not found: {content_type}")
            return None
        
        generator = self._generators[content_type]
        try:
            result = await generator.generate(**kwargs) if asyncio.iscoroutinefunction(generator.generate) else generator.generate(**kwargs)
            
            self.event_bus.publish('content.generated', {
                'type': content_type,
                'timestamp': datetime.now().isoformat(),
                'success': True
            })
            
            self.logger.info(f"✅ Generated {content_type} content")
            return result
        except Exception as e:
            self.logger.error(f"Failed to generate {content_type}: {e}")
            self.event_bus.publish('content.failed', {
                'type': content_type,
                'error': str(e)
            })
            return None
    
    async def post_content(self, platform: str, content: Dict) -> bool:
        """Post content to a platform"""
        if not self.config.is_platform_enabled(platform):
            self.logger.warning(f"Platform not enabled: {platform}")
            return False
        
        if platform not in self._posters:
            self.logger.error(f"Poster not found for: {platform}")
            return False
        
        # Check rate limits
        if not self.state.check_rate_limit(platform):
            self.logger.warning(f"Rate limit exceeded for {platform}")
            return False
        
        poster = self._posters[platform]
        try:
            success = await poster.post(content) if asyncio.iscoroutinefunction(poster.post) else poster.post(content)
            
            if success:
                self.state.increment_post_count(platform)
                self.state.increment_rate_limit(platform)
                
                self.event_bus.publish('content.posted', {
                    'platform': platform,
                    'timestamp': datetime.now().isoformat(),
                    'success': True
                })
                
                self.logger.info(f"✅ Posted to {platform}")
                return True
            else:
                raise Exception("Poster returned failure")
                
        except Exception as e:
            self.logger.error(f"Failed to post to {platform}: {e}")
            self.state.record_failure(str(e), platform)
            
            self.event_bus.publish('content.post_failed', {
                'platform': platform,
                'error': str(e)
            })
            return False
    
    async def generate_and_post(self, content_type: str, platforms: List[str], **kwargs) -> Dict[str, bool]:
        """Generate content and post to multiple platforms"""
        results = {}
        
        # Generate content
        content = await self.generate_content(content_type, **kwargs)
        if not content:
            for platform in platforms:
                results[platform] = False
            return results
        
        # Post to each platform
        for platform in platforms:
            results[platform] = await self.post_content(platform, content)
        
        return results
    
    async def process_queue(self):
        """Process queued jobs"""
        while True:
            job = self.state.get_next_from_queue()
            if not job:
                break
            
            try:
                await self.generate_and_post(
                    job.get('content_type', 'post'),
                    job.get('platforms', []),
                    **job.get('params', {})
                )
            except Exception as e:
                self.logger.error(f"Queue job failed: {e}")
    
    def get_status(self) -> Dict:
        """Get engine status"""
        return {
            'running': self._running,
            'enabled_platforms': self.config.get_enabled_platforms(),
            'statistics': self.state.get_statistics(),
            'generators': list(self._generators.keys()),
            'posters': list(self._posters.keys()),
            'scheduler_active': self._scheduler is not None and getattr(self._scheduler, '_running', False)
        }
    
    def get_statistics(self) -> Dict:
        """Get detailed statistics"""
        stats = self.state.get_statistics()
        stats['engine_uptime'] = "Running" if self._running else "Stopped"
        return stats
