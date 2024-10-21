import os
import sys

def add_current_file_directory_to_path(script_path):
    generated_dir = os.path.dirname(os.path.abspath(script_path))
    if generated_dir not in sys.path:
        sys.path.append(generated_dir)