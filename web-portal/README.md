# 通用音乐下载 Web 版

基于 `musicdl` 的本机音乐搜索、试听和下载界面。Flask 后端复用 [`../src/app.py`](../src/app.py)，页面由本目录的 `static/` 提供。项目根目录的 [README](../README.md) 说明本 Web 版与原 Soundtrack 版的区别。

## 环境要求

- 推荐 Python 3.12。
- 访问音乐源和 QQ 音乐热歌榜需要网络；实际可用性受上游平台接口影响。
- Windows EXE 由 PyInstaller 构建；运行桌面 EXE 需要 Microsoft Edge WebView2 Runtime。

## 从源码运行

在项目根目录 `music-download` 中执行：

```bat
cd web-portal
python -m pip install -r requirements.txt
python run.py
```

浏览器打开 <http://127.0.0.1:5000>。停止服务按 `Ctrl+C`。服务仅监听 `127.0.0.1`，并拒绝非本机 Host，不要将它当作公网服务部署。

可通过环境变量调整本机运行参数：

```bat
set PORT=8080
set SOUNDTRACK_DOWNLOAD_DIR=D:\MusicDownloads
python run.py
```

- `PORT`：本机 Web 服务端口，默认 `5000`。
- `SOUNDTRACK_DOWNLOAD_DIR`：服务端下载与媒体库目录；源码运行默认 `web-portal\downloads`。
- `SOUNDTRACK_CACHE_DIR`：试听缓存目录；未设置时使用后端默认值。

## Windows 桌面 EXE

在 Windows **命令提示符（CMD）**中运行：

```bat
cd /d D:\path\to\music-download\web-portal
build-windows.bat
```

脚本会在 `.build-env\` 创建隔离的构建环境，安装项目依赖、PyWebView、PyInstaller 和 Pillow，生成应用图标后打包。无需手动激活虚拟环境。

- 输出：`web-portal\dist\UniversalMusicDownload.exe`
- 下载和媒体库：`%USERPROFILE%\Downloads\通用音乐下载`
- 试听缓存：`%LOCALAPPDATA%\UniversalMusicDownload\cache`
- 应用图标：`app.ico`；网页 favicon：`static\favicon.ico`

构建环境、PyInstaller 中间文件、EXE 和运行时下载目录都属于本机生成内容，已由项目根目录 `.gitignore` 排除。发布 EXE 时建议作为 GitHub Release 附件，而不是提交到源码历史。

## 使用说明

- 顶部可按歌名或歌手搜索；歌手模式会按歌手字段过滤结果，并排除歌曲名等于歌手名的条目。
- 音乐源面板默认全选：咪咕、网易云、酷我、QQ、酷狗、5sing、Jamendo 和 Spotify。部分源可能需要额外登录信息或会受地区、会员权限和平台变化影响。
- 首页热门词来自 QQ 音乐热歌榜，页面启动时联网更新，打开期间每 10 分钟刷新一次；后端缓存约 5 分钟。网络不可用时保留本地推荐词。
- 点击热门标签时会根据数据类型自动切换歌手或歌名搜索模式。
- 可在线播放搜索结果，支持进度拖动；播放频谱为 128 柱。
- 下载任务在服务端显示进度。下载完成后，音频与可用歌词 `.lrc` 会一起保存。
- 浏览器支持文件夹选择 API 时，首次下载可选择本机文件夹，后续使用已记住的位置；浏览器模式的目录句柄保存在该浏览器的 IndexedDB。若浏览器不支持或未选目录，则使用浏览器默认下载行为。
- 最近搜索保存在浏览器 `localStorage`；深浅主题和来源选择按页面当前会话处理。

## 数据位置

| 运行方式 | 服务端媒体库/临时下载 | 试听缓存 | 浏览器已选目录 |
|---|---|---|---|
| `python run.py` | `web-portal\downloads\`，可用 `SOUNDTRACK_DOWNLOAD_DIR` 覆盖 | 后端默认缓存目录，可用 `SOUNDTRACK_CACHE_DIR` 覆盖 | 浏览器 IndexedDB |
| Windows EXE | `%USERPROFILE%\Downloads\通用音乐下载\` | `%LOCALAPPDATA%\UniversalMusicDownload\cache\` | `%LOCALAPPDATA%\UniversalMusicDownload\webview\` |

源码模式与 EXE 模式的路径不同；修改下载目录前请先确认当前运行方式。

## API 概览

所有 API 由 `src/app.py` 提供，仅供本机页面使用。

| 方法 | 路径 | 用途 |
|---|---|---|
| `GET` | `/api/sources` | 音乐源及默认配置 |
| `GET` | `/api/hot-searches` | 获取 QQ 热歌榜并生成歌手/歌曲标签 |
| `GET` | `/api/search?q=&sources=` | SSE 流式搜索 |
| `GET` | `/api/stream/<token>` | 音频代理，支持 Range 请求 |
| `GET` | `/api/cover/<token>` | 封面代理 |
| `GET` | `/api/lyric/<token>` | 获取已解析歌词 |
| `POST` | `/api/download` | 发起下载，JSON `{ "token": "..." }` |
| `GET`, `POST` | `/api/download/concurrency` | 读取/设置并发下载数（1–5） |
| `GET` | `/api/download/<id>/progress` | SSE 下载进度 |
| `DELETE` | `/api/download/<id>` | 取消下载 |
| `GET` | `/api/file/<id>` | 读取已完成的服务端临时文件 |
| `GET` | `/api/library` | 列出本机媒体库 |
| `DELETE` | `/api/library/delete/<path>` | 删除媒体库中的歌曲及关联文件 |
| `GET` | `/api/library/file/<path>` | 播放媒体库中的歌曲 |
| `GET` | `/api/library/cover/<path>` | 读取媒体库歌曲封面 |

## 故障排查

- **5000 端口占用：** 源码运行前设置另一个 `PORT`；关闭已有服务时请确认对应进程。
- **EXE 无法启动或显示空白：** 确认 Windows 已安装 Microsoft Edge WebView2 Runtime，再从 `dist\UniversalMusicDownload.exe` 启动。
- **热门词没有更新：** 检查网络是否能访问 QQ 音乐热歌榜接口；接口不可用时页面会保留本地推荐词。
- **文件夹选择不可用：** 使用支持 File System Access API 的最新版 Edge 或 Chrome，并通过 `localhost` 打开页面。
- **搜索无结果或某音乐源报错：** 上游服务可能限流、不可访问或变更接口；尝试启用/关闭其他来源。

## 目录结构

```text
web-portal/
├── build-windows.bat       Windows CMD 打包入口
├── desktop.py              PyWebView 桌面启动器
├── make_icon.py            生成 EXE 图标和 favicon
├── app.ico                 应用图标源文件
├── requirements.txt        Web 运行依赖
├── run.py                  本机 Flask 启动器
├── static/
│   ├── index.html          Web 界面和前端逻辑
│   └── favicon.ico         浏览器标签图标
└── prototype/
    └── index.html          早期静态原型
```

## 致谢与使用边界

搜索与音频 URL 解析由 [musicdl](https://github.com/CharlesPikachu/musicdl) 提供。本项目不绕过登录、会员权限或平台访问控制。请遵守音乐平台条款与适用的版权法律。

## 开源协议

本项目原创代码与文档采用仓库根目录的 [MIT License](../LICENSE)，版权归 Kaybee 所有。`musicdl`、其他第三方依赖、音乐平台内容及商标不在本项目许可证授权范围内，仍分别遵循其自身许可证、版权及平台条款。分发依赖或 EXE 前，请核对并保留适用的第三方声明。
