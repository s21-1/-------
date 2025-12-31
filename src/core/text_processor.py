import re
from typing import List, Dict, Optional
try:
    from pypinyin import pinyin, Style
except ImportError:
    pinyin = None
    Style = None

class TextProcessor:
    def __init__(self, dict_manager):
        self.dict_manager = dict_manager
        from .homophone_matcher import HomophoneMatcher
        self.matcher = HomophoneMatcher(dict_manager)
        self.word_pattern = re.compile(r'[\u4e00-\u9fa5]{2,}')  # 匹配中文词语
        self.char_pattern = re.compile(r'[\u4e00-\u9fa5]')      # 匹配单个汉字
        self.word_cache = {}  # 词语替换缓存
        self.char_cache = {}  # 单字替换缓存
        
    def process_text(self, text: str, strategy: str = 'random', mode: str = 'char') -> str:
        """处理文本并进行同音替换
        Args:
            text: 待处理文本
            strategy: 替换策略 (random/sequential/smart)
            mode: 替换模式 (char/word)
        """
        if mode == 'word':
            return self._replace_words_only(text, strategy)
        else:
            # 保持向后兼容性
            text = self._replace_words(text, strategy)
            text = self._replace_chars(text, strategy)
            return text
        
    def _replace_words(self, text: str, strategy: str) -> str:
        """词语级同音替换"""
        words = self.word_pattern.findall(text)
        for word in words:
            pinyin = self._get_pinyin(word)
            if not pinyin:
                continue
                
            replacement = self.matcher.match_word(word, pinyin, strategy)
            if replacement:
                text = text.replace(word, replacement, 1)
        return text
        
    def _replace_chars(self, text: str, strategy: str) -> str:
        """字级同音替换"""
        chars = self.char_pattern.findall(text)
        for char in chars:
            pinyin = self._get_pinyin(char)
            if not pinyin:
                continue
                
            replacement = self.matcher.match_char(char, pinyin, strategy)
            if replacement:
                text = text.replace(char, replacement, 1)
        return text
        
    def _replace_words_only(self, text: str, strategy: str) -> str:
        """仅替换字典中存在的词语，其他字符保持不变"""
        result = []
        pos = 0
        while pos < len(text):
            matched = self._find_longest_word_match(text, pos)
            if matched:
                # 替换匹配到的词语
                replacement = self._get_word_replacement(matched, strategy)
                result.append(replacement)
                pos += len(matched)
            else:
                # 未匹配到词语，保持原字符
                result.append(text[pos])
                pos += 1
        return ''.join(result)
    
    def _find_longest_word_match(self, text: str, start_pos: int) -> str:
        """从指定位置开始，查找最长的词语匹配"""
        # 跳过非中文字符
        if start_pos >= len(text) or not self.char_pattern.match(text[start_pos]):
            return ""
            
        max_len = min(4, len(text) - start_pos)  # 限制最大词语长度为4字
        for length in range(max_len, 0, -1):
            candidate = text[start_pos:start_pos+length]
            # 确保整个候选词都是中文字符
            if all(self.char_pattern.match(c) for c in candidate):
                if self.dict_manager.word_exists_in_dict(candidate):
                    return candidate
        return ""
    
    def _get_word_replacement(self, word: str, strategy: str) -> str:
        """根据策略获取词语的替换词"""
        cache_key = f"{word}_{strategy}"
        if cache_key in self.word_cache:
            return self.word_cache[cache_key]
            
        pinyin = self._get_pinyin(word)
        if not pinyin:
            self.word_cache[cache_key] = word
            return word
            
        replacement = self.matcher.match_word(word, pinyin, strategy)
        result = replacement if replacement else word
        self.word_cache[cache_key] = result
        return result
    
    def _get_pinyin(self, text: str) -> Optional[str]:
        """获取字符/词语的拼音"""
        if pinyin is None:
            # 回退到原始字典匹配方式
            for pinyin_str, words in self.dict_manager.word_dict.items():
                if text in words:
                    return pinyin_str
            for pinyin_str, chars in self.dict_manager.char_dict.items():
                if text in chars:
                    return pinyin_str
            return None
        
        try:
            # 使用pypinyin获取准确的拼音
            pinyin_list = pinyin(text, style=Style.NORMAL)
            if pinyin_list:
                # 对于多音字，取第一个读音，并用下划线连接
                combined_pinyin = '_'.join([p[0] for p in pinyin_list])
                return combined_pinyin
        except Exception:
            pass
        
        return None