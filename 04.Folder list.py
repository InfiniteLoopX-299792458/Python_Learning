import os

# Specify the directory path (use '.' for current directory)
directory_path = '/'

try:
    contents = os.listdir(directory_path)
    print(f"Contents of '{directory_path}':")
    for item in contents:
        print(item)
except FileNotFoundError:
    print("The specified directory does not exist.")
except PermissionError:
    print("Permission denied.")

# This is generated my ChatGPT