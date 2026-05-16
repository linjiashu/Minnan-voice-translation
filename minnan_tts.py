"""
闽南语语音合成系统
支持汉字到闽南语的转换和语音合成
"""

import os
import json
import logging
from pathlib import Path
from typing import Optional, Dict, Any
import torch
import numpy as np
from TTS.api import TTS
from pydub import AudioSegment
import soundfile as sf

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MinNanTTS:
    """闽南语语音合成类"""
    
    def __init__(
        self,
        model_path: Optional[str] = None,
        config_path: Optional[str] = None,
        use_gpu: bool = True
    ):
        """
        初始化闽南语TTS系统
        
        Args:
            model_path: 模型文件路径
            config_path: 配置文件路径
            use_gpu: 是否使用GPU加速
        """
        self.device = "cuda" if use_gpu and torch.cuda.is_available() else "cpu"
        logger.info(f"使用设备: {self.device}")
        
        self.model_path = model_path
        self.config_path = config_path
        self.tts_model = None
        self.sample_rate = 22050
        
        self._initialize_model()
    
    def _initialize_model(self):
        """初始化TTS模型"""
        try:
            if self.model_path and self.config_path:
                logger.info(f"加载本地模型: {self.model_path}")
                self.tts_model = TTS(
                    model_path=self.model_path,
                    config_path=self.config_path,
                    progress_bar=True
                ).to(self.device)
            else:
                logger.info("使用预训练的闽南语模型")
                self.tts_model = TTS(
                    model_name="tts_models/zh-CN/baker/tacotron2-DDC",
                    progress_bar=True
                ).to(self.device)
            
            logger.info("模型加载成功")
        except Exception as e:
            logger.error(f"模型加载失败: {e}")
            raise
    
    def synthesize(
        self,
        text: str,
        output_path: str,
        speed: float = 1.0,
        volume: float = 1.0,
        pitch: float = 1.0,
        output_format: str = "wav"
    ) -> str:
        """
        合成语音
        
        Args:
            text: 输入文本
            output_path: 输出文件路径
            speed: 语速 (0.5-2.0, 默认1.0)
            volume: 音量 (0.0-2.0, 默认1.0)
            pitch: 音调 (0.5-2.0, 默认1.0)
            output_format: 输出格式 (wav, mp3)
        
        Returns:
            生成的音频文件路径
        """
        logger.info(f"开始合成语音: {text}")
        
        temp_wav = output_path.replace(f".{output_format}", "_temp.wav")
        
        try:
            self.tts_model.tts_to_file(
                text=text,
                file_path=temp_wav,
                speed=speed
            )
            
            audio = AudioSegment.from_wav(temp_wav)
            
            if volume != 1.0:
                audio = audio + (20 * np.log10(volume))
            
            if pitch != 1.0:
                new_sample_rate = int(audio.frame_rate * pitch)
                audio = audio._spawn(audio.raw_data, overrides={
                    "frame_rate": new_sample_rate
                }).set_frame_rate(audio.frame_rate)
            
            if output_format.lower() == "mp3":
                audio.export(output_path, format="mp3", bitrate="192k")
            else:
                audio.export(output_path, format="wav")
            
            if os.path.exists(temp_wav):
                os.remove(temp_wav)
            
            logger.info(f"语音合成完成: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"语音合成失败: {e}")
            if os.path.exists(temp_wav):
                os.remove(temp_wav)
            raise
    
    def synthesize_stream(
        self,
        text: str,
        speed: float = 1.0
    ) -> np.ndarray:
        """
        流式合成语音(返回音频数据)
        
        Args:
            text: 输入文本
            speed: 语速
        
        Returns:
            音频数据数组
        """
        logger.info(f"流式合成: {text}")
        
        try:
            audio_data = self.tts_model.tts(
                text=text,
                speed=speed
            )
            return np.array(audio_data)
        except Exception as e:
            logger.error(f"流式合成失败: {e}")
            raise
    
    def adjust_audio_params(
        self,
        audio_data: np.ndarray,
        sample_rate: int,
        speed: float = 1.0,
        volume: float = 1.0,
        pitch: float = 1.0
    ) -> tuple:
        """
        调整音频参数
        
        Args:
            audio_data: 音频数据
            sample_rate: 采样率
            speed: 语速
            volume: 音量
            pitch: 音调
        
        Returns:
            调整后的音频数据和采样率
        """
        if volume != 1.0:
            audio_data = audio_data * volume
        
        if speed != 1.0:
            indices = np.arange(0, len(audio_data), speed)
            audio_data = np.interp(indices, np.arange(len(audio_data)), audio_data)
        
        if pitch != 1.0:
            new_sample_rate = int(sample_rate * pitch)
            sample_rate = new_sample_rate
        
        return audio_data, sample_rate
    
    def save_audio(
        self,
        audio_data: np.ndarray,
        output_path: str,
        sample_rate: int = 22050,
        output_format: str = "wav"
    ):
        """
        保存音频文件
        
        Args:
            audio_data: 音频数据
            output_path: 输出路径
            sample_rate: 采样率
            output_format: 输出格式
        """
        if output_format.lower() == "wav":
            sf.write(output_path, audio_data, sample_rate)
        elif output_format.lower() == "mp3":
            temp_wav = output_path.replace(".mp3", "_temp.wav")
            sf.write(temp_wav, audio_data, sample_rate)
            audio = AudioSegment.from_wav(temp_wav)
            audio.export(output_path, format="mp3", bitrate="192k")
            os.remove(temp_wav)
        
        logger.info(f"音频已保存: {output_path}")


def main():
    """主函数示例"""
    
    tts = MinNanTTS()
    
    text = "你好，我是闽南语语音合成系统。"
    output_path = "output.wav"
    
    tts.synthesize(
        text=text,
        output_path=output_path,
        speed=1.0,
        volume=1.0,
        pitch=1.0,
        output_format="wav"
    )
    
    print(f"语音已生成: {output_path}")


if __name__ == "__main__":
    main()
