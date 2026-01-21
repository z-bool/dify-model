"""
Provider implementation for System Verifier plugin
"""
from typing import Any, Dict

# Provider 通常不需要太多逻辑，主要是配置
# 实际工具实现在 tools 目录下

def get_provider_config() -> Dict[str, Any]:
    """获取提供者配置"""
    return {
        "name": "system_verifier",
        "version": "1.0.0"
    }
