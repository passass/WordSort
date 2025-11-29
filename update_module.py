import sys
import urllib.request
import shutil
from pathlib import Path

def get_local_version(version_file='version.txt'):
    try:
        with open(version_file, 'r', encoding='utf-8') as f:
            return f.read().strip()
    except FileNotFoundError:
        print("Файл version.txt не найден.")
        return None

def get_remote_version(url):
    try:
        with urllib.request.urlopen(url) as response:
            return response.read().decode('utf-8').strip()
    except Exception as e:
        print(f"Ошибка при получении версии с сервера: {e}")
        return None

def download_update(download_url, target_path):
    try:
        with urllib.request.urlopen(download_url) as response:
            with open(target_path, 'wb') as out_file:
                shutil.copyfileobj(response, out_file)
        return True
    except Exception as e:
        return False

def check_and_update(version_url, download_url, version_file='version.txt'):
    local_ver = get_local_version(version_file)
    remote_ver = get_remote_version(version_url)

    if not local_ver or not remote_ver:
        return

    if local_ver != remote_ver:
        ext = Path(sys.executable).suffix
        new_exe = f"update_{remote_ver}{ext}"
        download_update(download_url, new_exe)
    else:
        print("У вас уже установлена последняя версия.")


if __name__ == "__main__":
    VERSION_URL = "https://example.com/app/version.txt"
    DOWNLOAD_URL = "https://example.com/app/latest.exe"

    check_and_update(VERSION_URL, DOWNLOAD_URL)