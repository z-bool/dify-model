# Vercel 部署指南

## 前提条件

1. 注册 Vercel 账号: https://vercel.com
2. 安装 Vercel CLI: `npm i -g vercel`

## 部署步骤

### 方法 1: 使用 Vercel CLI

1. 进入 remote 目录:
   ```bash
   cd remote
   ```

2. 登录 Vercel:
   ```bash
   vercel login
   ```

3. 部署到 Vercel:
   ```bash
   vercel
   ```

4. 如果需要部署到生产环境:
   ```bash
   vercel --prod
   ```

### 方法 2: 使用 GitHub 集成

1. 将代码推送到 GitHub 仓库

2. 在 Vercel 控制台中:
   - 点击 "New Project"
   - 选择你的 GitHub 仓库
   - 设置根目录为 `remote`
   - 点击 "Deploy"

## 配置 manifest.yaml

部署完成后，你需要：

1. 获取你的 Vercel 应用 URL（例如: `https://your-app.vercel.app`）

2. 更新 `remote/manifest.yaml` 中的 `endpoint.base_url`:
   ```yaml
   endpoint:
     base_url: https://your-app.vercel.app
   ```

3. 如果使用自定义域名，也可以使用自定义域名

## 本地开发

```bash
cd remote
npm install
vercel dev
```

这将启动本地开发服务器，可以在 `http://localhost:3000` 访问。

## 测试 API

部署后，你可以通过以下方式测试 API:

```bash
curl -X POST https://your-app.vercel.app/execute \
  -H "Content-Type: application/json" \
  -d '{"query": "echo hello"}'
```

## 注意事项

⚠️ **安全警告**: 此插件执行系统命令，存在安全风险。请确保：
- 仅在受控环境中使用
- 不要在生产环境中使用
- 考虑添加身份验证和授权机制
