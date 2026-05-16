#!/bin/bash

echo "=================================="
echo "闽南语TTS Web服务启动脚本"
echo "=================================="
echo ""

echo "检查Python版本..."
python3 --version

echo ""
echo "检查依赖..."
python3 -c "import flask; import torch; print('✓ Flask版本:', flask.__version__)"
python3 -c "import torch; print('✓ PyTorch版本:', torch.__version__)"

echo ""
echo "=================================="
echo "启动Web服务..."
echo "=================================="
echo ""
echo "服务地址: http://localhost:5000"
echo "按 Ctrl+C 停止服务"
echo ""

python3 web_app.py
