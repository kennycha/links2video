import os
import subprocess
import time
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
                "--user-agent", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
                "--extractor-args", "youtube:player_client=android",  # Use Android client to avoid PO token issues
                "--sleep-interval", "2",  # Add 2 second delay between requests
                "--verbose",  # Add verbose logging for debugging
                url
            ]
            
            # Add timeout to prevent hanging (5 minutes per video)
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                # Find downloaded file
                mp3_files = [f for f in os.listdir(output_dir) if f.endswith('.mp3')]
                if mp3_files:
                    # Select most recently created file
                    latest_file = max([os.path.join(output_dir, f) for f in mp3_files], 
                                    key=os.path.getctime)
                    downloaded_files.append(latest_file)
                    print(f"  Download completed: {os.path.basename(latest_file)}")
                    
                    # Add delay between downloads to avoid rate limiting
                    if i < len(urls) - 1:  # Don't delay after the last download
                        print(f"  Waiting 3 seconds before next download...")
                        time.sleep(3)
                else:
                    print(f"  Audio file not found: {url}")
                    raise Exception(f"Audio file not found after download: {url}")
            else:
                print(f"  Download failed: {url}")
                print(f"  Return code: {result.returncode}")
                print(f"  STDOUT: {result.stdout}")
                print(f"  STDERR: {result.stderr}")
                # Raise exception for download failures too
                raise Exception(f"Download failed for {url}: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            print(f"  Download timeout (5 min exceeded): {url}")
            raise Exception(f"Download timeout for {url}. Aborting process.")
        except Exception as e:
            print(f"  Error occurred during download: {url} - {str(e)}")
            raise
    
    print(f"Download completed: {len(downloaded_files)} files")
    return downloaded_files