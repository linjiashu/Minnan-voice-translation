"""
汉字到闽南语发音映射模块
处理汉字到闽南语罗马拼音和IPA音标的转换
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import logging

logger = logging.getLogger(__name__)


class MinNanPronunciationMapper:
    """闽南语发音映射器"""
    
    def __init__(self, dictionary_path: Optional[str] = None):
        """
        初始化发音映射器
        
        Args:
            dictionary_path: 闽南语字典文件路径
        """
        self.dictionary_path = dictionary_path
        self.char_to_poj = {}
        self.char_to_ipa = {}
        self.word_to_poj = {}
        self.polyphonic_chars = {}
        
        self._load_dictionary()
        self._build_default_dictionary()
    
    def _load_dictionary(self):
        """加载闽南语字典"""
        if self.dictionary_path and Path(self.dictionary_path).exists():
            try:
                with open(self.dictionary_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.char_to_poj = data.get('char_to_poj', {})
                    self.char_to_ipa = data.get('char_to_ipa', {})
                    self.word_to_poj = data.get('word_to_poj', {})
                    self.polyphonic_chars = data.get('polyphonic_chars', {})
                logger.info(f"字典加载成功: {self.dictionary_path}")
            except Exception as e:
                logger.warning(f"字典加载失败: {e}, 使用默认字典")
    
    def _build_default_dictionary(self):
        """构建默认的闽南语字典"""
        
        if not self.char_to_poj:
            self.char_to_poj = {
                "你": "lí",
                "好": "hó",
                "我": "góa",
                "是": "sī",
                "的": "ê",
                "了": "liáu",
                "不": "m̄",
                "在": "tī",
                "有": "ū",
                "人": "lâng",
                "这": "chit",
                "那": "hit",
                "他": "i",
                "她": "i",
                "它": "i",
                "们": "--a",
                "说": "kóng",
                "会": "ē",
                "对": "tùi",
                "就": "chiū",
                "也": "iā",
                "都": "lóng",
                "能": "ē-tàng",
                "要": "ài",
                "去": "khì",
                "来": "lâi",
                "看": "khòaⁿ",
                "听": "thiaⁿ",
                "做": "chò",
                "想": "siūⁿ",
                "给": "hō͘",
                "从": "ùi",
                "时": "sî",
                "候": "āu",
                "天": "thian",
                "地": "tē",
                "大": "tōa",
                "小": "sè",
                "多": "chē",
                "少": "chió",
                "上": "téng",
                "下": "ē",
                "中": "tiong",
                "年": "nî",
                "月": "go̍eh",
                "日": "ji̍t",
                "时": "sî",
                "分": "hun",
                "秒": "bió",
                "今": "kin",
                "明": "bêng",
                "昨": "cha̍h",
                "早": "chá",
                "晚": "ám",
                "饭": "pn̄g",
                "菜": "chhài",
                "水": "chúi",
                "火": "hé",
                "山": "soaⁿ",
                "河": "hô",
                "海": "hái",
                "路": "lō͘",
                "车": "chhia",
                "船": "chûn",
                "飞": "poe",
                "机": "ki",
                "学": "ha̍k",
                "校": "hāu",
                "书": "chheh",
                "本": "pún",
                "笔": "pit",
                "纸": "chóa",
                "字": "jī",
                "话": "ōe",
                "语": "gí",
                "音": "im",
                "声": "siaⁿ",
                "歌": "koa",
                "曲": "khuk",
                "心": "sim",
                "情": "chêng",
                "爱": "ài",
                "恨": "hūn",
                "喜": "hí",
                "怒": "nō͘",
                "哀": "ai",
                "乐": "lo̍k",
                "快": "khoài",
                "慢": "bān",
                "高": "ko",
                "低": "kē",
                "长": "tn̂g",
                "短": "té",
                "宽": "khoan",
                "窄": "e̍h",
                "深": "chhim",
                "浅": "chhián",
                "厚": "kāu",
                "薄": "po̍h",
                "重": "tāng",
                "轻": "khin",
                "硬": "ngē",
                "软": "nńg",
                "冷": "léng",
                "热": "joa̍h",
                "甜": "tin",
                "苦": "khó͘",
                "酸": "sng",
                "辣": "loa̍h",
                "咸": "kiâm",
                "淡": "tāⁿ",
            }
        
        if not self.word_to_poj:
            self.word_to_poj = {
                "你好": "lí hó",
                "谢谢": "to-siā",
                "对不起": "tùi-put-khí",
                "没关系": "bô-koan-hē",
                "再见": "chài-kiàn",
                "早安": "chá-an",
                "晚安": "ám-an",
                "请问": "chhiáⁿ-mn̄g",
                "不好意思": "put-hó-ì-sù",
                "我爱你": "góa ài lí",
                "早上好": "chá-sî hó",
                "下午好": "ē-po͘ hó",
                "晚上好": "àm-sî hó",
                "闽南语": "Bân-lâm-gí",
                "台湾": "Tâi-oân",
                "厦门": "Ē-mn̂g",
                "泉州": "Chôan-chiu",
                "漳州": "Chiang-chiu",
                "金门": "Kim-mn̂g",
                "吃饭": "chia̍h-pn̄g",
                "喝水": "lim-chúi",
                "睡觉": "khùn",
                "起床": "khí-chhn̂g",
                "工作": "kang-chok",
                "学习": "ha̍k-si̍p",
                "朋友": "pêng-iú",
                "家人": "ka-lâng",
                "老师": "lāu-su",
                "学生": "ha̍k-seng",
            }
        
        if not self.polyphonic_chars:
            self.polyphonic_chars = {
                "的": ["ê", "tek"],
                "了": ["liáu", "liō͘"],
                "不": ["m̄", "put"],
                "会": ["ē", "hōe"],
                "要": ["ài", "iàu"],
                "去": ["khì", "khù"],
                "来": ["lâi", "lâi"],
                "看": ["khòaⁿ", "khàn"],
                "大": ["tōa", "tāi"],
                "小": ["sè", "sió"],
                "上": ["téng", "siōng"],
                "下": ["ē", "hā"],
                "中": ["tiong", "tiong"],
                "好": ["hó", "hòⁿ"],
            }
    
    def char_to_pronunciation(
        self,
        char: str,
        context: Optional[str] = None
    ) -> Tuple[str, str]:
        """
        将单个汉字转换为闽南语发音
        
        Args:
            char: 汉字
            context: 上下文(用于多音字判断)
        
        Returns:
            (POJ罗马拼音, IPA音标)
        """
        poj = self.char_to_poj.get(char, char)
        ipa = self.char_to_ipa.get(char, poj)
        
        if char in self.polyphonic_chars and context:
            poj = self._disambiguate_polyphonic(char, context)
        
        return poj, ipa
    
    def text_to_pronunciation(self, text: str) -> List[Tuple[str, str, str]]:
        """
        将文本转换为发音序列
        
        Args:
            text: 输入文本
        
        Returns:
            [(汉字, POJ, IPA), ...]
        """
        result = []
        
        for word, poj in self.word_to_poj.items():
            if word in text:
                text = text.replace(word, f" {word} ")
        
        chars = list(text)
        
        i = 0
        while i < len(chars):
            char = chars[i]
            
            if char.isspace():
                i += 1
                continue
            
            if i + 1 < len(chars):
                two_char_word = char + chars[i + 1]
                if two_char_word in self.word_to_poj:
                    poj = self.word_to_poj[two_char_word]
                    ipa = poj
                    result.append((two_char_word, poj, ipa))
                    i += 2
                    continue
            
            poj, ipa = self.char_to_pronunciation(char, text)
            result.append((char, poj, ipa))
            i += 1
        
        return result
    
    def _disambiguate_polyphonic(self, char: str, context: str) -> str:
        """
        多音字消歧
        
        Args:
            char: 多音字
            context: 上下文
        
        Returns:
            正确的发音
        """
        pronunciations = self.polyphonic_chars.get(char, [])
        
        if not pronunciations:
            return self.char_to_poj.get(char, char)
        
        return pronunciations[0]
    
    def text_to_poj(self, text: str) -> str:
        """
        将文本转换为POJ罗马拼音
        
        Args:
            text: 输入文本
        
        Returns:
            POJ罗马拼音字符串
        """
        pronunciations = self.text_to_pronunciation(text)
        return " ".join([p[1] for p in pronunciations])
    
    def text_to_ipa(self, text: str) -> str:
        """
        将文本转换为IPA音标
        
        Args:
            text: 输入文本
        
        Returns:
            IPA音标字符串
        """
        pronunciations = self.text_to_pronunciation(text)
        return " ".join([p[2] for p in pronunciations])
    
    def save_dictionary(self, output_path: str):
        """
        保存字典到文件
        
        Args:
            output_path: 输出文件路径
        """
        data = {
            'char_to_poj': self.char_to_poj,
            'char_to_ipa': self.char_to_ipa,
            'word_to_poj': self.word_to_poj,
            'polyphonic_chars': self.polyphonic_chars
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"字典已保存: {output_path}")


def main():
    """测试函数"""
    mapper = MinNanPronunciationMapper()
    
    test_texts = [
        "你好",
        "我爱你",
        "闽南语语音合成",
        "今天天气很好"
    ]
    
    for text in test_texts:
        print(f"\n原文: {text}")
        poj = mapper.text_to_poj(text)
        print(f"POJ: {poj}")
        
        pronunciations = mapper.text_to_pronunciation(text)
        print("详细发音:")
        for char, poj, ipa in pronunciations:
            print(f"  {char}: {poj}")


if __name__ == "__main__":
    main()
