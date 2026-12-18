# Universal Music Download

This project contains two application entry points:

| Edition | Directory | Description |
|---|---|---|
| Universal Music Download | [`web-portal/`](web-portal/README.en.md) | Current web UI and single-file Windows EXE; all sources are enabled by default |
| Soundtrack | [`src/`](src/README.en.md) | Original player UI and its macOS/Windows desktop build workflows |

## Quick start

Run the web edition in a browser:

```bat
cd web-portal
python -m pip install -r requirements.txt
python run.py
```

Open `http://127.0.0.1:5000`. To build the Windows desktop app, run `build-windows.bat` from `web-portal`; it writes `web-portal\dist\UniversalMusicDownload.exe`.

See the [web edition guide](web-portal/README.en.md) for running, downloading, data locations, APIs, and troubleshooting.

## Project and packaging notes

- Search and audio handling are powered by [musicdl](https://github.com/CharlesPikachu/musicdl).
- The web server binds to localhost and is not intended for public deployment.
- Downloads, caches, virtual environments, and build outputs are local generated data and should not be committed. The root `.gitignore` excludes these paths.
- The Windows app is packaged as a PyInstaller one-file executable. Publish binaries as GitHub Release assets rather than storing them in source history.

## License

Original code and documentation in this repository are licensed under the [MIT License](LICENSE), with copyright held by Kaybee. Third-party dependencies, provider-supplied content, and trademarks are not covered by this license and remain subject to their own licenses, copyrights, and provider terms. Review and retain applicable third-party notices when redistributing dependencies or packaged builds.

> Respect music-platform terms and applicable copyright law. For learning and research only.
