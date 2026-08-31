<div align="center">

<img src="assets/icon.png" alt="随机密码生成器" width="88">

# 🔐 随机密码生成器 · Random Password Generator

纯本地运行的离线密码工具——**随机字符密码** 与 **密码短语**（好记难猜）双模式，打开即用，全程不联网。

**双模式**　|　**加密级随机源**　|　**选择文件夹一键保存**　|　**零依赖单文件**

[![版本](https://img.shields.io/badge/%E7%89%88%E6%9C%AC-v1.2.0-2ea44f)](https://github.com/x1303145921/random-password-generator/releases/latest)
[![License](https://img.shields.io/badge/License-MIT-blue)](./LICENSE)
[![平台](https://img.shields.io/badge/%E5%B9%B3%E5%8F%B0-Windows%2010%2F11-0078d6)](https://github.com/x1303145921/random-password-generator#%E5%BF%AB%E9%80%9F%E5%BC%80%E5%A7%8B)

</div>

> [!NOTE]
> 借鉴自桌面旧版 Python CLI 密码生成器，重构为**浏览器网页工具**：无黑窗口、无需 Python、双击即用；同时保留命令行版（`src/cli/`）。

## ✨ 功能

### 随机字符密码
- 长度 4–64 自由调节，大写 / 小写 / 数字 / 符号自由勾选
- 可排除易混淆字符（`0 O 1 l I |`），避免手抄出错
- 实时强度评估（极弱 → 极强）+ 熵值 bit 显示

### 密码短语（好记难猜）
- 中 / 英文词库各 100+ 常用词，随机组合 3–8 个词
- 分隔符可选（`-` `_` 空格 `.`），可首字母大写、末尾追加数字 / 符号
- 同样有强度评估与熵值，直观对比「4 个词」vs「16 位乱码」的安全性

### 保存与效率
- **📁 选择文件夹 + 一键保存**：选一次记住，之后点一下直接写入，文件名可自定义
- **另存为…**：系统对话框自选位置与文件名（兼容所有浏览器）
- 批量生成 1–10 个、一键复制、深浅主题、本次记录（仅内存，关闭即清）

## 🚀 快速开始（Windows 10 / 11）

任选一种方式，30 秒内开始使用：

| 方式 | 操作 |
|---|---|
| **便携包（推荐）** | 下载 `random-password-generator-portable-v1.2.0.zip`（仅 75 KB）→ 解压 → 双击 `启动随机密码生成器.vbs` 即用 |
| **一键下载脚本** | 双击 `下载最新版.bat`（自动从 GitHub Releases 获取，含国内镜像加速） |
| **桌面快捷方式** | 解压后双击 `安装到桌面.bat`，桌面生成带图标的快捷方式 |
| **直接打开** | 用浏览器打开 `src/index.html`（其他系统 / 浏览器同样适用） |

> [!IMPORTANT]
> 首次使用「选择文件夹」或「另存为…」时，浏览器会提示「此站点可以看到你所做的编辑」——这是浏览器对本地文件读写权限的**一次性确认**，点「允许」后不再出现（Edge / Chrome 均如此）。

## 🖼️ 界面预览

<img src="assets/screenshot.png" alt="界面预览" width="720">

> 便携包解压后**无需安装、无需 Python、无需联网**，整个文件夹可随意移动、拷贝到 U 盘使用。

## 🔒 安全设计

- **加密级随机源**：浏览器 `crypto.getRandomValues`（密码学安全），CLI 版使用 Python `secrets` 模块
- **纯本地**：单文件 HTML，无任何网络请求，密码不出电脑
- **不自动落盘**：只有你主动点保存才写文件；保存的 txt 请妥善保管，用完建议删除

## 🛠️ 技术栈

| 组件 | 说明 |
|---|---|
| 网页版 | 纯 HTML / CSS / 原生 JavaScript，单文件零依赖，无构建步骤 |
| 随机源 | `crypto.getRandomValues`（密码学安全随机数） |
| 文件夹记忆 | `showDirectoryPicker` + IndexedDB（不可用时自动降级） |
| 启动器 | VBS 调用 Edge / Chrome，静默修复损坏的 `.html` 文件关联（HKCU 用户级、可逆） |
| 命令行版 | Python 3 标准库（`secrets` / `argparse`），无第三方依赖 |

## 📁 目录结构

```
random-password-generator/
├── src/
│   ├── index.html              ← 网页版主工具（单文件，双击即用）
│   └── cli/
│       ├── password_generator.py   ← 命令行版（Python 3，标准库）
│       └── run.bat                 ← 命令行版一键运行
├── assets/
│   ├── icon.ico                ← 应用图标（多尺寸）
│   ├── icon.png / icon-256.png
│   └── screenshot.png          ← 界面预览截图
├── 启动随机密码生成器.vbs       ← 便携启动器（自动定位网页 + 修复 .html 关联）
├── 安装到桌面.bat               ← 一键在桌面创建快捷方式图标
├── 下载最新版.bat               ← 一键下载最新便携包（自动走国内镜像）
├── scripts/
│   └── check-html.js           ← HTML 内联 JS 语法检查（CI 使用）
├── .github/workflows/ci.yml    ← CI：语法自检（HTML / Python / VBS）
├── random-password-generator-portable-v1.2.0.zip  ← 便携发布包（75 KB，解压即用）
├── README.md / README.txt / README.en.md
├── CHANGELOG.md / RELEASE.md
├── CONTRIBUTING.md / SECURITY.md / THIRD-PARTY-NOTICES.txt
└── LICENSE（MIT）
```

## 🛠️ 命令行版（可选）

不需要浏览器时，也可用 Python 命令行版：

```bash
# 随机字符：16 位，含大写/数字/符号
python src/cli/password_generator.py -l 16 -u -d -s

# 密码短语：5 个英文词，首字母大写，下划线分隔
python src/cli/password_generator.py --phrase -w 5 --lang en --capital --sep _

# 保存到指定文件夹（目录不存在自动创建）
python src/cli/password_generator.py --phrase -w 4 --lang zh --save --name 我的密码 --dir D:\我的密码
```

打包 exe（需 PyInstaller）：

```bash
python -m PyInstaller --onefile --console --name 随机密码生成器 src/cli/password_generator.py
```

> 便携包仅包含网页版（最紧凑）；需要命令行版时，直接使用仓库源码 `src/cli/` 即可。

## 🤝 贡献

欢迎提 Issue / PR。请先阅读 [CONTRIBUTING.md](./CONTRIBUTING.md)，安全相关问题请参阅 [SECURITY.md](./SECURITY.md)。

## 📄 License

[MIT](./LICENSE) © 2026 颜
