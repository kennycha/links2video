from typing import List
import os

def extract_urls_from_text(text_path: str) -> List[str]:
    """
    Extract YouTube URLs from text file.
    
    File format:
    https://www.youtube.com/watch?v=dQw4w9WgXcQ
    https://www.youtube.com/watch?v=abc123def
    https://www.youtube.com/watch?v=xyz789
    ...
    
    Args:
        text_path: YouTube URL list text file path
        
    Returns:
        YouTube URL list
    """
    try:
        print(f"Reading text file: {text_path}")
        
        with open(text_path, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f.readlines()]
        
        # Remove empty lines and filter YouTube URLs
        urls = []
        for line in lines:
            line = line.strip()
            if line and ('youtube.com/watch' in line or 'youtu.be/' in line):
                urls.append(line)
                print(f"  - {line}")
        
        print(f"Parsed URLs: {len(urls)} URLs")
        return urls
        
    except Exception as e:
        print(f"Error occurred while processing text file: {str(e)}")
        return []