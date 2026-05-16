"""
快速开始脚本 - 简单演示闽南语TTS功能
"""

print("=" * 60)
print("闽南语TTS快速开始")
print("=" * 60)

print("\n步骤1: 测试发音映射功能...")
from pronunciation_mapper import MinNanPronunciationMapper

mapper = MinNanPronunciationMapper()

test_texts = [
    "你好",
    "我爱你",
    "闽南语",
    "今天天气很好"
]

print("\n测试文本到闽南语POJ转换:")
for text in test_texts:
    poj = mapper.text_to_poj(text)
    print(f"  {text} → {poj}")

print("\n步骤2: 检查系统环境...")
import sys
print(f"Python版本: {sys.version}")

try:
    import torch
    print(f"PyTorch版本: {torch.__version__}")
    print(f"CUDA可用: {torch.cuda.is_available()}")
except ImportError:
    print("⚠ PyTorch未安装,请运行: pip install -r requirements.txt")

print("\n步骤3: 准备使用TTS...")
print("\n要使用完整的TTS功能,请:")
print("1. 安装依赖:")
print("   pip install -r requirements.txt")
print("\n2. 运行测试:")
print("   python test_system.py")
print("\n3. 使用命令行工具:")
print("   python cli.py '你好' -o output.wav")
print("\n4. 运行示例:")
print("   python examples.py")

print("\n" + "=" * 60)
print("快速开始完成!")
print("=" * 60)
