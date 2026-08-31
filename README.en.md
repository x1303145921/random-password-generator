<div align="center">

# 🔐 Random Password Generator

A fully offline password generator — **random character passwords** and **passphrases** (memorable yet hard to guess), open and use instantly, no network required.

**Dual modes**　|　**Cryptographically secure RNG**　|　**Pick-a-folder one-click save**　|　**Zero-dependency single file**

[![Version](https://img.shields.io/badge/Version-v1.2.0-2ea44f)](https://github.com/x1303145921/random-password-generator/releases/latest)
[![License](https://img.shields.io/badge/License-MIT-blue)](./LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%2F11-0078d6)](https://github.com/x1303145921/random-password-generator#quick-start)

</div>

> [!NOTE]
> Rebuilt from an old Python CLI password generator into a **browser-based offline tool**: no terminal windows, no Python required, double-click to run. A CLI version (`src/cli/`) and an exe packaging guide are also included.

## ✨ Features

### Random character passwords
- Length 4–64, toggle uppercase / lowercase / digits / symbols
- Option to exclude ambiguous characters (`0 O 1 l I |`)
- Real-time strength meter (very weak → very strong) + entropy (bits)

### Passphrases (memorable, hard to guess)
- 100+ common words per language (Chinese / English), 3–8 random words
- Separators (`-` `_` space `.`), optional capitalize + trailing digit / symbol
- Same strength & entropy scoring

### Saving & productivity
- **📁 Pick a folder + one-click save**: pick once, remembered; save with a click, custom filename
- **Save as…**: system dialog for full control (works in every browser)
- Batch generation (1–10), one-click copy, light/dark theme, in-session history (memory only)

## 📦 Download & run (Windows 10 / 11)

| Method | Action |
|---|---|
| **Portable zip (recommended)** | Download `random-password-generator-portable-v1.2.0.zip` (only 75 KB) → unzip → double-click `启动随机密码生成器.vbs` |
| **One-click updater** | Double-click `下载最新版.bat` (fetches from GitHub Releases with China mirror fallback) |
| **Desktop shortcut** | After unzipping, run `安装到桌面.bat` to create an icon on the desktop |
| **Direct** | Open `src/index.html` in a browser (works on any OS / browser) |

> No install, no Python, no internet needed. Move the whole folder anywhere — even a USB stick.

## 🖼️ Preview

<img src="assets/screenshot.png" alt="Preview" width="720">

> [!IMPORTANT]
> The first time you use "选择文件夹" or "另存为…", the browser shows "This site can see your edits" — this is a **one-time permission** for local file access. Click "Allow" and it won't appear again (Edge / Chrome).

## 🔒 Security

- **Cryptographically secure RNG** via `crypto.getRandomValues` (CLI uses Python `secrets`)
- **100% local**: single HTML file, zero network requests
- **No auto-save**: files are written only when you explicitly save

## 🛠️ Tech stack

| Component | Details |
|---|---|
| Web app | Pure HTML / CSS / vanilla JS, single file, no build step |
| RNG | `crypto.getRandomValues` (cryptographically secure) |
| Folder memory | `showDirectoryPicker` + IndexedDB (graceful fallback) |
| Launcher | VBS → Edge / Chrome, silently fixes broken `.html` association (HKCU, reversible) |
| CLI | Python 3 stdlib (`secrets` / `argparse`), no third-party deps |

## 📁 Structure

```
random-password-generator/
├── src/
│   ├── index.html              ← main web tool (single file)
│   └── cli/
│       ├── password_generator.py   ← CLI version (Python 3, stdlib only)
│       └── run.bat
├── assets/icon.ico, icon.png, screenshot.png
├── 启动随机密码生成器.vbs       ← portable launcher (auto-locates page, fixes .html association)
├── 安装到桌面.bat               ← one-click desktop shortcut
├── 下载最新版.bat               ← one-click downloader (China mirrors)
├── scripts/check-html.js       ← inline-JS syntax check (CI)
├── .github/workflows/ci.yml    ← CI: syntax checks (HTML / Python / VBS)
├── random-password-generator-portable-v1.2.0.zip  ← release package (75 KB)
├── README.md / README.en.md
├── CHANGELOG.md / RELEASE.md
├── CONTRIBUTING.md / SECURITY.md / THIRD-PARTY-NOTICES.txt
└── LICENSE (MIT)
```

## 🛠️ CLI (optional)

```bash
# 16-char random with upper/digits/symbols
python src/cli/password_generator.py -l 16 -u -d -s

# 5 English words, capitalized, underscore-separated
python src/cli/password_generator.py --phrase -w 5 --lang en --capital --sep _

# Save to a folder (auto-created)
python src/cli/password_generator.py --phrase -w 4 --lang zh --save --name 我的密码 --dir D:\我的密码
```

Build exe (requires PyInstaller):

```bash
python -m PyInstaller --onefile --console --name 随机密码生成器 src/cli/password_generator.py
```

## 🤝 Contributing

Issues and PRs welcome. Please read [CONTRIBUTING.md](./CONTRIBUTING.md) first.

## 📄 License

[MIT](./LICENSE) © 2026 Yan
