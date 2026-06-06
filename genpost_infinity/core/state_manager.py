"""
State Manager - Persistent state tracking for automation
"""

import json
from pathlib import Path
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional


class StateManager:
    """Manages persistent state for scheduling and automation"""
    
    def __init__(self, state_path: str = "./configs/state.json"):
        self.state_path = Path(state_path)
        self.state = self._default_state()
        self._load_or_create_state()
    
    def _default_state(self) -> Dict:
        return {
            "last_run": None,
            "next_run": None,
            "total_posts": 0,
            "total_videos": 0,
            "total_images": 0,
            "posts_by_platform": {},
            "last_post_time": {},
            "scheduled_jobs": [],
            "queue": [],
            "failures": [],
            "statistics": {
                "success_count": 0,
                "failure_count": 0,
                "retry_count": 0
            },
            "content_cache": {},
            "rate_limits": {}
        }
    
    def _load_or_create_state(self):
        """Load existing state or create new one"""
        if self.state_path.exists():
            try:
                with open(self.state_path, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    # Merge with defaults
                    self.state = {**self._default_state(), **loaded}
            except Exception:
                self._save_state()
        else:
            self._save_state()
    
    def _save_state(self):
        """Save state to file"""
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.state_path, 'w', encoding='utf-8') as f:
            json.dump(self.state, f, indent=2, ensure_ascii=False)
    
    def update_last_run(self):
        """Update last run timestamp"""
        self.state["last_run"] = datetime.now().isoformat()
        self._save_state()
    
    def update_next_run(self, next_time: datetime):
        """Update next run timestamp"""
        self.state["next_run"] = next_time.isoformat()
        self._save_state()
    
    def increment_post_count(self, platform: str = "unknown"):
        """Increment post counter"""
        self.state["total_posts"] += 1
        if platform not in self.state["posts_by_platform"]:
            self.state["posts_by_platform"][platform] = 0
        self.state["posts_by_platform"][platform] += 1
        self.state["last_post_time"][platform] = datetime.now().isoformat()
        self.state["statistics"]["success_count"] += 1
        self._save_state()
    
    def increment_video_count(self):
        """Increment video counter"""
        self.state["total_videos"] += 1
        self._save_state()
    
    def increment_image_count(self):
        """Increment image counter"""
        self.state["total_images"] += 1
        self._save_state()
    
    def add_to_queue(self, job: Dict):
        """Add job to queue"""
        job["queued_at"] = datetime.now().isoformat()
        self.state["queue"].append(job)
        self._save_state()
    
    def get_next_from_queue(self) -> Optional[Dict]:
        """Get next job from queue"""
        if self.state["queue"]:
            return self.state["queue"].pop(0)
        return None
    
    def record_failure(self, error: str, platform: str, retry: bool = False):
        """Record a failure"""
        failure = {
            "timestamp": datetime.now().isoformat(),
            "error": error,
            "platform": platform,
            "retried": retry
        }
        self.state["failures"].append(failure)
        self.state["statistics"]["failure_count"] += 1
        if retry:
            self.state["statistics"]["retry_count"] += 1
        
        # Keep only last 100 failures
        self.state["failures"] = self.state["failures"][-100:]
        self._save_state()
    
    def add_scheduled_job(self, job: Dict):
        """Add scheduled job"""
        job["created_at"] = datetime.now().isoformat()
        self.state["scheduled_jobs"].append(job)
        self._save_state()
    
    def remove_scheduled_job(self, job_id: str):
        """Remove scheduled job by ID"""
        self.state["scheduled_jobs"] = [
            j for j in self.state["scheduled_jobs"] if j.get("id") != job_id
        ]
        self._save_state()
    
    def get_scheduled_jobs(self) -> List[Dict]:
        """Get all scheduled jobs"""
        return self.state["scheduled_jobs"]
    
    def set_rate_limit(self, platform: str, limit: int, window: int):
        """Set rate limit for platform"""
        self.state["rate_limits"][platform] = {
            "limit": limit,
            "window": window,
            "count": 0,
            "reset_at": (datetime.now() + timedelta(seconds=window)).isoformat()
        }
        self._save_state()
    
    def check_rate_limit(self, platform: str) -> bool:
        """Check if rate limit allows action"""
        if platform not in self.state["rate_limits"]:
            return True
        
        limit_info = self.state["rate_limits"][platform]
        reset_at = datetime.fromisoformat(limit_info["reset_at"])
        
        if datetime.now() >= reset_at:
            # Reset counter
            limit_info["count"] = 0
            limit_info["reset_at"] = (datetime.now() + timedelta(seconds=limit_info["window"])).isoformat()
            self._save_state()
            return True
        
        return limit_info["count"] < limit_info["limit"]
    
    def increment_rate_limit(self, platform: str):
        """Increment rate limit counter"""
        if platform in self.state["rate_limits"]:
            self.state["rate_limits"][platform]["count"] += 1
            self._save_state()
    
    def cache_content(self, key: str, content: Any, ttl_seconds: int = 3600):
        """Cache content with TTL"""
        self.state["content_cache"][key] = {
            "content": content,
            "expires_at": (datetime.now() + timedelta(seconds=ttl_seconds)).isoformat()
        }
        self._save_state()
    
    def get_cached_content(self, key: str) -> Optional[Any]:
        """Get cached content if not expired"""
        if key not in self.state["content_cache"]:
            return None
        
        cache_entry = self.state["content_cache"][key]
        expires_at = datetime.fromisoformat(cache_entry["expires_at"])
        
        if datetime.now() >= expires_at:
            del self.state["content_cache"][key]
            self._save_state()
            return None
        
        return cache_entry["content"]
    
    def clear_expired_cache(self):
        """Clear expired cache entries"""
        now = datetime.now()
        expired_keys = [
            key for key, entry in self.state["content_cache"].items()
            if now >= datetime.fromisoformat(entry["expires_at"])
        ]
        for key in expired_keys:
            del self.state["content_cache"][key]
        if expired_keys:
            self._save_state()
    
    def get_statistics(self) -> Dict:
        """Get usage statistics"""
        return {
            "total_posts": self.state["total_posts"],
            "total_videos": self.state["total_videos"],
            "total_images": self.state["total_images"],
            "posts_by_platform": self.state["posts_by_platform"],
            "success_rate": (
                self.state["statistics"]["success_count"] / 
                max(1, self.state["statistics"]["success_count"] + self.state["statistics"]["failure_count"])
            ) * 100,
            "last_run": self.state["last_run"],
            "next_run": self.state["next_run"]
        }
    
    def reset_statistics(self):
        """Reset all statistics"""
        self.state = self._default_state()
        self._save_state()
    
    def __str__(self):
        return json.dumps(self.state, indent=2)
