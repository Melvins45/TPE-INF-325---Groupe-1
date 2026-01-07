from PIL import Image
import os
from pathlib import Path

def remove_taskbar_from_images(folder_path, output_subfolder="cleaned"):
    """
    Remove taskbar from the bottom of screenshots.
    The taskbar is typically at the bottom, and is approximately 40-50 pixels tall on Windows.
    This function crops the image by removing the bottom portion.
    """
    
    folder = Path(folder_path)
    
    # Create output folder for cleaned images
    output_folder = folder / output_subfolder
    output_folder.mkdir(exist_ok=True)
    
    # Process each PNG file
    for image_file in folder.glob("*.png"):
        try:
            img = Image.open(image_file)
            width, height = img.size
            
            # Estimate taskbar height (typically 40-50 pixels on Windows 10/11)
            # We'll remove the bottom 50 pixels
            taskbar_height = 50
            
            # Check if image is large enough
            if height > taskbar_height:
                # Crop: left, top, right, bottom
                cropped_img = img.crop((0, 0, width, height - taskbar_height))
                
                # Save to output folder
                output_path = output_folder / image_file.name
                cropped_img.save(output_path)
                print(f"Processed: {image_file.name} -> {output_path}")
            else:
                print(f"Skipped: {image_file.name} (image too small)")
                
        except Exception as e:
            print(f"Error processing {image_file.name}: {e}")

if __name__ == "__main__":
    screenshots_folder = r"g:\3D_Objects\Python_Works\TPE INF 325 - Groupe 1\Captures d'écran"
    remove_taskbar_from_images(screenshots_folder)
    print("\nTraitement termine. Les images nettoyees sont dans le dossier 'cleaned'.")
