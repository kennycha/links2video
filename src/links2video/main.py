from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import shutil
from typing import List, Dict
import uvicorn
from datetime import datetime

from .url_downloader import download_audio_from_urls
from .video_generator import create_video_with_playlist
from .url_parser import extract_urls_from_text

app = FastAPI(
    title="Links to Video",
    description="API for converting YouTube URL links into a single video",
    version="1.0.0"
)

class URLsRequest(BaseModel):
    urls: List[str]
    prefer_official: bool = True

class ProcessResponse(BaseModel):
    status: str
    output_video: str
    tracks: List[str]
    message: str = ""

@app.get("/")
async def root():
    """Check API status"""
    return {"message": "Links2Video API", "status": "running"}

@app.post("/process", response_model=ProcessResponse)
async def process_urls(request: URLsRequest):
    """
    Process YouTube URLs to generate a single video.
    """
    try:
        # 1. URL validation
        if not request.urls:
            raise HTTPException(
                status_code=400, 
                detail="No URLs provided."
            )
        
        # Basic YouTube URL validation
        valid_urls = [url for url in request.urls if 'youtube.com/watch' in url or 'youtu.be/' in url]
        if not valid_urls:
            raise HTTPException(
                status_code=400,
                detail="No valid YouTube URLs found."
            )
        
        print(f"Starting processing: {len(valid_urls)} URLs")
        
        url_titles = [f"URL {i+1}" for i in range(len(valid_urls))]
        print(f"Processing URLs: {len(valid_urls)} URLs")
        
        # 3. Set up working directory
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        work_dir = f"temp_{timestamp}"
        os.makedirs(work_dir, exist_ok=True)
        
        try:
            # 4. Download audio from YouTube URLs
            print(f"Downloading audio from YouTube URLs...")
            audio_files = download_audio_from_urls(valid_urls, work_dir)
            
            if not audio_files:
                raise HTTPException(
                    status_code=500,
                    detail="Audio download failed."
                )
            
            # 5. Generate video
            output_video = f"output_{timestamp}.mp4"
            print("Generating video...")
            
            success = create_video_with_playlist(audio_files, output_video)
            
            if not success or not os.path.exists(output_video):
                raise HTTPException(
                    status_code=500,
                    detail="Video generation failed."
                )
            
            # 6. Success response
            file_size = os.path.getsize(output_video) / (1024 * 1024)  # MB
            message = f"Video generated successfully. File size: {file_size:.1f}MB"
            
            return ProcessResponse(
                status="success",
                output_video=output_video,
                tracks=url_titles,
                message=message
            )
            
        finally:
            # Clean up temporary files
            if os.path.exists(work_dir):
                shutil.rmtree(work_dir)
                print(f"Cleaned up temporary directory: {work_dir}")
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error during processing: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Server error occurred: {str(e)}"
        )

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

def run_server(host="0.0.0.0", port=8000):
    """Run FastAPI server"""
    print("Starting Links to Video API...")
    print(f"API documentation: http://{host}:{port}/docs")
    
    uvicorn.run(app, host=host, port=port, reload=False)

def run_cli(text_name):
    """Process playlist in CLI mode"""
    import asyncio
    
    async def process():
        try:
            # 1. Create directories
            os.makedirs("inputs", exist_ok=True)
            os.makedirs("outputs", exist_ok=True)
            
            # 2. Set text file path
            text_path = f"inputs/{text_name}"
            if not os.path.exists(text_path):
                print(f"Text file not found: {text_path}")
                return False
            
            print(f"Starting processing: {text_path}")
            
            # 3. Extract YouTube URLs from text file
            print("Extracting YouTube URLs from text file...")
            urls = extract_urls_from_text(text_path)
            
            if not urls:
                print("No valid YouTube URLs found.")
                return False
            
            print(f"Extracted URLs: {len(urls)} URLs")
            
            # 3. Set up working directory
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            work_dir = f"temp_{timestamp}"
            os.makedirs(work_dir, exist_ok=True)
            
            try:
                # 4. Download audio directly from YouTube URLs
                audio_files = download_audio_from_urls(urls, work_dir)
                
                if not audio_files:
                    print("Audio download failed.")
                    return False
                
                print(f"Download complete: {len(audio_files)} files")
                
                # 5. Generate video
                # Remove extension from text filename and change to .mp4
                base_name = os.path.splitext(text_name)[0]
                output_file = f"outputs/{base_name}.mp4"
                
                print(f"Generating video... (output: {output_file})")
                
                success = create_video_with_playlist(audio_files, output_file)
                
                if not success or not os.path.exists(output_file):
                    print("Video generation failed.")
                    return False
                
                # 6. Success
                file_size = os.path.getsize(output_file) / (1024 * 1024)  # MB
                print("Video generation complete!")
                print(f"   File: {output_file}")
                print(f"   Size: {file_size:.1f}MB")
                print(f"   URL count: {len(urls)} URLs")
                
                return True
                
            finally:
                # Clean up temporary files
                if os.path.exists(work_dir):
                    shutil.rmtree(work_dir)
                    print(f"Cleaned up temporary directory: {work_dir}")
        
        except Exception as e:
            print(f"Error during processing: {str(e)}")
            return False
    
    # Execute async function
    success = asyncio.run(process())
    if not success:
        exit(1)

def main():
    """Default execution - server mode (backward compatibility)"""
    run_server()

if __name__ == "__main__":
    main()
