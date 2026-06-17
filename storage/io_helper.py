import os

def safe_create_dir(path):
    if os.path.exists(path):
        os.makedirs(path)

    return True