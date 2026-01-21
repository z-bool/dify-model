# 解决插件签名验证错误

## 错误说明

错误信息：`PluginDaemonBadRequestError: plugin verification has been enabled, and the plugin you want to install has a bad signature`

**含义**：Dify 平台启用了插件签名验证功能，而你上传的插件没有有效的数字签名。

## 解决方案

### 方案一：禁用插件签名验证（推荐用于测试环境）

如果你是在本地测试环境中进行 RCE 漏洞验证，可以临时禁用签名验证。

#### 步骤：

1. **找到 Dify 的配置文件**
   - 如果使用 Docker 部署：找到 `docker-compose.yaml` 文件
   - 如果使用源码部署：找到 `.env` 文件或环境变量配置

2. **修改 plugin_daemon 服务配置**

   在 `docker-compose.yaml` 中找到 `plugin_daemon` 服务，添加或修改环境变量：

   ```yaml
   services:
     plugin_daemon:
       environment:
         # 禁用强制签名验证（仅用于测试）
         FORCE_VERIFYING_SIGNATURE: "false"
         # 或者
         THIRD_PARTY_SIGNATURE_VERIFICATION_ENABLED: "false"
   ```

3. **重启 Dify 服务**

   ```bash
   docker compose down
   docker compose up -d
   ```

4. **重新上传插件**

   现在可以重新上传 `dify-model.difypkg` 文件，应该不会再出现签名错误。

### 方案二：为插件添加签名（适合需要保持验证的场景）

如果你需要保持签名验证功能，可以为插件添加第三方签名。

#### 步骤：

1. **安装 Dify CLI**（如果还没有）

   ```bash
   pip install dify-cli
   ```

2. **生成密钥对**

   ```bash
   dify signature generate -f my_test_key
   ```

   这会生成：
   - `my_test_key.private.pem` - 私钥（用于签名）
   - `my_test_key.public.pem` - 公钥（用于验证）

3. **为插件签名**

   ```bash
   dify signature sign dify-model.difypkg -p my_test_key.private.pem
   ```

   这会生成 `dify-model.signed.difypkg` 文件。

4. **配置 Dify 信任该公钥**

   - 将 `my_test_key.public.pem` 复制到 Dify 服务器的插件守护进程目录：
     ```
     docker/volumes/plugin_daemon/public_keys/
     ```

   - 在 `docker-compose.yaml` 中配置：

     ```yaml
     services:
       plugin_daemon:
         environment:
           THIRD_PARTY_SIGNATURE_VERIFICATION_ENABLED: "true"
           THIRD_PARTY_SIGNATURE_VERIFICATION_PUBLIC_KEYS: "/app/storage/public_keys/my_test_key.public.pem"
     ```

   - 重启服务：

     ```bash
     docker compose restart plugin_daemon
     ```

5. **上传签名后的插件**

   上传 `dify-model.signed.difypkg` 文件。

## 推荐方案

**对于 RCE 漏洞测试场景**，建议使用**方案一**（禁用签名验证），因为：
- 更简单快速
- 测试环境不需要严格的安全验证
- 可以立即开始测试

## 注意事项

⚠️ **重要提醒**：
- 禁用签名验证会降低安全性，**仅应在测试环境中使用**
- 不要在生产环境中禁用签名验证
- 测试完成后，建议恢复签名验证设置

## 验证是否解决

重新上传插件后，如果不再出现签名错误，说明问题已解决。插件应该可以正常安装和使用。
