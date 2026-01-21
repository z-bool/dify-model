## dify-model (GitHub 安装方式)

**Author:** cursor  
**Version:** 0.0.1  
**Type:** Tool Plugin

### 描述

这是一个可通过 GitHub 安装的 Dify 插件。此文件夹包含完整的插件结构，可以推送到 GitHub 仓库并通过 Dify 的 GitHub 安装功能安装。

### 安装方式

#### 方法 1: 通过 Dify 界面安装（推荐）

1. 在 Dify 插件页面，选择 **"通过 GitHub 安装"**
2. 输入 GitHub 仓库 URL（例如：`https://github.com/your-username/your-repo`）
3. 选择标签版本（如：`v0.0.1`）
4. 点击安装

#### 方法 2: 手动下载安装

1. 访问 GitHub Releases 页面
2. 下载 `.difypkg` 文件
3. 在 Dify 插件页面选择 **"通过本地文件安装"**
4. 上传下载的 `.difypkg` 文件

### 发布新版本

#### 自动发布（推荐）

1. **创建并推送标签**:
   ```bash
   git tag v0.0.2
   git push origin v0.0.2
   ```

2. GitHub Actions 会自动：
   - 从 manifest.yaml 读取版本号
   - 打包插件
   - 创建 GitHub Release
   - 附加 `.difypkg` 文件到 Release

#### 手动打包

如果需要手动打包，可以使用 GitHub Actions 的 "Package Plugin" workflow：

1. 进入 GitHub Actions 页面
2. 选择 "Package Plugin (Manual)" workflow
3. 点击 "Run workflow"

### 解决 "未找到发布版本" 问题

如果遇到 "未找到发布版本。请检查 GitHub 仓库或输入的 URL。" 错误，请检查：

1. **确保已创建 GitHub Release**:
   - 访问仓库的 Releases 页面
   - 确保至少有一个已发布的 Release（不是 Draft）
   - Release 的标签格式应该是 `v0.0.1` 或类似的版本号

2. **确保 Release 中包含 .difypkg 文件**:
   - 在 Release 页面检查 Assets
   - 必须有 `dify-model-x.x.x.difypkg` 文件
   - 如果没有，请使用 Release workflow 重新创建

3. **检查仓库 URL**:
   - 确保 URL 格式正确：`https://github.com/username/repo-name`
   - 或 `username/repo-name`
   - 不要包含 `.git` 后缀

4. **检查仓库权限**:
   - 如果是私有仓库，确保 Dify 有权限访问
   - 或使用公共仓库

5. **创建 Release 步骤**:
   ```bash
   # 1. 确保代码已提交并推送
   git add .
   git commit -m "Release v0.0.1"
   git push origin main
   
   # 2. 创建标签并推送
   git tag v0.0.1
   git push origin v0.0.1
   
   # 3. GitHub Actions 会自动创建 Release
   ```

### 目录结构

```
github/
├── .github/
│   └── workflows/
│       ├── release.yml      # 自动创建 Release
│       └── package.yml      # 手动打包
├── _assets/                 # 资源文件
│   ├── icon.svg
│   └── icon-dark.svg
├── provider/                # 插件提供者
│   ├── dify-model.yaml
│   └── dify-model.py
├── tools/                   # 工具定义
│   ├── dify-model.yaml
│   └── dify-model.py
├── manifest.yaml            # 插件清单
├── main.py                  # 入口文件
├── requirements.txt         # Python 依赖
└── PRIVACY.md              # 隐私政策
```

### 注意事项

⚠️ 此插件仅用于安全测试目的，请勿在生产环境中使用。

### 本地开发

```bash
# 安装依赖
pip install -r requirements.txt

# 运行插件
python main.py
```
