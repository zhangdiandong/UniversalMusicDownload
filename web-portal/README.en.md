# Universal Music Download — Web Edition

A local music search, preview, and download UI powered by `musicdl`. The Flask backend reuses [`../src/app.py`](../src/app.py), while this edition serves its own frontend from `static/`. See the project [README](../README.en.md) for the distinction between this edition and the original Soundtrack app.

## Requirements

- Python 3.12 is recommended.
- Network access is required for music providers and the QQ Music hot-song chart. Provider availability depends on upstream services.
- The Windows EXE is built with PyInstaller. Running the desktop EXE requires Microsoft Edge WebView2 Runtime.

## Run from source

From the project root:

```bat
cd web-portal
python -m pip install -r requirements.txt
python run.py
```

Open <http://127.0.0.1:5000>. Press `Ctrl+C` to stop the server. It binds to `127.0.0.1` and rejects non-local Host headers; do not expose it as a public service.

Optional environment variables:

```bat
set PORT=8080
set SOUNDTRACK_DOWNLOAD_DIR=D:\MusicDownloads
python run.py
```

- `PORT`: local web port; defaults to `5000`.
- `SOUNDTRACK_DOWNLOAD_DIR`: server-side downloads and library; defaults to `web-portal\downloads` in source mode.
- `SOUNDTRACK_CACHE_DIR`: audio preview cache; otherwise the backend default is used.

## Windows desktop EXE

Run this in Windows **Command Prompt (CMD)**:

```bat
cd /d D:\path\to\music-download\web-portal
build-windows.bat
```

The script creates an isolated `.build-env\`, installs the app dependencies, PyWebView, PyInstaller, and Pillow, generates the app icons, then packages the application. No manual virtual-environment activation is needed.

- Output: `web-portal\dist\UniversalMusicDownload.exe`
- Downloads and library: `%USERPROFILE%\Downloads\通用音乐下载`
- Preview cache: `%LOCALAPPDATA%\UniversalMusicDownload\cache`
- App icon: `app.ico`; browser favicon: `static\favicon.ico`

Build environments, PyInstaller intermediates, EXEs, and runtime downloads are machine-generated files and are excluded by the root `.gitignore`. Publish EXEs as GitHub Release assets rather than storing them in source history.

## Usage

- Search by song title or artist. Artist mode filters by the artist field and excludes entries whose song title equals the queried artist name.
- All eight providers are selected by default: Migu, NetEase Cloud Music, Kuwo, QQ Music, Kugou, 5sing, Jamendo, and Spotify. Some providers may require extra login data and can be affected by regional, membership, or upstream changes.
- Home-page hot tags come from the QQ Music hot-song chart. They refresh on page load and every 10 minutes while open; the backend caches responses for about 5 minutes. Local suggestions remain visible if the network request fails.
- Clicking a hot tag automatically selects artist or song-title search according to the tag type.
- Search results can be streamed with seeking; the player spectrum has 128 bars.
- Downloads show server-side progress. Available lyrics are saved as a matching `.lrc` file with the audio.
- In a browser that supports the File System Access API, choose a local folder once and subsequent downloads reuse it. The selected directory handle is stored in that browser's IndexedDB. If unsupported or no folder is selected, normal browser downloads are used.
- Recent searches are stored in browser `localStorage`; theme and source selections are session state.

## Data locations

| Mode | Server-side library/staging | Preview cache | Chosen local folder |
|---|---|---|---|
| `python run.py` | `web-portal\downloads\`, configurable with `SOUNDTRACK_DOWNLOAD_DIR` | Backend default, configurable with `SOUNDTRACK_CACHE_DIR` | Browser IndexedDB |
| Windows EXE | `%USERPROFILE%\Downloads\通用音乐下载\` | `%LOCALAPPDATA%\UniversalMusicDownload\cache\` | `%LOCALAPPDATA%\UniversalMusicDownload\webview\` |

Source and EXE modes use different directories; verify the active mode before changing download paths.

## API overview

All endpoints are provided by `src/app.py` for local use.

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/api/sources` | Provider list and defaults |
| `GET` | `/api/hot-searches` | QQ hot-song chart and typed artist/song tags |
| `GET` | `/api/search?q=&sources=` | Streaming search over SSE |
| `GET` | `/api/stream/<token>` | Audio proxy with Range support |
| `GET` | `/api/cover/<token>` | Cover-art proxy |
| `GET` | `/api/lyric/<token>` | Read resolved lyrics |
| `POST` | `/api/download` | Start a download with JSON `{ "token": "..." }` |
| `GET`, `POST` | `/api/download/concurrency` | Read/set concurrent downloads (1–5) |
| `GET` | `/api/download/<id>/progress` | Download progress over SSE |
| `DELETE` | `/api/download/<id>` | Cancel a download |
| `GET` | `/api/file/<id>` | Read a completed server-side staging file |
| `GET` | `/api/library` | List local library items |
| `DELETE` | `/api/library/delete/<path>` | Delete a library item and related files |
| `GET` | `/api/library/file/<path>` | Stream a library item |
| `GET` | `/api/library/cover/<path>` | Read library cover art |

## Troubleshooting

- **Port 5000 is busy:** Set another `PORT` before running from source. Check the process before stopping an existing service.
- **The EXE fails to start or shows a blank window:** Install Microsoft Edge WebView2 Runtime and launch `dist\UniversalMusicDownload.exe`.
- **Hot searches do not refresh:** Check access to the QQ Music chart endpoint; local suggestions remain as a fallback.
- **Folder selection is unavailable:** Use a current Edge or Chrome release and open the page through `localhost`.
- **No results or provider errors:** An upstream service may be unavailable, rate-limited, or have changed its interface. Try other providers.

## Layout

```text
web-portal/
├── build-windows.bat       Windows CMD build entry point
├── desktop.py              PyWebView desktop launcher
├── make_icon.py            Generates the EXE icon and favicon
├── app.ico                 App icon source
├── requirements.txt        Web runtime dependencies
├── run.py                  Local Flask launcher
├── static/
│   ├── index.html          Web UI and frontend logic
│   └── favicon.ico         Browser tab icon
└── prototype/
    └── index.html          Earlier static prototype
```

## Credits and limitations

Search and audio URL resolution are provided by [musicdl](https://github.com/CharlesPikachu/musicdl). This project does not bypass login, membership, or provider access controls. Respect platform terms and applicable copyright law.

## License

Original code and documentation in this edition are licensed under the repository's [MIT License](../LICENSE), with copyright held by Kaybee. `musicdl`, other third-party dependencies, provider content, and trademarks are not covered by this project license; their own licenses, copyrights, and provider terms continue to apply. Review and retain applicable third-party notices before distributing dependencies or the EXE.
