import shutil
import os

def make_zip():
    source_dir = "d:\\AiCode\\traegj\\test_yxs"
    output_filename = "d:\\AiCode\\traegj\\test_yxs\\project"
    
    # Create a temporary directory to filter files
    temp_dir = "d:\\AiCode\\traegj\\test_yxs\\temp_deploy"
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    
    # Copy files ignoring .git and target
    shutil.copytree(source_dir, temp_dir, ignore=shutil.ignore_patterns('.git', 'target', '.idea', 'project.zip', '*.log'))
    
    print(f"Zipping {temp_dir} to {output_filename}.zip...")
    shutil.make_archive(output_filename, 'zip', temp_dir)
    
    # Cleanup
    shutil.rmtree(temp_dir)
    print("Zip created.")

if __name__ == "__main__":
    make_zip()
