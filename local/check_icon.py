"""
检查图标文件是否存在且可访问
"""
import os
import sys

def check_icon():
    """检查图标文件"""
    icon_path = "_assets/icon.svg"
    
    # 检查文件是否存在
    if not os.path.exists(icon_path):
        print(f"[ERROR] 图标文件不存在: {icon_path}")
        return False
    
    # 检查文件是否可读
    try:
        with open(icon_path, "r", encoding="utf-8") as f:
            content = f.read()
            if len(content) == 0:
                print(f"[ERROR] 图标文件为空: {icon_path}")
                return False
            if "<svg" not in content:
                print(f"[WARNING] 图标文件可能不是有效的 SVG: {icon_path}")
    except Exception as e:
        print(f"[ERROR] 无法读取图标文件: {e}")
        return False
    
    # 获取绝对路径
    abs_path = os.path.abspath(icon_path)
    file_size = os.path.getsize(icon_path)
    
    print(f"[OK] 图标文件检查通过")
    print(f"  路径: {icon_path}")
    print(f"  绝对路径: {abs_path}")
    print(f"  文件大小: {file_size} 字节")
    print(f"  文件存在: {os.path.exists(icon_path)}")
    print(f"  可读: {os.access(icon_path, os.R_OK)}")
    
    return True

if __name__ == "__main__":
    success = check_icon()
    sys.exit(0 if success else 1)
