"""
测试打包结构，确保所有必需文件都存在
"""
import os

def check_structure():
    """检查项目结构"""
    required = {
        "manifest.yaml": "插件清单文件",
        "_assets/icon.svg": "图标文件",
        "provider/system_verifier.yaml": "提供者配置",
        "tools/verify_execution.yaml": "工具配置",
        "tools/verify_execution.py": "工具实现",
        "main.py": "主入口文件",
        "requirements.txt": "依赖文件"
    }
    
    missing = []
    for path, desc in required.items():
        if not os.path.exists(path):
            missing.append(f"{path} ({desc})")
            print(f"[ERROR] 缺少: {path} - {desc}")
        else:
            print(f"[OK] 存在: {path}")
    
    if missing:
        print(f"\n缺少 {len(missing)} 个必需文件")
        return False
    else:
        print(f"\n所有必需文件都存在！")
        return True

if __name__ == "__main__":
    check_structure()
