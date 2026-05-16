"""
闽南语TTS Web后台服务
Flask Web服务器提供语音合成API和前端页面
"""

import os
import uuid
import logging
from datetime import timedelta
from pathlib import Path
from flask import Flask, request, jsonify, render_template, send_file, Response
from flask_cors import CORS
import threading
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)

app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = timedelta(hours=1)

AUDIO_DIR = Path("generated_audio")
AUDIO_DIR.mkdir(exist_ok=True)

class TTSEngine:
    """TTS引擎管理"""
    
    def __init__(self):
        self.model = None
        self.model_loading = False
        self.model_loaded = False
    
    def load_model(self):
        """延迟加载模型"""
        if self.model_loaded or self.model_loading:
            return
        
        self.model_loading = True
        try:
            logger.info("正在加载TTS模型...")
            from minnan_tts import MinNanTTS
            self.model = MinNanTTS()
            self.model_loaded = True
            logger.info("TTS模型加载完成")
        except Exception as e:
            logger.error(f"模型加载失败: {e}")
            self.model_loading = False
    
    def synthesize(self, text, speed=1.0, volume=1.0, pitch=1.0):
        """合成语音"""
        if not self.model_loaded:
            self.load_model()
        
        if not self.model_loaded:
            raise Exception("TTS模型未成功加载")
        
        filename = f"{uuid.uuid4().hex}.mp3"
        output_path = AUDIO_DIR / filename
        
        self.model.synthesize(
            text=text,
            output_path=str(output_path),
            speed=speed,
            volume=volume,
            pitch=pitch,
            output_format="mp3"
        )
        
        return str(output_path), filename

tts_engine = TTSEngine()

def cleanup_old_files():
    """清理旧文件(保留最近的文件)"""
    try:
        files = sorted(AUDIO_DIR.glob("*.mp3"), key=lambda x: x.stat().st_mtime, reverse=True)
        for f in files[100:]:
            f.unlink(missing_ok=True)
    except Exception as e:
        logger.error(f"清理文件失败: {e}")

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/api/tts', methods=['POST'])
def tts_api():
    """
    TTS合成API
    
    请求参数(JSON):
    - text: 要合成的文本
    - speed: 语速 (0.5-2.0, 默认1.0)
    - volume: 音量 (0.0-2.0, 默认1.0)
    - pitch: 音调 (0.5-2.0, 默认1.0)
    
    返回:
    - 成功: JSON包含音频URL
    - 失败: JSON包含错误信息
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'success': False, 'error': '缺少text参数'}), 400
        
        text = data['text'].strip()
        if not text:
            return jsonify({'success': False, 'error': '文本不能为空'}), 400
        
        if len(text) > 500:
            return jsonify({'success': False, 'error': '文本长度不能超过500字符'}), 400
        
        speed = data.get('speed', 1.0)
        volume = data.get('volume', 1.0)
        pitch = data.get('pitch', 1.0)
        
        speed = max(0.5, min(2.0, float(speed)))
        volume = max(0.0, min(2.0, float(volume)))
        pitch = max(0.5, min(2.0, float(pitch)))
        
        logger.info(f"合成语音: {text[:50]}... (speed={speed}, volume={volume}, pitch={pitch})")
        
        output_path, filename = tts_engine.synthesize(text, speed, volume, pitch)
        
        audio_url = f'/audio/{filename}'
        
        threading.Thread(target=cleanup_old_files).start()
        
        return jsonify({
            'success': True,
            'audio_url': audio_url,
            'filename': filename,
            'text': text
        })
        
    except Exception as e:
        logger.error(f"TTS合成失败: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/audio/<filename>')
def serve_audio(filename):
    """提供音频文件"""
    try:
        audio_path = AUDIO_DIR / filename
        if not audio_path.exists():
            return jsonify({'error': '音频文件不存在'}), 404
        
        return send_file(
            audio_path,
            mimetype='audio/mpeg',
            as_attachment=False,
            download_name=filename
        )
    except Exception as e:
        logger.error(f"音频服务失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_audio(filename):
    """下载音频文件"""
    try:
        audio_path = AUDIO_DIR / filename
        if not audio_path.exists():
            return jsonify({'error': '音频文件不存在'}), 404
        
        download_name = f"闽南语语音_{int(time.time())}.mp3"
        
        return send_file(
            audio_path,
            mimetype='audio/mpeg',
            as_attachment=True,
            download_name=download_name
        )
    except Exception as e:
        logger.error(f"下载失败: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/pronunciation', methods=['POST'])
def pronunciation_api():
    """获取发音"""
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'success': False, 'error': '缺少text参数'}), 400
        
        text = data['text'].strip()
        if not text:
            return jsonify({'success': False, 'error': '文本不能为空'}), 400
        
        from pronunciation_mapper import MinNanPronunciationMapper
        mapper = MinNanPronunciationMapper()
        
        poj = mapper.text_to_poj(text)
        pronunciations = mapper.text_to_pronunciation(text)
        
        return jsonify({
            'success': True,
            'text': text,
            'poj': poj,
            'pronunciations': [
                {'char': p[0], 'poj': p[1], 'ipa': p[2]} 
                for p in pronunciations
            ]
        })
        
    except Exception as e:
        logger.error(f"发音查询失败: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/status')
def status_api():
    """获取服务状态"""
    return jsonify({
        'status': 'running',
        'model_loaded': tts_engine.model_loaded,
        'model_loading': tts_engine.model_loading
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

def start_server(host='0.0.0.0', port=5000, debug=False):
    """启动服务器"""
    logger.info(f"启动闽南语TTS服务器: http://{host}:{port}")
    app.run(host=host, port=port, debug=debug, threaded=True)

if __name__ == '__main__':
    import sys
    
    host = '0.0.0.0'
    port = 5000
    debug = False
    
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    if len(sys.argv) > 2:
        host = sys.argv[2]
    if '--debug' in sys.argv:
        debug = True
    
    start_server(host, port, debug)
