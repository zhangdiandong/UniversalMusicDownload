"""通用音乐下载启动器。

复用 `../src/app.py` 的全部后端能力（musicdl 搜索 / 音频代理 / 下载队列），
只把静态页面目录指向本目录下的 `static/`（新的下载站界面）。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault('RESOURCEPATH', HERE)
os.environ.setdefault('SOUNDTRACK_DOWNLOAD_DIR', os.path.join(HERE, 'downloads'))
os.makedirs(os.environ['SOUNDTRACK_DOWNLOAD_DIR'], exist_ok=True)

SRC = os.path.abspath(os.path.join(HERE, '..', 'src'))
sys.path.insert(0, SRC)

from app import app  # noqa: E402  (src/app.py: Flask app + 全部 API)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f'\n  🎵  通用音乐下载 running at  http://127.0.0.1:{port}\n')
    app.run(host='127.0.0.1', port=port, threaded=True, debug=False)