import os

def safe_create_dir(path):
    try:
        os.makedirs(path, exist_ok=True)
    except OSError as e:
        print(f"[ERROR] Không thể tạo thư mục {path}: {e}")