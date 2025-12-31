import argparse
from pathlib import Path
from ..core.dictionary_manager import DictionaryManager
from ..core.text_processor import TextProcessor

def main():
    # 设置命令行参数
    parser = argparse.ArgumentParser(description='同音字文本替换工具')
    parser.add_argument('--input', type=str, required=True, help='输入文件路径')
    parser.add_argument('--output', type=str, required=True, help='输出文件路径')
    parser.add_argument('--strategy', type=str, default='random', 
                       choices=['random', 'sequential', 'smart'],
                       help='替换策略: random(随机), sequential(顺序), smart(智能)')
    parser.add_argument('--mode', type=str, default='char',
                       choices=['char', 'word'],
                       help='替换粒度: char-单字替换, word-词语替换(剩余字符不变)')
    DEFAULT_CHAR_DICT = 'data/dict/chinese_homophone_char.txt'
    DEFAULT_WORD_DICT = 'data/dict/chinese_homophone_word.txt'
    
    parser.add_argument('--char_dict', type=str, default=DEFAULT_CHAR_DICT,
                       help='同音字字典路径')
    parser.add_argument('--word_dict', type=str, default=DEFAULT_WORD_DICT,
                       help='同音词字典路径')
    
    args = parser.parse_args()
    
    # 初始化字典管理器和文本处理器
    dict_manager = DictionaryManager()
    dict_manager.load_dictionaries(args.char_dict, args.word_dict)
    processor = TextProcessor(dict_manager)
    
    # 处理输入文件
    with open(args.input, 'r', encoding='utf-8') as f_in:
        text = f_in.read()
        processed_text = processor.process_text(text, args.strategy, args.mode)
    
    # 写入输出文件
    with open(args.output, 'w', encoding='utf-8') as f_out:
        f_out.write(processed_text)
    
    print(f"处理完成，结果已保存到 {args.output}")

if __name__ == '__main__':
    main()