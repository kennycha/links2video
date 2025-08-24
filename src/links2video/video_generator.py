import subprocess
import os
from pathlib import Path
from typing import List
import tempfile


def merge_audio_files(audio_files: List[str], output_path: str) -> bool:
    """
    Merge multiple audio files into one.
    
    Args:
        audio_files: List of audio file paths to merge
        output_path: Output file path
        
    Returns:
        Whether merge was successful
    """
    if not audio_files:
        print("No audio files to merge.")
        return False
    
    try:
        # Check if input files exist
        existing_files = [f for f in audio_files if os.path.exists(f)]
        if not existing_files:
            print("No existing audio files.")
            return False
        
        print(f"Merging {len(existing_files)} audio files...")
        
        # Construct FFmpeg command
        if len(existing_files) == 1:
            # If only one file, just copy
            cmd = [
                'ffmpeg', '-y',  # -y: Allow overwrite
                '-i', existing_files[0],
                '-c', 'copy',  # Copy only
                output_path
            ]
        else:
            # Merge multiple files
            # Use concat filter
            inputs = []
            filter_complex = []
            
            for i, file in enumerate(existing_files):
                inputs.extend(['-i', file])
                filter_complex.append(f'[{i}:a]')
            
            filter_str = ''.join(filter_complex) + f'concat=n={len(existing_files)}:v=0:a=1[out]'
            
            cmd = [
                'ffmpeg', '-y',
                *inputs,
                '-filter_complex', filter_str,
                '-map', '[out]',
                '-c:a', 'mp3',
                output_path
            ]
        
        # Execute FFmpeg
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✓ Audio merge completed: {output_path}")
            return True
        else:
            print(f"✗ Audio merge failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"Error occurred during audio merge: {e}")
        return False


def create_background_image(output_path: str, width: int = 1920, height: int = 1080) -> bool:
    """
    Generate background image with random color and character overlay.
    
    Args:
        output_path: Output image path
        width: Image width
        height: Image height
        
    Returns:
        Whether generation was successful
    """
    try:
        # Use the new background generator
        from .background_generator import create_background_image as generate_bg
        return generate_bg(output_path, width, height)
        
    except ImportError:
        print("Background generator not available, using fallback...")
        # Fallback to simple FFmpeg generation
        try:
            cmd = [
                'ffmpeg', '-y',
                '-f', 'lavfi',
                '-i', f'color=c=black:s={width}x{height}:d=1',
                '-frames:v', '1',
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"✓ Fallback background image generated: {output_path}")
                return True
            else:
                print(f"✗ Background image generation failed: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"Error occurred during background image generation: {e}")
            return False


def generate_video_from_audio(audio_path: str, background_image: str, output_video: str) -> bool:
    """
    Generate video from audio file and background image.
    
    Args:
        audio_path: Audio file path
        background_image: Background image path
        output_video: Output video path
        
    Returns:
        Whether generation was successful
    """
    if not os.path.exists(audio_path):
        print(f"Audio file does not exist: {audio_path}")
        return False
    
    if not os.path.exists(background_image):
        print(f"Background image does not exist: {background_image}")
        return False
    
    try:
        print("Generating video...")
        
        # Generate video with FFmpeg command
        cmd = [
            'ffmpeg', '-y',
            '-loop', '1',  # Repeat image
            '-i', background_image,  # Background image
            '-i', audio_path,  # Audio
            '-c:v', 'libx264',  # Video codec
            '-c:a', 'aac',  # Audio codec
            '-b:a', '192k',  # Audio bitrate
            '-pix_fmt', 'yuv420p',  # Pixel format
            '-shortest',  # Fit to shorter stream
            output_video
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✓ Video generation completed: {output_video}")
            return True
        else:
            print(f"✗ Video generation failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"Error occurred during video generation: {e}")
        return False


def create_video_with_playlist(audio_files: List[str], output_video: str = "output.mp4", 
                             background_image: str = None) -> bool:
    """
    Generate complete video from audio files.
    
    Args:
        audio_files: List of audio file paths
        output_video: Output video path
        background_image: Background image path (auto-generated if None)
        
    Returns:
        Whether generation was successful
    """
    try:
        # Set temporary file paths
        merged_audio = "merged_audio.mp3"
        
        # Handle background image
        if background_image is None or not os.path.exists(background_image):
            background_image = "background.jpg"
            if not create_background_image(background_image):
                return False
        
        # Step 1: Merge audio
        if not merge_audio_files(audio_files, merged_audio):
            return False
        
        # Step 2: Generate video
        success = generate_video_from_audio(merged_audio, background_image, output_video)
        
        # Clean up temporary files
        if os.path.exists(merged_audio):
            os.remove(merged_audio)
            
        return success
        
    except Exception as e:
        print(f"Error occurred during video generation process: {e}")
        return False


def get_audio_duration(audio_path: str) -> float:
    """
    Get the duration of an audio file.
    
    Args:
        audio_path: Audio file path
        
    Returns:
        Audio duration (seconds)
    """
    try:
        cmd = [
            'ffprobe', '-v', 'quiet',
            '-show_entries', 'format=duration',
            '-of', 'default=noprint_wrappers=1:nokey=1',
            audio_path
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            return float(result.stdout.strip())
        else:
            return 0.0
            
    except:
        return 0.0