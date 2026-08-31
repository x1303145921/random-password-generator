# CHANGELOG

本项目的所有重要变更均记录在此文件中。格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [v1.2.0] - 2026-08-31

### 🧰 下载即用体验升级（对标便携工具标准）

#### 新增
- **便携发布包** `random-password-generator-portable-v1.2.0.zip`（仅 75 KB）：解压即用，无需安装、无需 Python、无需联网；整个文件夹可随意移动 / U 盘携带
- **THIRD-PARTY-NOTICES.txt**：第三方组件声明
- **RELEASE.md**：发布指南（发版五步走）

#### 优化
- **启动器合并**：删除重复的 `src/launcher.vbs`，根目录 `启动随机密码生成器.vbs` 成为唯一入口；自动探测 `src/index.html` / `index.html` 两种目录布局
- **浏览器探测增强**：Edge 32/64 位 + Chrome 系统级 / 用户级（LOCALAPPDATA）全覆盖，均找不到时兑底系统默认
- **安装到桌面.bat**：重复安装时自动覆盖旧快捷方式，不再产生重复图标
- **下载最新版.bat**：改为下载便携包（portable 命名），提示语更清晰

## [v1.1.1] - 2026-08-31

### 🧰 工具箱脚本补充
- 新增 `安装到桌面.bat`（一键创建桌面快捷方式）、`下载最新版.bat`（一键下载 + 国内镜像兜底）、`README.txt`（小白快速说明）
- 移除误解的复制版 bat

## [v1.1.0] - 2026-08-31

### 🐋 文件夹记忆优化（免重复选择）

#### 修复
- **重新打开后免重选文件夹**：上次选择的文件夹持久化句柄，打开页面时授权仍在→直接恢复；待重新授权→状态栏提示「点『选择文件夹』即可恢复」，点击时自动重新授权（免开系统对话框），不再强制重新浏览目录
- 记忆降级兜底：IndexedDB 不可用时以 localStorage 记录文件夹名并提示

## [v1.0.0] - 2026-08-31

### 🎉 首个开源版本（网页版重构定稿）

**形态重构**：从「Python CLI + exe」重构为「浏览器离线网页工具」——无黑窗口、无需 Python、双击即用。

#### 新增
- **网页版主工具** `src/index.html`（单文件，零依赖）
  - 双模式：随机字符（长度 4–64、字符集自由勾选、排除易混淆字符）/ 密码短语（中英文词库各 100+ 词、分隔符、首字母大写、末尾数字/符号）
  - 强度评估（极弱→极强）+ 熵值 bit + 字符池/词库元信息
  - **📁 选择文件夹 + 一键保存**：`showDirectoryPicker` 选择一次记住（IndexedDB 持久化），文件名可自定义，一键写入；权限自动请求，失败自动降级
  - 另存为…（系统对话框）/ 批量生成 1–10 / 一键复制 / 深浅主题 / 本次记录 / 快捷键（Enter 生成、Ctrl+C 复制）
- **无窗口启动器**：VBS 直调 Edge（裸路径方式最可靠），并静默修复损坏的 `.html` 文件关联（HKCU 用户级、可逆、免管理员）
- **应用图标**：渐变圆角卡片 + 锁（`assets/icon.ico` 多尺寸 + PNG）
- **桌面快捷方式**：指向启动器，带自定义图标

#### 修复
- 修复系统 `.html` 关联指向已失效 IE 导致双击打不开的问题
- 修复词库行括号缺失导致页面 JS 崩溃的隐患（曾导致整页白屏风险）
- 修复命令行版双击报「不是内部或外部命令」（PATH 无 python）——通过网页化彻底绕开

#### 安全
- 全程本地计算，零网络请求；仅用户显式保存才写文件
- 加密级随机源 `crypto.getRandomValues`

#### 结构
- 目录重组为开源形态：`src/`（网页版 + CLI）、`assets/`（图标）、根目录文档
- CLI 版保留在 `src/cli/`（Python 标准库），exe 打包方式见 README

[v1.2.0]: https://github.com/x1303145921/random-password-generator/compare/v1.1.1...v1.2.0
[v1.1.1]: https://github.com/x1303145921/random-password-generator/compare/v1.1.0...v1.1.1
[v1.1.0]: https://github.com/x1303145921/random-password-generator/compare/v1.0.0...v1.1.0
[v1.0.0]: https://github.com/x1303145921/random-password-generator/releases/tag/v1.0.0
