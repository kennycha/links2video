import os
import subprocess
from typing import List

def download_audio_from_urls(urls: List[str], output_dir: str) -> List[str]:
    """
    Download audio directly from YouTube URL list.
    
    Args:
        urls: YouTube URL list
        output_dir: Directory to download to
        
    Returns:
        List of downloaded audio file paths
    """
    print(f"Downloading audio from YouTube URLs...")
    
    downloaded_files = []
    
    for i, url in enumerate(urls):
        try:
            print(f"[{i+1}/{len(urls)}] Downloading: {url}")
            
            # Download audio only with yt-dlp
            output_template = f"{output_dir}/%(title)s.%(ext)s"
            cmd = [
                "yt-dlp",
                "--extract-audio",
                "--audio-format", "mp3",
                "--audio-quality", "0",  # Best quality
                "--output", output_template,
                "--no-playlist",  # Ignore playlist
                url
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                # Find downloaded file
                mp3_files = [f for f in os.listdir(output_dir) if f.endswith('.mp3')]
                if mp3_files:
                    # Select most recently created file
                    latest_file = max([os.path.join(output_dir, f) for f in mp3_files], 
                                    key=os.path.getctime)
                    downloaded_files.append(latest_file)
                    print(f"  Download completed: {os.path.basename(latest_file)}")
                else:
                    print(f"  Audio file not found: {url}")
            else:
                print(f"  Download failed: {url}")
                print(f"  Error: {result.stderr}")
                
        except Exception as e:
            print(f"  Error occurred during download: {url} - {str(e)}")
    
    print(f"Download completed: {len(downloaded_files)} files")
    return downloaded_files