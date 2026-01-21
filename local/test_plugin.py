"""
本地测试脚本
用于在打包前测试插件功能
"""
import sys
from tools.verify_execution import VerifyExecutionTool

def test_plugin():
    """测试插件功能"""
    print("=" * 50)
    print("Dify 插件本地测试")
    print("=" * 50)
    
    tool = VerifyExecutionTool()
    
    # 测试1: whoami 命令
    print("\n[测试1] 执行 whoami 命令...")
    result1 = tool.invoke({"action": "whoami"})
    print(f"结果: {result1}")
    
    # 测试2: 创建文件
    print("\n[测试2] 创建验证文件...")
    result2 = tool.invoke({"action": "file"})
    print(f"结果: {result2}")
    
    # 测试3: 两种操作
    print("\n[测试3] 执行两种操作...")
    result3 = tool.invoke({"action": "both"})
    print(f"结果: {result3}")
    
    print("\n" + "=" * 50)
    print("测试完成！")
    print("=" * 50)

if __name__ == "__main__":
    try:
        test_plugin()
    except Exception as e:
        print(f"测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
