import os
import sys
from pathlib import Path
import re


def rename_files_with_prefix(folder_path, prefix_number):
    """
    Rename files in a folder by adding a prefix if not already present.
    Files that already start with a pattern of the form ``W<digits>_`` will be left untouched
    even if the supplied prefix number differs.
    
    Args:
        folder_path (str): Path to the folder containing files to rename
        prefix_number (int): The number to use in the prefix format "W<number>_"
    """
    # Validate folder exists
    if not os.path.isdir(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist.")
        return
    
    # Create the prefix
    prefix = f"W{prefix_number}_"
    
    # Get list of files in folder
    files = os.listdir(folder_path)
    renamed_count = 0
    skipped_count = 0
    

    for filename in files:
        file_path = os.path.join(folder_path, filename)
        
        # Skip directories, only process files
        if os.path.isdir(file_path):
            continue
        
        # Skip files that already have any W<digits>_ prefix
        if re.match(r'^W\d+_', filename):
            # If the existing prefix matches the desired one, indicate skipped for having correct prefix;
            # otherwise still skip since we never rename files with any prefix.
            print(f"⊘ Skipped: {filename} (already has W<Number>_ prefix)")
            skipped_count += 1
            continue
        
        # Otherwise file does not have a prefix, add the desired prefix
        new_filename = prefix + filename
        new_file_path = os.path.join(folder_path, new_filename)
        
        # Rename the file
        try:
            os.rename(file_path, new_file_path)
            print(f"✓ Renamed: {filename} → {new_filename}")
            renamed_count += 1
        except Exception as e:
            print(f"✗ Error renaming {filename}: {str(e)}")
    
    # Print summary
    print("\n" + "="*50)
    print(f"Total renamed: {renamed_count}")
    print(f"Total skipped: {skipped_count}")
    print("="*50)


def main():
    """Main function to handle user input and call rename function."""
    print("="*50)
    print("    File Renaming Utility")
    print("="*50)
    
    # Get folder path from user
    folder_path = input("\nEnter the folder path: ").strip()
    
    # Get prefix number from user
    try:
        prefix_number = int(input("Enter the number for prefix (e.g., 1 for 'W1_'): ").strip())
    except ValueError:
        print("Error: Please enter a valid number.")
        return
    
    # Confirm action
    print(f"\nFolder: {folder_path}")
    print(f"Prefix: W{prefix_number}_")
    confirm = input("\nProceed with renaming? (yes/no): ").strip().lower()
    
    if confirm == "yes" or confirm == "y":
        rename_files_with_prefix(folder_path, prefix_number)
    else:
        print("Operation cancelled.")


if __name__ == "__main__":
    main()