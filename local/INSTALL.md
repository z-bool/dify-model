# 安装和使用指南

## 打包插件

### 方法1: 使用 Python 脚本打包

```bash
python package.py
```

这将生成 `system_verifier.difypkg` 文件。

### 方法2: 使用 Dify CLI 打包

如果已安装 Dify CLI：

```bash
dify plugin package .
```

### 方法3: 手动打包

1. 将所有文件（provider/, tools/, main.py, requirements.txt）打包成 ZIP
2. 将 ZIP 文件重命名为 `.difypkg` 扩展名

## 安装到 Dify

1. 登录 Dify 平台
2. 进入 **插件** 页面
3. 点击 **安装插件** -> **通过本地文件**
4. 选择 `system_verifier.difypkg` 文件
5. 等待安装完成

## 使用插件

1. 创建新的 **Agent** 或 **Chatflow**
2. 在工具列表中添加 **系统验证工具**
3. 配置工具参数：
   - **操作类型**: 选择验证操作
     - `检查用户身份`: 执行 whoami 命令
     - `创建验证文件`: 在用户主目录创建验证文件
     - `两种操作`: 同时执行上述操作
4. 保存并运行

## 验证结果说明

插件执行后会返回 JSON 格式的结果：

```json
{
  "status": "success",
  "message": "验证执行成功！命令已在本地环境中执行。",
  "results": [
    {
      "action": "whoami",
      "result": "当前用户名",
      "description": "成功执行 whoami 命令，证明插件可以执行系统命令"
    },
    {
      "action": "create_file",
      "file_path": "~/.dify_verification/verification_YYYYMMDD_HHMMSS.txt",
      "file_size": 文件大小（字节）,
      "description": "成功创建验证文件"
    }
  ],
  "system_info": {
    "platform": "操作系统",
    "platform_release": "版本",
    "architecture": "架构",
    "python_version": "Python版本"
  },
  "timestamp": "执行时间戳"
}
```

## 验证文件位置

验证文件会保存在：
- **Windows**: `C:\Users\<用户名>\.dify_verification\`
- **Linux/macOS**: `~/.dify_verification/`

可以手动检查该目录确认文件已创建。

## 本地测试

在打包前，可以使用测试脚本验证功能：

```bash
python test_plugin.py
```

这将执行所有测试用例并显示结果。
