"""
下载和配置闽南语TTS模型
"""

import os
import sys
import subprocess
from pathlib import Path
import requests
from tqdm import tqdm


def download_file(url: str, output_path: str):
    """
    下载文件
    
    Args:
        url: 下载链接
        output_path: 输出路径
    """
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'wb') as f:
        with tqdm(total=total_size, unit='B', unit_scale=True, desc=output_path) as pbar:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    pbar.update(len(chunk))


def download_minnan_model():
    """下载闽南语TTS模型"""
    
    print("=" * 60)
    print("闽南语TTS模型下载工具")
    print("=" * 60)
    
    model_dir = Path("models/minnan")
    model_dir.mkdir(parents=True, exist_ok=True)
    
    model_url = "https://huggingface.co/neurlang/coqui-vits-suisiann-minnan-hokkien/resolve/main/best_model.pth"
    config_url = "https://huggingface.co/neurlang/coqui-vits-suisiann-minnan-hokkien/resolve/main/config.json"
    
    model_path = model_dir / "best_model.pth"
    config_path = model_dir / "config.json"
    
    print("\n1. 下载模型文件...")
    if not model_path.exists():
        print(f"下载模型到: {model_path}")
        download_file(model_url, str(model_path))
    else:
        print(f"模型已存在: {model_path}")
    
    print("\n2. 下载配置文件...")
    if not config_path.exists():
        print(f"下载配置到: {config_path}")
        download_file(config_url, str(config_path))
    else:
        print(f"配置已存在: {config_path}")
    
    print("\n" + "=" * 60)
    print("下载完成!")
    print(f"模型路径: {model_path}")
    print(f"配置路径: {config_path}")
    print("=" * 60)
    
    return str(model_path), str(config_path)


def install_dependencies():
    """安装依赖"""
    
    print("\n安装依赖包...")
    
    requirements = [
        "coqui-tts==0.24.2",
        "torch>=2.0.0",
        "torchaudio>=2.0.0",
        "numpy>=1.24.0",
        "scipy>=1.10.0",
        "librosa>=0.10.0",
        "soundfile>=0.12.0",
        "pydub>=0.25.0",
        "requests>=2.31.0",
        "tqdm>=4.65.0"
    ]
    
    for package in requirements:
        print(f"安装 {package}...")
        subprocess.run([sys.executable, "-m", "pip", "install", package], check=True)
    
    print("\n依赖安装完成!")


def check_environment():
    """检查环境"""
    
    print("\n检查环境...")
    
    try:
        import torch
        print(f"✓ PyTorch 版本: {torch.__version__}")
        print(f"  CUDA 可用: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"  CUDA 版本: {torch.version.cuda}")
            print(f"  GPU 数量: {torch.cuda.device_count()}")
    except ImportError:
        print("✗ PyTorch 未安装")
    
    try:
        import TTS
        print(f"✓ Coqui TTS 已安装")
    except ImportError:
        print("✗ Coqui TTS 未安装")
    
    try:
        import numpy
        print(f"✓ NumPy 版本: {numpy.__version__}")
    except ImportError:
        print("✗ NumPy 未安装")


def main():
    """主函数"""
    
    print("\n" + "=" * 60)
    print("闽南语TTS系统配置工具")
    print("=" * 60)
    
    check_environment()
    
    choice = input("\n请选择操作:\n1. 安装依赖\n2. 下载模型\n3. 全部执行\n请输入选项(1/2/3): ").strip()
    
    if choice == "1":
        install_dependencies()
    elif choice == "2":
        download_minnan_model()
    elif choice == "3":
        install_dependencies()
        download_minnan_model()
    else:
        print("无效选项")
        return
    
    print("\n配置完成! 现在可以使用闽南语TTS系统了。")


if __name__ == "__main__":
    main()
