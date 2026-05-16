"""
闽南语TTS命令行工具
"""

import argparse
import sys
from pathlib import Path
from minnan_tts import MinNanTTS
from pronunciation_mapper import MinNanPronunciationMapper
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(
        description="闽南语语音合成系统",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  # 基本用法
  python cli.py "你好" -o output.wav
  
  # 调整语速
  python cli.py "你好" -o output.wav --speed 1.2
  
  # 调整音量和音调
  python cli.py "你好" -o output.mp3 --volume 1.5 --pitch 0.9
  
  # 使用自定义模型
  python cli.py "你好" -o output.wav --model models/minnan/best_model.pth --config models/minnan/config.json
  
  # 查看发音
  python cli.py "你好" --show-pronunciation
        """
    )
    
    parser.add_argument("text", help="要转换的文本")
    parser.add_argument("-o", "--output", help="输出文件路径 (默认: output.wav)", default="output.wav")
    parser.add_argument("--speed", type=float, default=1.0, help="语速 (0.5-2.0, 默认: 1.0)")
    parser.add_argument("--volume", type=float, default=1.0, help="音量 (0.0-2.0, 默认: 1.0)")
    parser.add_argument("--pitch", type=float, default=1.0, help="音调 (0.5-2.0, 默认: 1.0)")
    parser.add_argument("--format", choices=["wav", "mp3"], default="wav", help="输出格式 (默认: wav)")
    parser.add_argument("--model", help="模型文件路径")
    parser.add_argument("--config", help="配置文件路径")
    parser.add_argument("--show-pronunciation", action="store_true", help="显示发音信息")
    parser.add_argument("--no-gpu", action="store_true", help="不使用GPU")
    parser.add_argument("--verbose", "-v", action="store_true", help="详细输出")
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        if args.show_pronunciation:
            logger.info("显示发音信息...")
            mapper = MinNanPronunciationMapper()
            
            print(f"\n原文: {args.text}")
            print(f"POJ: {mapper.text_to_poj(args.text)}")
            
            print("\n详细发音:")
            pronunciations = mapper.text_to_pronunciation(args.text)
            for char, poj, ipa in pronunciations:
                print(f"  {char}: {poj}")
            
            return
        
        logger.info("初始化闽南语TTS系统...")
        
        tts = MinNanTTS(
            model_path=args.model,
            config_path=args.config,
            use_gpu=not args.no_gpu
        )
        
        logger.info(f"合成语音: {args.text}")
        
        output_path = tts.synthesize(
            text=args.text,
            output_path=args.output,
            speed=args.speed,
            volume=args.volume,
            pitch=args.pitch,
            output_format=args.format
        )
        
        logger.info(f"✓ 语音生成成功: {output_path}")
        
        file_size = Path(output_path).stat().st_size
        logger.info(f"  文件大小: {file_size / 1024:.2f} KB")
        
    except KeyboardInterrupt:
        logger.info("\n操作已取消")
        sys.exit(0)
    except Exception as e:
        logger.error(f"错误: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
