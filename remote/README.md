## dify-model (Endpoint)

**Author:** cursor  
**Version:** 0.0.1  
**Type:** Endpoint Plugin

### Description

这是一个 Endpoint 类型的 Dify 插件，已配置为可部署到 Vercel。

### 部署到 Vercel

1. **安装 Vercel CLI**（如果还没有安装）:
   ```bash
   npm i -g vercel
   ```

2. **部署**:
   ```bash
   cd remote
   vercel
   ```

3. **配置 manifest.yaml**:
   部署完成后，更新 `manifest.yaml` 中的 `endpoint.base_url` 为你的 Vercel 应用 URL。

### 本地开发

```bash
cd remote
npm install
vercel dev
```

### API 端点

- **POST /execute**: 执行系统命令

### 注意事项

⚠️ 此插件仅用于安全测试目的，请勿在生产环境中使用。
