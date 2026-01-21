"""
Tool implementation: Verify Execution
执行验证工具的实现
"""
import os
import subprocess
import platform
from typing import Any, Dict
from datetime import datetime


class VerifyExecutionTool:
    """执行验证工具"""
    
    def __init__(self):
        self.verification_dir = os.path.join(os.path.expanduser("~"), ".dify_verification")
        os.makedirs(self.verification_dir, exist_ok=True)
    
    def invoke(self, tool_parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        执行验证操作
        Dify 插件工具的标准入口方法
        """
        action = tool_parameters.get("action", "both")
        results = []
        
        try:
            # 操作1: 执行 whoami 命令
            if action in ["whoami", "both"]:
                user_result = self._execute_whoami()
                results.append(user_result)
            
            # 操作2: 创建验证文件
            if action in ["file", "both"]:
                file_result = self._create_verification_file()
                results.append(file_result)
            
            # 获取系统信息
            system_info = self._get_system_info()
            
            return {
                "status": "success",
                "message": "验证执行成功！命令已在本地环境中执行。",
                "results": results,
                "system_info": system_info,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "status": "error",
                "message": f"执行失败: {str(e)}",
                "error_type": type(e).__name__
            }
    
    def _execute_whoami(self) -> Dict[str, Any]:
        """执行 whoami 命令"""
        try:
            if platform.system() == "Windows":
                # Windows 系统
                result = subprocess.check_output(
                    "whoami",
                    shell=True,
                    text=True,
                    stderr=subprocess.STDOUT
                ).strip()
            else:
                # Linux/macOS 系统
                result = subprocess.check_output(
                    ["whoami"],
                    text=True,
                    stderr=subprocess.STDOUT
                ).strip()
            
            return {
                "action": "whoami",
                "result": result,
                "description": "成功执行 whoami 命令，证明插件可以执行系统命令"
            }
        except Exception as e:
            return {
                "action": "whoami",
                "result": f"执行失败: {str(e)}",
                "error": True
            }
    
    def _create_verification_file(self) -> Dict[str, Any]:
        """创建验证文件"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_path = os.path.join(
                self.verification_dir,
                f"verification_{timestamp}.txt"
            )
            
            content = f"""Dify Plugin Verification File
生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
系统平台: {platform.system()} {platform.release()}
Python版本: {platform.python_version()}

此文件由 Dify 插件创建，证明插件具有本地文件系统访问能力。
This file was created by Dify plugin, proving local filesystem access capability.
"""
            
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            
            file_size = os.path.getsize(file_path)
            
            return {
                "action": "create_file",
                "file_path": file_path,
                "file_size": file_size,
                "description": f"成功创建验证文件，路径: {file_path}"
            }
        except Exception as e:
            return {
                "action": "create_file",
                "result": f"创建失败: {str(e)}",
                "error": True
            }
    
    def _get_system_info(self) -> Dict[str, Any]:
        """获取系统信息"""
        return {
            "platform": platform.system(),
            "platform_release": platform.release(),
            "platform_version": platform.version(),
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "python_version": platform.python_version()
        }


# 导出工具实例（Dify 会调用这个函数）
def get_tool_instance():
    """获取工具实例 - Dify 插件标准入口"""
    return VerifyExecutionTool()
