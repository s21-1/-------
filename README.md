# 同音字文本替换脚本

一个智能中文文本处理工具，能够识别文本中的关键词并将其替换为同音字/词，实现文本内容的"打乱"或"变形"效果。做这个项目的目的是为了测试NLP的检测能力，看是否能检测出同音字替换。

## 🚀 功能特性

- **高覆盖率**：基于53万+词组的完整同音字典
- **多种替换策略**：支持随机、顺序、智能替换
- **双粒度分析**：同时支持字符级和词语级替换
- **保持可读性**：替换后文本仍保持语法合理性
- **高性能优化**：针对大文件处理进行优化

## 📦 安装依赖

```bash
pip install -r requirements.txt
```

## 🛠️ 快速开始

### 命令行使用

```bash
# 基本用法 - 单字替换模式
python main.py --input examples/example_input.txt --output output.txt --strategy random --mode char

# 词语替换模式（仅替换完整词语）
python main.py --input input.txt --output output.txt --strategy random --mode word

# 完整参数
python main.py \
    --input input.txt \
    --output output.txt \
    --strategy random|sequential|smart \
    --mode char|word \
    --char_dict data/dict/chinese_homophone_char.txt \
    --word_dict data/dict/chinese_homophone_word.txt
```

### Python API 使用

```python
from src.core.dictionary_manager import DictionaryManager
from src.core.text_processor import TextProcessor

# 初始化系统
dict_manager = DictionaryManager()
dict_manager.load_dictionaries(
    'dict/chinese_homophone_char.txt',
    'dict/chinese_homophone_word.txt'
)
processor = TextProcessor(dict_manager)

# 处理文本
text = "这是一个测试文本"
result = processor.process_text(text, strategy='random')
print(result)
```

## ⚙️ 参数说明

### 参数说明

#### 替换策略 (strategy)
- `random`: 随机从同音字词中选择（默认）
- `sequential`: 按字典顺序循环替换
- `smart`: 基于上下文智能选择（开发中）

#### 替换模式 (mode)
- `char`: 单字替换模式 - 替换所有汉字（默认）
- `word`: 词语替换模式 - 仅替换字典中的完整词语，其他字符保持不变

### 输入输出文件

- `--input`: 输入文本文件路径（必选）
- `--output`: 输出结果文件路径（必选）
- `--char_dict`: 同音字字典路径（可选）
- `--word_dict`: 同音词字典路径（可选）

## 📁 项目结构

```
同音字替换系统/
├── data/                  # 数据目录
│   └── dict/             # 字典文件
│       ├── chinese_homophone_char.txt   # 同音单字
│       └── chinese_homophone_word.txt   # 同音词语
├── src/                    # 源代码
│   ├── cli/               # 命令行接口
│   │   ├── __init__.py
│   │   └── main.py
│   ├── core/              # 核心引擎
│   │   ├── __init__.py
│   │   ├── dictionary_manager.py    # 字典管理
│   │   ├── text_processor.py        # 文本处理
│   │   └── homophone_matcher.py     # 同音匹配
│   └── __init__.py
├── examples/              # 使用示例
│   └── example_input.txt
├── tests/                 # 测试文件
│   └── test_basic.py
├── main.py               # 程序入口
└── requirements.txt      # 依赖配置
```

## 🔧 核心模块

### DictionaryManager
- 负责加载和管理同音字词字典
- 提供拼音到同音字词的映射查询

### TextProcessor  
- 执行文本分析和替换操作
- 支持字符级和词语级双重替换

### HomophoneMatcher
- 实现不同的替换策略
- 管理替换计数和算法逻辑

## 🧪 测试验证

运行测试确保系统正常工作：

```bash
python -m unittest tests/test_basic.py
```

## 📊 字典格式

字典文件采用标准格式：
```
拼音 同音词1 同音词2 同音词3 ...
```

示例：
```
ai 爱 艾 碍 哀
ba 吧 八 巴 拔
shi 是 时 使 事 式 市
```

## 💡 使用场景

- **文本匿名化**：保护隐私信息
- **内容变形**：创建变体文本
- **数据增强**：NLP训练数据扩充
- **趣味应用**：文字游戏和创意写作

## 🔮 开发计划

- [ ] 实现智能替换策略（上下文感知）
- [ ] 添加替换质量评估模块
- [ ] 支持批量文件处理
- [ ] 开发Web API接口
- [ ] 性能优化和缓存机制

## 📄 许可证

本项目仅供学习和研究使用。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进项目！

---

**注意**: 本系统会显著改变文本内容，请在适当场景使用，避免重要信息的错误替换。