# 贡献指南 · Contributing

感谢你愿意参与改进！这个项目很小，但值得认真对待。

## 开发环境

- 网页版：无构建步骤，直接编辑 `src/index.html`（HTML + CSS + 原生 JS）
- 命令行版：Python 3（标准库，无第三方依赖）
- 修改后跑一遍自检：`node scripts/check-html.js`（校验 HTML 内 JS 语法）+ `python -m py_compile src/cli/password_generator.py`

## 提 Issue

- 描述清楚复现步骤、预期行为与实际行为
- 附上浏览器版本（Edge/Chrome 等）与操作系统
- 若与保存功能相关，说明浏览器弹窗/权限提示的情况

## 提 PR

1. Fork 本仓库，从 `main` 分支切新分支
2. 保持改动聚焦：一个 PR 解决一个问题
3. 代码风格与现有保持一致（简洁、无构建、中文界面文案）
4. 修改词库时注意：`src/index.html` 与 `src/cli/password_generator.py` 的词库需同步
5. 提交前运行自检，通过后开 PR

## 行为准则

- 友善、具体、就事论事
- 本工具定位：纯本地、零依赖、隐私优先——不接受引入网络请求或第三方运行时的改动
