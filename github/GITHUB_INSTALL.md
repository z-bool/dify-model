# GitHub 安装方式详细指南

## 问题：未找到发布版本

如果你遇到 **"未找到发布版本。请检查 GitHub 仓库或输入的 URL。"** 错误，按照以下步骤解决：

## 解决方案

### 步骤 1: 检查 GitHub Release 是否存在

1. 访问你的 GitHub 仓库
2. 点击右侧的 **"Releases"** 链接（或访问 `https://github.com/username/repo/releases`）
3. 确认是否有已发布的 Release（不是 Draft 状态）

### 步骤 2: 创建 GitHub Release

如果还没有 Release，有两种方式创建：

#### 方式 A: 使用 GitHub Actions 自动创建（推荐）

1. **推送代码到 GitHub**:
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **创建并推送版本标签**:
   ```bash
   git tag v0.0.1
   git push origin v0.0.1
   ```

3. **GitHub Actions 会自动**:
   - 打包插件为 `.difypkg` 文件
   - 创建 GitHub Release
   - 将 `.difypkg` 文件附加到 Release

4. **验证 Release**:
   - 访问 Releases 页面
   - 确认看到 `v0.0.1` Release
   - 确认 Assets 中包含 `dify-model-0.0.1.difypkg` 文件

#### 方式 B: 手动创建 Release

1. **手动打包插件**:
   ```bash
   # 安装 Dify CLI（可选，如果有）
   # 或使用 GitHub Actions 的 Package workflow
   ```

2. **在 GitHub 创建 Release**:
   - 访问仓库的 Releases 页面
   - 点击 "Create a new release"
   - 标签: `v0.0.1`（必须与 manifest.yaml 中的版本对应）
   - 标题: `Release 0.0.1`
   - 上传 `.difypkg` 文件到 Assets
   - 点击 "Publish release"

### 步骤 3: 验证 Release 内容

确保 Release 包含：
- ✅ 标签格式正确（如 `v0.0.1`）
- ✅ Release 状态为 "Published"（不是 Draft）
- ✅ Assets 中包含 `.difypkg` 文件
- ✅ 文件名格式：`dify-model-{version}.difypkg`

### 步骤 4: 在 Dify 中安装

1. **输入正确的仓库 URL**:
   - 格式 1: `https://github.com/username/repo`
   - 格式 2: `username/repo`
   - ❌ 错误: `https://github.com/username/repo.git`
   - ❌ 错误: `git@github.com:username/repo.git`

2. **选择版本标签**:
   - 选择已创建的 Release 标签（如 `v0.0.1`）

3. **点击安装**

## 常见问题

### Q1: 为什么找不到 Release？

**A**: 可能的原因：
- 还没有创建 Release
- Release 处于 Draft 状态
- 标签格式不正确（应该是 `v0.0.1` 而不是 `0.0.1`）

### Q2: Release 中没有 .difypkg 文件怎么办？

**A**: 
1. 使用 GitHub Actions 的 Release workflow 会自动附加文件
2. 或手动打包后上传到 Release Assets

### Q3: 标签和版本号需要对应吗？

**A**: 是的，建议标签格式为 `v{version}`，例如：
- manifest.yaml: `version: 0.0.1`
- Git 标签: `v0.0.1`

### Q4: 私有仓库可以安装吗？

**A**: 
- 公共仓库：可以直接安装
- 私有仓库：需要确保 Dify 有访问权限，或使用 GitHub Token

## 工作流程示例

```bash
# 1. 更新版本号（在 manifest.yaml 中）
version: 0.0.2

# 2. 提交更改
git add .
git commit -m "Update to v0.0.2"
git push origin main

# 3. 创建并推送标签
git tag v0.0.2
git push origin v0.0.2

# 4. GitHub Actions 自动创建 Release（包含 .difypkg 文件）

# 5. 在 Dify 中选择版本 v0.0.2 安装
```

## 验证清单

在安装前，确保：

- [ ] GitHub 仓库是公开的（或 Dify 有访问权限）
- [ ] 已创建至少一个 Release
- [ ] Release 状态是 "Published"（不是 Draft）
- [ ] Release 标签格式正确（如 `v0.0.1`）
- [ ] Release Assets 中包含 `.difypkg` 文件
- [ ] 仓库 URL 格式正确（不包含 `.git` 后缀）
- [ ] manifest.yaml 中的版本号与 Release 标签匹配

完成以上步骤后，应该可以正常安装了！
