# 通用音乐下载

本项目包含两个入口，请根据需要选择：

| 入口 | 目录 | 说明 |
|---|---|---|
| 通用音乐下载 | [`web-portal/`](web-portal/README.md) | 当前 Web 界面和 Windows 单文件 EXE，默认启用全部音乐源 |
| Soundtrack | [`src/`](src/README.md) | 原始播放器界面及其 macOS/Windows 桌面打包流程 |

## 快速开始

使用浏览器运行 Web 版：

```bat
cd web-portal
python -m pip install -r requirements.txt
python run.py
```

打开 `http://127.0.0.1:5000`。Windows 桌面版可在 `web-portal` 目录运行 `build-windows.bat`，生成 `web-portal\dist\UniversalMusicDownload.exe`。

完整的运行、下载、数据目录、接口和故障排查说明见 [Web 版使用与开发文档](web-portal/README.md)。

## 项目与打包说明

- 搜索与音频处理基于 [musicdl](https://github.com/CharlesPikachu/musicdl)。
- Web 服务仅监听本机地址，不作为公网服务器部署。
- 下载目录、缓存、虚拟环境和打包输出是本机生成数据，不应提交到 Git；根目录 `.gitignore` 已排除这些路径。
- EXE 使用 PyInstaller 单文件打包；发布二进制时建议作为 GitHub Release 附件，而不是提交到源码历史。

## 开源协议

本仓库原创代码与文档采用 [MIT License](LICENSE)，版权归 Kaybee 所有。第三方依赖、音乐平台提供的内容及其商标不在本协议授权范围内，分别遵循各自的许可证、版权和平台条款。再分发依赖或打包版前，请核对并保留相应第三方声明。

> 请遵守音乐平台条款与适用的版权法律。本项目仅供学习研究。
