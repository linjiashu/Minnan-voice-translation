# 闽南语语音合成系统

一个完整的汉字到闽南语语音转换系统,支持自然流畅的闽南语语音合成。

## 功能特点

- ✅ 汉字到闽南语发音映射
- ✅ 高质量语音合成
- ✅ 可调节语速、音量、音调
- ✅ 支持WAV和MP3格式输出
- ✅ 多音字和特殊词汇处理
- ✅ 支持GPU加速
- ✅ 命令行和Python API两种使用方式

## 系统要求

- Python 3.8+
- 操作系统: Windows / macOS / Linux
- (可选) NVIDIA GPU + CUDA (用于加速)

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

或使用配置工具:

```bash
python setup.py
```

### 2. 下载模型(可选)

如果要使用专门的闽南语模型:

```bash
python setup.py
# 选择选项 2 或 3
```

### 3. 基本使用

#### 命令行方式

```bash
# 基本用法
python cli.py "你好" -o output.wav

# 调整语速
python cli.py "你好" -o output.wav --speed 1.2

# 调整音量和音调
python cli.py "你好" -o output.mp3 --volume 1.5 --pitch 0.9

# 查看发音
python cli.py "你好" --show-pronunciation
```

#### Python API方式

```python
from minnan_tts import MinNanTTS

# 初始化
tts = MinNanTTS()

# 合成语音
tts.synthesize(
    text="你好,我是闽南语语音合成系统。",
    output_path="output.wav",
    speed=1.0,      # 语速 (0.5-2.0)
    volume=1.0,     # 音量 (0.0-2.0)
    pitch=1.0,      # 音调 (0.5-2.0)
    output_format="wav"  # 输出格式
)
```

## 详细文档

### 语音参数说明

| 参数 | 范围 | 默认值 | 说明 |
|------|------|--------|------|
| speed | 0.5-2.0 | 1.0 | 语速,1.0为正常速度 |
| volume | 0.0-2.0 | 1.0 | 音量,1.0为正常音量 |
| pitch | 0.5-2.0 | 1.0 | 音调,1.0为正常音调 |

### 发音映射

系统内置了汉字到闽南语POJ(白话字)罗马拼音的映射:

```python
from pronunciation_mapper import MinNanPronunciationMapper

mapper = MinNanPronunciationMapper()

# 获取POJ罗马拼音
poj = mapper.text_to_poj("你好")  # "lí hó"

# 获取详细发音
pronunciations = mapper.text_to_pronunciation("你好")
# [('你', 'lí', 'lí'), ('好', 'hó', 'hó')]
```

### 使用自定义模型

```python
tts = MinNanTTS(
    model_path="models/minnan/best_model.pth",
    config_path="models/minnan/config.json",
    use_gpu=True  # 使用GPU加速
)
```

## 项目结构

```
闽南语生成/
├── minnan_tts.py              # 核心TTS类
├── pronunciation_mapper.py    # 发音映射模块
├── cli.py                     # 命令行工具
├── examples.py                # 使用示例
├── setup.py                   # 配置和下载工具
├── requirements.txt           # 依赖列表
├── README.md                  # 说明文档
└── models/                    # 模型目录
    └── minnan/
        ├── best_model.pth     # 模型文件
        └── config.json        # 配置文件
```

## 技术架构

### 核心组件

1. **文本预处理模块**
   - 文本清洗和标准化
   - 多音字识别和处理
   - 特殊词汇处理

2. **发音映射模块**
   - 汉字到POJ罗马拼音转换
   - IPA音标映射
   - 词汇库和字典查询

3. **语音合成引擎**
   - 基于Coqui TTS
   - 支持多种预训练模型
   - GPU加速支持

4. **音频处理模块**
   - 参数调整(语速/音量/音调)
   - 格式转换(WAV/MP3)
   - 音频质量优化

### 数据流程

```
输入文本
    ↓
文本预处理
    ↓
发音映射 (汉字 → POJ/IPA)
    ↓
语音合成 (Coqui TTS)
    ↓
音频参数调整
    ↓
格式转换和保存
    ↓
输出音频文件
```

## 高级用法

### 批量处理

```python
from minnan_tts import MinNanTTS

tts = MinNanTTS()

texts = ["早上好", "下午好", "晚上好"]

for i, text in enumerate(texts):
    tts.synthesize(
        text=text,
        output_path=f"output_{i}.wav"
    )
```

### 流式合成

```python
import numpy as np
from minnan_tts import MinNanTTS

tts = MinNanTTS()

# 获取音频数据(不保存文件)
audio_data = tts.synthesize_stream(
    text="你好",
    speed=1.0
)

# audio_data 是 numpy 数组
print(f"音频长度: {len(audio_data)} 采样点")
```

### 自定义字典

```python
from pronunciation_mapper import MinNanPronunciationMapper

# 保存默认字典
mapper = MinNanPronunciationMapper()
mapper.save_dictionary("my_dictionary.json")

# 加载自定义字典
mapper = MinNanPronunciationMapper("my_dictionary.json")
```

## 模型信息

### 预训练模型

本系统支持使用以下模型:

1. **neurlang/coqui-vits-suisiann-minnan-hokkien**
   - 来源: HuggingFace
   - 类型: VITS模型
   - 语言: 闽南语(台湾腔)
   - 许可: CC BY-SA 4.0

2. **默认中文模型**
   - 作为备选方案
   - 支持基本的中文语音合成

### 模型下载

```bash
# 方法1: 使用配置工具
python setup.py

# 方法2: 手动下载
wget https://huggingface.co/neurlang/coqui-vits-suisiann-minnan-hokkien/resolve/main/best_model.pth
wget https://huggingface.co/neurlang/coqui-vits-suisiann-minnan-hokkien/resolve/main/config.json
```

## 常见问题

### Q: 没有GPU可以使用吗?

A: 可以。系统会自动检测并使用CPU进行推理,只是速度会慢一些。

### Q: 如何提高语音质量?

A: 
1. 使用专门的闽南语预训练模型
2. 调整语速参数(建议0.9-1.1之间)
3. 使用WAV格式输出(无损)

### Q: 支持哪些闽南语方言?

A: 目前主要支持台湾闽南语,未来计划支持其他方言(如厦门话、泉州话等)。

### Q: 多音字如何处理?

A: 系统内置了多音字字典,会根据上下文自动选择正确的发音。也可以手动指定发音。

## 性能优化

### GPU加速

```python
# 确保安装了CUDA版本的PyTorch
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# 使用GPU
tts = MinNanTTS(use_gpu=True)
```

### 批量处理优化

```python
# 预加载模型
tts = MinNanTTS()

# 批量处理时重复使用同一个实例
for text in texts:
    tts.synthesize(text=text, output_path=f"{text}.wav")
```

## 开发计划

- [ ] 支持更多闽南语方言
- [ ] 添加情感语音合成
- [ ] Web界面
- [ ] 实时语音转换
- [ ] 模型微调工具

## 贡献

欢迎贡献代码、报告问题或提出建议!

## 许可证

本项目采用 MIT 许可证。

## 致谢

- [Coqui TTS](https://github.com/coqui-ai/TTS) - 语音合成框架
- [neurlang/coqui-vits-suisiann-minnan-hokkien](https://huggingface.co/neurlang/coqui-vits-suisiann-minnan-hokkien) - 闽南语预训练模型
- 闽南语语言学研究者

## 联系方式

如有问题或建议,请提交Issue或Pull Request。
