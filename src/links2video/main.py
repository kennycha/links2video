import os
import shutil
from datetime import datetime

from .url_downloader import download_audio_from_urls
from .video_generator import create_video_with_playlist
from .url_parser import extract_urls_from_text


def process_single_file(text_name, force=False):
    """Process a single text file containing YouTube URLs"""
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
            
            # 3. Check if output file already exists
            base_name = os.path.splitext(text_name)[0]
            output_file = f"outputs/{base_name}.mp4"
            
            if os.path.exists(output_file) and not force:
                print(f"Output file already exists: {output_file}")
                print("Use --force to overwrite or remove the existing file.")
                return "skip"
            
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

def cli_main(args_list=None):
    """Main CLI handler - processes arguments and handles wildcards"""
    from pathlib import Path
    import argparse
    import glob
    
    parser = argparse.ArgumentParser(prog="l2v")
    parser.add_argument("input_file", help="Filename or wildcard pattern (e.g., 2023.04.txt, *.txt, *)")
    parser.add_argument("--force", action="store_true", help="Overwrite existing output files")
    args = parser.parse_args(args_list)

    # Project root = two levels up from main.py location (src/links2video/main.py -> links2video/)
    project_root = Path(__file__).resolve().parent.parent.parent
    inputs_dir = project_root / "inputs"
    
    # Handle wildcard patterns
    if '*' in args.input_file:
        if args.input_file == '*':
            pattern = str(inputs_dir / "*.txt")
        else:
            pattern = str(inputs_dir / args.input_file)
        
        matching_files = glob.glob(pattern)
        matching_files = [Path(f) for f in matching_files if Path(f).is_file()]
        
        if not matching_files:
            print(f"No files match pattern: {args.input_file}")
            exit(1)
        
        # Sort files by name
        matching_files.sort(key=lambda x: x.name)
        
        print(f"Found files: {len(matching_files)}")
        for i, file_path in enumerate(matching_files, 1):
            print(f"  {i}. {file_path.name}")
        print()
        
        # Process each file sequentially
        success_count = 0
        skip_count = 0
        for i, file_path in enumerate(matching_files, 1):
            print(f"[{i}/{len(matching_files)}] Processing: {file_path.name}")
            try:
                result = process_single_file(file_path.name, force=args.force)
                if result == "skip":
                    skip_count += 1
                    print(f"⏸ {file_path.name} skipped (already exists)\n")
                else:
                    success_count += 1
                    print(f"✓ {file_path.name} completed\n")
            except SystemExit:
                print(f"✗ {file_path.name} failed\n")
                continue
            except Exception as e:
                print(f"✗ {file_path.name} error: {e}\n")
                continue
        
        failed_count = len(matching_files) - success_count - skip_count
        print(f"Processing completed: {success_count} success / {skip_count} skipped / {failed_count} failed")
        
    else:
        # Process single file
        input_path = inputs_dir / args.input_file

        if not input_path.exists():
            print(f"Input file does not exist: {input_path}")
            exit(1)

        print(f"Using input file: {input_path}")
        process_single_file(args.input_file, force=args.force)

def main():
    """Default execution - CLI mode"""
    cli_main()

if __name__ == "__main__":
    main()
