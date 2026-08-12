# task 3
import os
import shutil

# Define directories (adjust paths as needed for your system)
source_folder = "./downloads"
destination_folder = "./organized_images"

def organize_jpg_files(src, dest):
    # Create the destination folder if it doesn't exist
    if not os.path.exists(dest):
        os.makedirs(dest)
        print(f"Created destination directory: {dest}")

    # Check if the source folder exists
    if not os.path.exists(src):
        print(f"Error: Source folder '{src}' does not exist.")
        return

    moved_count = 0
    # Iterate through all items in the source folder
    for filename in os.listdir(src):
        # Target only files ending with .jpg or .jpeg
        if filename.lower().endswith(('.jpg', '.jpeg')):
            source_path = os.path.join(src, filename)
            destination_path = os.path.join(dest, filename)

            # Move the file
            shutil.move(source_path, destination_path)
            print(f"Moved: {filename} -> {dest}")
            moved_count += 1

    print(f"\nAutomation complete! Total .jpg files moved: {moved_count}")
    # Execute the function
organize_jpg_files(source_folder, destination_folder)