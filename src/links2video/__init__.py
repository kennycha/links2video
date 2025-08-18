"""
Links2Video

Automated tool for merging multiple YouTube links into a single video
"""

__version__ = "1.0.0"
__author__ = "kennycha"

from .url_downloader import download_audio_from_urls
from .video_generator import create_video_with_playlist

__all__ = [
    "download_audio_from_urls",
    "create_video_with_playlist"
]