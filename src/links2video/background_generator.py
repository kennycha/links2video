"""
Background image generator for video creation
Generates random colored backgrounds with character overlay
"""
import random
import os
from pathlib import Path
from PIL import Image, ImageDraw


def load_colors(colors_file="assets/colors.txt"):
    """Load color codes from colors.txt file"""
    try:
        colors_path = Path(colors_file)
        if not colors_path.exists():
            # Try relative to project root
            project_root = Path(__file__).resolve().parent.parent.parent
            colors_path = project_root / colors_file
        
        with open(colors_path, 'r') as f:
            colors = [line.strip() for line in f if line.strip() and line.startswith('#')]
        
        if not colors:
            # Fallback colors if file is empty or invalid
            colors = ['#FFDE00', '#FF6C2B', '#FF5157', '#C355B4', '#6E5BB1']
        
        return colors
    except Exception as e:
        print(f"Error loading colors: {e}")
        # Return default colors
        return ['#FFDE00', '#FF6C2B', '#FF5157', '#C355B4', '#6E5BB1']


def create_background_image(output_path="background.jpg", width=1920, height=1080):
    """
    Create a background image with random color and character overlay
    
    Args:
        output_path: Path to save the background image
        width: Image width in pixels
        height: Image height in pixels
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Load available colors
        colors = load_colors()
        
        # Select random color
        selected_color = random.choice(colors)
        print(f"Selected background color: {selected_color}")
        
        # Create solid color background
        background = Image.new('RGB', (width, height), selected_color)
        
        # Try to load and overlay character image
        try:
            # Find character.png
            character_path = Path("assets/character.png")
            if not character_path.exists():
                # Try relative to project root
                project_root = Path(__file__).resolve().parent.parent.parent
                character_path = project_root / "assets" / "character.png"
            
            if character_path.exists():
                # Load character image
                character = Image.open(character_path)
                
                # Convert to RGBA if not already
                if character.mode != 'RGBA':
                    character = character.convert('RGBA')
                
                # Resize character to be larger and centered (about 25% of image height)
                char_height = int(height * 0.25)
                char_width = int(character.width * (char_height / character.height))
                character_resized = character.resize((char_width, char_height), Image.Resampling.LANCZOS)
                
                # Position at center of screen
                x_pos = (width - char_width) // 2
                y_pos = (height - char_height) // 2
                
                # Paste character onto background (with alpha channel for transparency)
                background.paste(character_resized, (x_pos, y_pos), character_resized)
                print(f"Character overlay added at position ({x_pos}, {y_pos})")
            else:
                print("Character image not found, creating background without overlay")
        
        except Exception as e:
            print(f"Error adding character overlay: {e}")
            print("Continuing with solid background only")
        
        # Save the final image
        background.save(output_path, 'JPEG', quality=95)
        print(f"Background image saved: {output_path}")
        
        return True
        
    except Exception as e:
        print(f"Error creating background image: {e}")
        return False


def main():
    """Test function to generate a sample background"""
    print("Generating sample background image...")
    success = create_background_image("sample_background.jpg")
    if success:
        print("Sample background generated successfully!")
    else:
        print("Failed to generate sample background.")


if __name__ == "__main__":
    main()