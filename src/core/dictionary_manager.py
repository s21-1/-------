class DictionaryManager:
    def __init__(self):
        self.char_dict = {}
        self.word_dict = {}
        self.pinyin_cache = {}  # 拼音缓存字典
        
    def load_dictionaries(self, char_path, word_path):
        """加载同音字和同音词字典"""
        self._load_char_dictionary(char_path)
        self._load_word_dictionary(word_path)
        
    def _load_char_dictionary(self, path):
        """加载同音字字典"""
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) < 2:
                    continue
                pinyin = parts[0]
                chars = parts[1:]
                self.char_dict[pinyin] = chars
                
    def _load_word_dictionary(self, path):
        """加载同音词字典"""
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) < 2:
                    continue
                pinyin = parts[0]
                words = parts[1:]
                self.word_dict[pinyin] = words
                
    def get_homophone_chars(self, pinyin):
        """获取同音字列表"""
        return self.char_dict.get(pinyin, [])
    
    def get_homophone_words(self, pinyin):
        """获取同音词列表"""
        return self.word_dict.get(pinyin, [])
        
    def word_exists_in_dict(self, word):
        """检查词语是否存在于字典中"""
        # 先检查缓存
        if word in self.pinyin_cache:
            pinyin = self.pinyin_cache[word]
            return pinyin in self.word_dict
        
        # 遍历字典
        for words in self.word_dict.values():
            if word in words:
                return True
        return False