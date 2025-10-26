import yt_dlp
import os
from pathlib import Path


def download_youtube_video(url: str, output_path: str = "data/video.mp4") -> str:
    """
    Download a YouTube video using yt-dlp.
    
    Args:
        url: YouTube video URL
        output_path: Path where the video should be saved (default: "data/video.mp4")
    
    Returns:
        Path to the downloaded video file
    
    Raises:
        Exception: If download fails
    """
    print(f"📥 Downloading video from: {url}")
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # yt-dlp options
    ydl_opts = {
        'format': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
        'outtmpl': output_path,
        'quiet': False,
        'no_warnings': False,
        'extract_flat': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Download the video
            ydl.download([url])
        
        print(f"✅ Video downloaded successfully to: {output_path}")
        return output_path
        
    except yt_dlp.DownloadError as e:
        print(f"❌ Download error: {str(e)}")
        raise Exception(f"Failed to download video: {str(e)}")
    except Exception as e:
        print(f"❌ Unexpected error during download: {str(e)}")
        raise


def is_valid_youtube_url(url: str) -> bool:
    """
    Check if the provided URL is a valid YouTube URL.
    
    Args:
        url: URL string to validate
    
    Returns:
        True if URL is a valid YouTube URL, False otherwise
    """
    youtube_domains = ['youtube.com', 'youtu.be', 'www.youtube.com', 'm.youtube.com']
    url_lower = url.lower().strip()
    
    if not url_lower.startswith(('http://', 'https://')):
        return False
    
    for domain in youtube_domains:
        if domain in url_lower:
            return True
    
    return False

