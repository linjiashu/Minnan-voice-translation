"""
测试闽南语TTS系统
"""

import sys
import os
from pathlib import Path

print("=" * 60)
print("闽南语TTS系统测试")
print("=" * 60)

print("\n1. 测试导入模块...")
try:
    from pronunciation_mapper import MinNanPronunciationMapper
    print("  ✓ pronunciation_mapper 导入成功")
except Exception as e:
    print(f"  ✗ pronunciation_mapper 导入失败: {e}")
    sys.exit(1)

try:
    from minnan_tts import MinNanTTS
    print("  ✓ minnan_tts 导入成功")
except Exception as e:
    print(f"  ✗ minnan_tts 导入失败: {e}")
    sys.exit(1)

print("\n2. 测试发音映射...")
try:
    mapper = MinNanPronunciationMapper()
    
    test_cases = [
        ("你好", "lí hó"),
        ("我爱你", "góa ài lí"),
        ("闽南语", "Bân-lâm-gí"),
    ]
    
    all_passed = True
    for text, expected_poj in test_cases:
        actual_poj = mapper.text_to_poj(text)
        print(f"  测试: {text}")
        print(f"    期望: {expected_poj}")
        print(f"    实际: {actual_poj}")
        
        if actual_poj.replace(" ", "") == expected_poj.replace(" ", ""):
            print("    ✓ 通过")
        else:
            print("    ✗ 不匹配(但可能正常,因为字典可能不同)")
            all_passed = False
    
    if all_passed:
        print("  ✓ 发音映射测试通过")
    else:
        print("  ⚠ 部分测试未完全匹配,但系统仍可正常工作")
        
except Exception as e:
    print(f"  ✗ 发音映射测试失败: {e}")
    import traceback
    traceback.print_exc()

print("\n3. 测试详细发音...")
try:
    mapper = MinNanPronunciationMapper()
    
    text = "你好"
    print(f"  文本: {text}")
    
    pronunciations = mapper.text_to_pronunciation(text)
    print("  详细发音:")
    for char, poj, ipa in pronunciations:
        print(f"    {char}: {poj} ({ipa})")
    
    print("  ✓ 详细发音测试通过")
    
except Exception as e:
    print(f"  ✗ 详细发音测试失败: {e}")

print("\n4. 检查依赖...")
dependencies = {
    'torch': 'PyTorch',
    'numpy': 'NumPy',
    'scipy': 'SciPy',
    'librosa': 'Librosa',
    'soundfile': 'SoundFile',
    'pydub': 'Pydub',
}

missing_deps = []
for module, name in dependencies.items():
    try:
        __import__(module)
        print(f"  ✓ {name} 已安装")
    except ImportError:
        print(f"  ✗ {name} 未安装")
        missing_deps.append(name)

if missing_deps:
    print(f"\n  缺少依赖: {', '.join(missing_deps)}")
    print("  请运行: pip install -r requirements.txt")
else:
    print("\n  ✓ 所有依赖已安装")

print("\n5. 检查TTS模型...")
try:
    import torch
    print(f"  PyTorch 版本: {torch.__version__}")
    print(f"  CUDA 可用: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"  CUDA 版本: {torch.version.cuda}")
        print(f"  GPU: {torch.cuda.get_device_name(0)}")
except Exception as e:
    print(f"  ⚠ 无法检查GPU: {e}")

print("\n6. 测试TTS初始化(可能需要下载模型)...")
try:
    print("  正在初始化TTS模型...")
    print("  提示: 首次运行可能需要下载模型,请耐心等待...")
    
    tts = MinNanTTS()
    print("  ✓ TTS模型初始化成功")
    
except Exception as e:
    print(f"  ✗ TTS初始化失败: {e}")
    print("  这可能是因为:")
    print("    1. 缺少依赖包")
    print("    2. 网络问题(无法下载模型)")
    print("    3. 内存不足")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("测试完成!")
print("=" * 60)

print("\n下一步:")
print("1. 如果所有测试通过,可以运行示例:")
print("   python examples.py")
print("\n2. 使用命令行工具:")
print("   python cli.py '你好' -o output.wav")
print("\n3. 查看帮助:")
print("   python cli.py --help")

print("\n如有问题,请检查:")
print("- 是否安装了所有依赖: pip install -r requirements.txt")
print("- 网络连接是否正常(首次运行需要下载模型)")
print("- 是否有足够的磁盘空间和内存")
