"""
验证 manifest.yaml 格式
"""
import yaml
import sys
from datetime import datetime

def validate_manifest():
    """验证 manifest.yaml 是否包含所有必需字段"""
    try:
        with open("manifest.yaml", "r", encoding="utf-8") as f:
            manifest = yaml.safe_load(f)
        
        required_fields = {
            "version": "版本号",
            "type": "插件类型",
            "name": "插件名称",
            "label": "标签",
            "description": "描述",
            "icon": "图标",
            "created_at": "创建时间",
            "resource": "资源",
            "meta": "元数据"
        }
        
        missing = []
        for field, desc in required_fields.items():
            if field not in manifest:
                missing.append(f"{field} ({desc})")
        
        if missing:
            print("[ERROR] 缺少必需字段:")
            for field in missing:
                print(f"  - {field}")
            return False
        
        # 检查嵌套字段
        if "label" in manifest and "en_US" not in manifest["label"]:
            print("[ERROR] label.en_US 缺失")
            return False
        
        if "description" in manifest and "en_US" not in manifest["description"]:
            print("[ERROR] description.en_US 缺失")
            return False
        
        if "resource" in manifest and "memory" not in manifest["resource"]:
            print("[ERROR] resource.memory 缺失")
            return False
        
        if "meta" in manifest:
            meta = manifest["meta"]
            meta_required = ["version", "arch", "runner"]
            for field in meta_required:
                if field not in meta:
                    print(f"[ERROR] meta.{field} 缺失")
                    return False
            
            if "runner" in meta:
                runner = meta["runner"]
                runner_required = ["language", "version", "entrypoint"]
                for field in runner_required:
                    if field not in runner:
                        print(f"[ERROR] meta.runner.{field} 缺失")
                        return False
        
        print("[OK] manifest.yaml 格式验证通过")
        print(f"\n插件信息:")
        print(f"  名称: {manifest.get('name')}")
        print(f"  版本: {manifest.get('version')}")
        print(f"  类型: {manifest.get('type')}")
        print(f"  创建时间: {manifest.get('created_at')}")
        return True
        
    except Exception as e:
        print(f"[ERROR] 验证失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = validate_manifest()
    sys.exit(0 if success else 1)
