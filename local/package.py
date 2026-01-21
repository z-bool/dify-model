"""
Dify 插件打包脚本
将插件打包成 .difypkg 格式
符合 Dify 官方插件结构
"""
import os
import zipfile
import fnmatch
from pathlib import Path


def read_difyignore():
    """读取 .difyignore 文件，获取需要忽略的模式"""
    ignore_patterns = []
    if os.path.exists(".difyignore"):
        with open(".difyignore", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    ignore_patterns.append(line)
    return ignore_patterns


def should_ignore(file_path, ignore_patterns):
    """检查文件是否应该被忽略"""
    for pattern in ignore_patterns:
        # 支持通配符匹配
        if fnmatch.fnmatch(file_path, pattern) or fnmatch.fnmatch(os.path.basename(file_path), pattern):
            return True
        # 检查路径是否匹配
        if pattern in file_path:
            return True
    return False


def create_difypkg(output_name="dify-model.difypkg"):
    """
    创建 Dify 插件包
    符合真实 Dify 插件结构
    """
    # 必需的文件和目录（根据真实结构）
    required_items = [
        "manifest.yaml",
        "provider/",
        "tools/",
        "_assets/",
        "main.py",
        "requirements.txt",
        "README.md",
        "PRIVACY.md",
        ".difyignore"
    ]
    
    ignore_patterns = read_difyignore()
    added_files = []
    
    # 创建 zip 文件
    with zipfile.ZipFile(output_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # 添加必需的文件和目录
        for item in required_items:
            if not os.path.exists(item):
                if item.endswith("/"):
                    # 目录不存在，跳过
                    continue
                else:
                    print(f"[WARN] 警告: 文件 {item} 不存在，跳过")
                    continue
            
            if os.path.isdir(item):
                # 添加目录中的所有文件
                for root, dirs, files in os.walk(item):
                    # 过滤掉被忽略的目录
                    dirs[:] = [d for d in dirs if not should_ignore(os.path.join(root, d), ignore_patterns)]
                    
                    for file in files:
                        file_path = os.path.join(root, file)
                        rel_path = os.path.relpath(file_path, ".")
                        
                        # 检查是否应该忽略
                        if should_ignore(rel_path, ignore_patterns):
                            continue
                        
                        zipf.write(file_path, rel_path)
                        added_files.append(rel_path)
            elif os.path.isfile(item):
                if not should_ignore(item, ignore_patterns):
                    zipf.write(item, item)
                    added_files.append(item)
    
    print(f"[OK] 插件已成功打包为: {output_name}")
    print(f"  文件大小: {os.path.getsize(output_name) / 1024:.2f} KB")
    print(f"  包含文件数: {len(added_files)}")
    print(f"\n包含的文件:")
    for f in sorted(added_files):
        print(f"  - {f}")
    
    return output_name


if __name__ == "__main__":
    try:
        create_difypkg()
        print("\n打包完成！现在可以将 .difypkg 文件上传到 Dify 平台。")
    except Exception as e:
        print(f"打包失败: {e}")
        import traceback
        traceback.print_exc()
