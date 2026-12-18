import os
import sys
from pathlib import Path

import webview


HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'src'
RESOURCE_DIR = Path(getattr(sys, '_MEIPASS', HERE))
if getattr(sys, 'frozen', False):
    RESOURCE_DIR /= 'web-portal'
ICON_PATH = RESOURCE_DIR / 'app.ico'

sys.path.insert(0, str(SRC))
os.environ.setdefault('RESOURCEPATH', str(RESOURCE_DIR))

LOCAL_DATA = Path(os.environ.get(
    'LOCALAPPDATA', Path.home() / 'AppData' / 'Local',
)) / 'UniversalMusicDownload'
DOWNLOAD_DIR = Path.home() / 'Downloads' / '通用音乐下载'
os.makedirs(LOCAL_DATA, exist_ok=True)
os.environ.setdefault('SOUNDTRACK_DOWNLOAD_DIR', str(DOWNLOAD_DIR))
os.environ.setdefault('SOUNDTRACK_CACHE_DIR', str(LOCAL_DATA / 'cache'))
os.makedirs(os.environ['SOUNDTRACK_DOWNLOAD_DIR'], exist_ok=True)

from app import app  # noqa: E402


def main():
    webview.create_window(
        '通用音乐下载',
        app,
        width=1280,
        height=800,
    )
    webview.start(
        icon=str(ICON_PATH),
        private_mode=False,
        storage_path=str(LOCAL_DATA / 'webview'),
    )


if __name__ == '__main__':
    main()
