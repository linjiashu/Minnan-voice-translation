"""
闽南语TTS使用示例
"""

from minnan_tts import MinNanTTS
from pronunciation_mapper import MinNanPronunciationMapper
import logging

logging.basicConfig(level=logging.INFO)


def example_basic_usage():
    """基本使用示例"""
    print("\n" + "=" * 60)
    print("示例1: 基本使用")
    print("=" * 60)
    
    tts = MinNanTTS()
    
    text = "你好，我是闽南语语音合成系统。"
    output_path = "example_basic.wav"
    
    tts.synthesize(
        text=text,
        output_path=output_path,
        speed=1.0,
        volume=1.0,
        pitch=1.0,
        output_format="wav"
    )
    
    print(f"✓ 语音已生成: {output_path}")


def example_adjust_parameters():
    """调整参数示例"""
    print("\n" + "=" * 60)
    print("示例2: 调整语音参数")
    print("=" * 60)
    
    tts = MinNanTTS()
    
    text = "这是调整参数后的语音。"
    
    print("生成不同语速的语音...")
    for speed in [0.8, 1.0, 1.2]:
        output_path = f"example_speed_{speed}.wav"
        tts.synthesize(
            text=text,
            output_path=output_path,
            speed=speed
        )
        print(f"  ✓ 语速 {speed}: {output_path}")
    
    print("\n生成不同音量的语音...")
    for volume in [0.5, 1.0, 1.5]:
        output_path = f"example_volume_{volume}.wav"
        tts.synthesize(
            text=text,
            output_path=output_path,
            volume=volume
        )
        print(f"  ✓ 音量 {volume}: {output_path}")


def example_different_formats():
    """不同格式输出示例"""
    print("\n" + "=" * 60)
    print("示例3: 不同音频格式")
    print("=" * 60)
    
    tts = MinNanTTS()
    
    text = "支持WAV和MP3格式输出。"
    
    for format in ["wav", "mp3"]:
        output_path = f"example_output.{format}"
        tts.synthesize(
            text=text,
            output_path=output_path,
            output_format=format
        )
        print(f"  ✓ {format.upper()} 格式: {output_path}")


def example_pronunciation_mapping():
    """发音映射示例"""
    print("\n" + "=" * 60)
    print("示例4: 发音映射")
    print("=" * 60)
    
    mapper = MinNanPronunciationMapper()
    
    texts = [
        "你好",
        "我爱你",
        "闽南语语音合成",
        "今天天气很好"
    ]
    
    for text in texts:
        print(f"\n原文: {text}")
        poj = mapper.text_to_poj(text)
        print(f"POJ: {poj}")
        
        print("详细发音:")
        pronunciations = mapper.text_to_pronunciation(text)
        for char, poj, ipa in pronunciations:
            print(f"  {char}: {poj}")


def example_batch_processing():
    """批量处理示例"""
    print("\n" + "=" * 60)
    print("示例5: 批量处理")
    print("=" * 60)
    
    tts = MinNanTTS()
    
    texts = [
        "早上好",
        "下午好",
        "晚上好",
        "晚安"
    ]
    
    for i, text in enumerate(texts, 1):
        output_path = f"example_batch_{i}.wav"
        tts.synthesize(
            text=text,
            output_path=output_path
        )
        print(f"  ✓ {text}: {output_path}")


def example_custom_model():
    """使用自定义模型示例"""
    print("\n" + "=" * 60)
    print("示例6: 使用自定义模型")
    print("=" * 60)
    
    model_path = "models/minnan/best_model.pth"
    config_path = "models/minnan/config.json"
    
    print(f"模型路径: {model_path}")
    print(f"配置路径: {config_path}")
    
    print("\n提示: 请先运行 setup.py 下载模型")
    print("  python setup.py")
    
    try:
        tts = MinNanTTS(
            model_path=model_path,
            config_path=config_path
        )
        
        text = "使用自定义闽南语模型。"
        output_path = "example_custom_model.wav"
        
        tts.synthesize(
            text=text,
            output_path=output_path
        )
        
        print(f"✓ 语音已生成: {output_path}")
        
    except Exception as e:
        print(f"✗ 错误: {e}")
        print("请确保已下载模型文件")


def main():
    """运行所有示例"""
    print("\n" + "=" * 60)
    print("闽南语TTS系统使用示例")
    print("=" * 60)
    
    examples = [
        ("基本使用", example_basic_usage),
        ("调整参数", example_adjust_parameters),
        ("不同格式", example_different_formats),
        ("发音映射", example_pronunciation_mapping),
        ("批量处理", example_batch_processing),
        ("自定义模型", example_custom_model),
    ]
    
    print("\n可用示例:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")
    
    choice = input("\n请选择要运行的示例(1-6, 或 'all' 运行全部): ").strip()
    
    if choice.lower() == 'all':
        for name, func in examples:
            try:
                func()
            except Exception as e:
                print(f"✗ {name} 失败: {e}")
    else:
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(examples):
                name, func = examples[idx]
                func()
            else:
                print("无效选择")
        except ValueError:
            print("无效输入")


if __name__ == "__main__":
    main()
