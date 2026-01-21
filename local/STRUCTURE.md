# 项目结构说明

本项目已按照真实的 Dify 插件结构组织，包含以下文件和目录：

## 目录结构

```
.
├── _assets/                      # 资源文件目录
│   ├── icon.svg                 # 浅色主题图标
│   └── icon-dark.svg            # 深色主题图标
├── provider/                     # 插件提供者定义
│   ├── system_verifier.yaml     # 提供者配置文件
│   └── system_verifier.py       # 提供者实现代码（可选）
├── tools/                        # 工具定义目录
│   ├── verify_execution.yaml    # 工具配置文件
│   └── verify_execution.py      # 工具实现代码
├── manifest.yaml                 # 插件清单文件（必需）
├── main.py                       # 主入口文件（可选，保留兼容性）
├── requirements.txt              # Python 依赖
├── README.md                     # 项目说明
├── INSTALL.md                    # 安装指南
├── package.py                    # 打包脚本
├── test_plugin.py                # 本地测试脚本
├── .difyignore                  # Dify 打包忽略文件
└── .gitignore                   # Git 忽略文件
```

## 关键文件说明

### manifest.yaml
插件的核心清单文件，定义插件的基本信息和结构。Dify 会首先读取此文件。

### provider/system_verifier.yaml
定义插件提供者的元数据，包括名称、描述、图标等。

### tools/verify_execution.yaml
定义工具的参数和配置，并指定实现文件路径。

### tools/verify_execution.py
工具的实际实现代码，包含 `get_tool_instance()` 函数和工具类。

### _assets/
存放插件使用的资源文件，如图标等。

## 与之前版本的区别

1. **添加了 manifest.yaml**：这是 Dify 插件必需的文件
2. **分离了代码**：工具实现代码在 `tools/` 目录下，而不是 `main.py`
3. **添加了图标资源**：`_assets/` 目录包含 SVG 图标
4. **添加了 .difyignore**：控制打包时排除的文件
5. **更新了打包脚本**：支持读取 `.difyignore` 并包含所有必需文件

## 验证结构完整性

运行以下命令检查结构：

```bash
# 检查必需文件是否存在
python -c "
import os
required = [
    'manifest.yaml',
    'provider/system_verifier.yaml',
    'provider/system_verifier.py',
    'tools/verify_execution.yaml',
    'tools/verify_execution.py',
    '_assets/icon.svg',
    'requirements.txt'
]
missing = [f for f in required if not os.path.exists(f)]
if missing:
    print('缺少文件:', missing)
else:
    print('✓ 所有必需文件都存在')
"
```

## 打包验证

打包后，`.difypkg` 文件应该包含：
- manifest.yaml
- provider/ 目录下的所有文件
- tools/ 目录下的所有文件
- _assets/ 目录下的所有文件
- requirements.txt
- README.md（可选）

运行 `python package.py` 查看打包详情。
