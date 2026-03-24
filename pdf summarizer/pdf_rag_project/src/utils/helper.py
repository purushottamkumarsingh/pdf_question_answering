import os

def create_directory(path):
    if not os.path.exists(path):
        os.makedirs(path)

def save_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)