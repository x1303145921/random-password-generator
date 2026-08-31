# 发布指南（Release Guide）

本项目的发布流程。完整执行约 5 分钟。

## 前置检查

- [ ] 已安装 GitHub CLI（`gh --version`）或已配置 git 凭据
- [ ] 网络可用（GitHub 访问慢时可开 Watt Toolkit hosts 加速）
- [ ] 工作区干净：`git status` 无未提交改动

## 发版步骤

### 1. 更新版本号（三处必须同步）

| 文件 | 位置 |
|---|---|
| `src/index.html` | footer 版本号（如 `v1.2.0`） |
| `CHANGELOG.md` | 顶部追加新版本条目 + 底部链接 |
| `下载最新版.bat` | `set "VER=..."` 变量 |

### 2. 重打便携包

便携包内容 = 最小可运行集（不含 .git / .github / scripts / cli）：

```
random-password-generator/
├── src/index.html
├── assets/（icon.ico + icon.png + icon-256.png）
├── 启动随机密码生成器.vbs
├── 安装到桌面.bat
├── 下载最新版.bat
├── README.txt
└── LICENSE
```

打包命令（7-Zip）：

```
7z a -tzip random-password-generator-portable-v<VER>.zip <staging>\random-password-generator
```

> ⚠️ 中文文件（VBS / bat / README.txt）必须保持 GBK/ANSI 编码，不要用 UTF-8 重写，否则中文 Windows 下乱码。

### 3. 提交并打 tag

```bash
git add -A
git commit -m "v<VER>: <一句话说明>"
git tag v<VER>
git push origin main --tags
```

### 4. 创建 Release

GitHub 网页：仓库 → Releases → Draft a new release → 选 tag `v<VER>` → 上传便携包 zip → 发布。

或 CLI：

```bash
gh release create v<VER> random-password-generator-portable-v<VER>.zip \
  --title "v<VER>" --notes "变更见 CHANGELOG.md"
```

### 5. 验证

- [ ] 下载 zip → 解压 → 双击 `启动随机密码生成器.vbs` 能正常打开
- [ ] 「选择文件夹」保存授权正常、重开记忆正常
- [ ] Releases 页 asset 可下载、`下载最新版.bat` 可拉到新包

## 注意事项

- **分支**：主干为 `main`（CI 监听 main；不要用 master 推）
- **CI**：push 后 .github/workflows/ci.yml 会自动跑语法检查，红叉说明有语法问题
- **zip 不入库**：便携包仅上传到 GitHub Releases（.gitignore 已排除 *.zip）
- **exe 不入库**：CLI 的 exe 构建产物同样只走 Releases（如需要发布）
