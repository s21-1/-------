import unittest
from src.core.dictionary_manager import DictionaryManager
from src.core.text_processor import TextProcessor

class TestHomophoneSystem(unittest.TestCase):
    def setUp(self):
        self.dict_manager = DictionaryManager()
        self.dict_manager.load_dictionaries(
            'data/dict/chinese_homophone_char.txt',
            'data/dict/chinese_homophone_word.txt'
        )
        self.processor = TextProcessor(self.dict_manager)
    
    def test_dict_loading(self):
        """测试字典加载是否正确"""
        self.assertGreater(len(self.dict_manager.char_dict), 0)
        self.assertGreater(len(self.dict_manager.word_dict), 0)
    
    def test_text_processing(self):
        """测试文本处理功能"""
        test_text = "这是一个测试文本"
        processed = self.processor.process_text(test_text)
        self.assertNotEqual(test_text, processed)
        
    def test_word_mode_processing(self):
        """测试word模式下的文本处理"""
        test_text = "这是一个测试文本 包含词语"
        # word模式应只替换完整词语
        processed = self.processor.process_text(test_text, mode='word')
        # 检查是否保留了未匹配的字符
        self.assertTrue(" " in processed)
        
    def test_non_chinese_chars(self):
        """测试非中文字符处理"""
        test_text = "ABC123 这是一个测试，但是没有问题。"
        processed = self.processor.process_text(test_text, mode='word')
        # 检查非中文字符是否保留
        self.assertIn("ABC123", processed)
        self.assertIn("，", processed)
        self.assertIn("。", processed)
        
    def test_mixed_content(self):
        """测试混合内容处理"""
        test_text = "2023年这是一个测试123"
        processed = self.processor.process_text(test_text, mode='word')
        # 检查数字是否保留
        self.assertIn("2023", processed)
        self.assertIn("123", processed)
        
    def test_char_mode_processing(self):
        """测试char模式下的文本处理"""
        test_text = "这是一个测试文本"
        # char模式应替换所有字符
        processed = self.processor.process_text(test_text, mode='char')
        self.assertNotEqual(test_text, processed)
        self.assertEqual(len(test_text), len(processed))

if __name__ == '__main__':
    unittest.main()