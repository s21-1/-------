import random
from typing import List, Optional

class HomophoneMatcher:
    def __init__(self, dict_manager):
        self.dict_manager = dict_manager
        self.word_replace_count = {}  # 记录单词替换次数(用于顺序替换策略)
        self.char_replace_count = {}  # 记录单字替换次数(用于顺序替换策略)
        
    def match_word(self, word: str, pinyin: str, strategy: str = 'random') -> Optional[str]:
        """匹配并返回同音词"""
        homophones = self.dict_manager.get_homophone_words(pinyin)
        if not homophones:
            return None
            
        return self._select_homophone(homophones, word, strategy, is_word=True)
        
    def match_char(self, char: str, pinyin: str, strategy: str = 'random') -> Optional[str]:
        """匹配并返回同音字"""
        homophones = self.dict_manager.get_homophone_chars(pinyin)
        if not homophones:
            return None
            
        return self._select_homophone(homophones, char, strategy, is_word=False)
        
    def _select_homophone(self, homophones: List[str], original: str, 
                         strategy: str, is_word: bool) -> str:
        """根据策略选择同音字/词"""
        # 过滤掉原始词本身
        candidates = [h for h in homophones if h != original]
        if not candidates:
            return original
            
        if strategy == 'random':
            return random.choice(candidates)
        elif strategy == 'sequential':
            return self._sequential_select(candidates, original, is_word)
        elif strategy == 'smart':
            # TODO: 实现智能选择策略
            return random.choice(candidates)
        else:
            return random.choice(candidates)
            
    def _sequential_select(self, candidates: List[str], original: str, is_word: bool) -> str:
        """顺序选择策略"""
        count_dict = self.word_replace_count if is_word else self.char_replace_count
        key = original
        
        if key not in count_dict:
            count_dict[key] = 0
        else:
            count_dict[key] += 1
            
        index = count_dict[key] % len(candidates)
        return candidates[index]