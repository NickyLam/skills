# 电商产品选购分析技能 - 个人使用版实施计划

## 项目概述

本实施计划针对个人使用场景进行优化，专注于淘宝和京东两个平台的数据采集与分析，支持自动价格范围筛选。

## 核心特性

### 1. 数据源
- **淘宝**: 中国最大的电商平台
- **京东**: 专注于电子产品和正品保障

### 2. 智能价格筛选
- 自动从用户查询中提取价格范围
- 支持多种价格表达方式:
  - "100-200元" (范围)
  - "100元以下" (上限)
  - "100元左右" (近似值)
  - "1k" (千位简写)
  - "预算100" (预算表达)

### 3. 本地化部署
- 使用SQLite数据库（无需额外安装）
- 文件级缓存（简单高效）
- Python内置日志系统
- 适合个人电脑运行

## 技术架构（简化版）

```
┌─────────────────────────────────────┐
│       用户查询输入                  │
│   "推荐一款2000元左右的手机"       │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│    查询解析 + 价格范围提取          │
│   提取: 手机, 价格范围1600-2400    │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│      并行数据采集                   │
│  ┌──────────┐    ┌──────────┐      │
│  │  淘宝    │    │  京东    │      │
│  │  爬虫    │    │  爬虫    │      │
│  └──────────┘    └──────────┘      │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│      价格范围过滤                   │
│   筛选出1600-2400元的产品          │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│      多维分析引擎                   │
│  • 特征对比  • 价格分析            │
│  • 认证验证  • 场景匹配            │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│      结果呈现                       │
│  • 对比表格  • 评分排名            │
│  • 购买建议  • 可视化图表          │
└─────────────────────────────────────┘
```

## 项目结构

```
ecommerce-product-analyzer/
├── src/
│   ├── __init__.py
│   ├── models/              # 数据模型
│   │   ├── product.py
│   │   ├── specification.py
│   │   └── analysis_result.py
│   ├── scrapers/            # 数据采集
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── taobao.py       # 淘宝爬虫
│   │   └── jd.py            # 京东爬虫
│   ├── parsers/             # 查询解析
│   │   ├── __init__.py
│   │   ├── query_parser.py
│   │   └── price_parser.py # 价格范围解析
│   ├── analyzers/           # 分析引擎
│   │   ├── __init__.py
│   │   ├── feature_analyzer.py
│   │   ├── price_analyzer.py
│   │   ├── certification_analyzer.py
│   │   ├── scenario_analyzer.py
│   │   └── scoring_engine.py
│   ├── utils/               # 工具函数
│   │   ├── __init__.py
│   │   ├── cache.py         # 文件缓存
│   │   ├── logger.py        # 日志工具
│   │   └── helpers.py
│   └── main.py              # 主程序入口
├── data/                    # 数据目录
│   ├── cache/               # 缓存文件
│   └── products.db          # SQLite数据库
├── tests/                   # 测试文件
├── requirements.txt         # 依赖包
├── config.py               # 配置文件
└── README.md               # 使用说明
```

## 核心模块设计

### 1. 价格范围解析器 (price_parser.py)

```python
import re
from typing import Optional, Dict

class PriceParser:
    """价格范围解析器"""
    
    PRICE_PATTERNS = [
        (r'(\d+)\s*[-~到至]\s*(\d+)\s*元', 'range'),
        (r'(\d+)\s*元\s*以下', 'max'),
        (r'(\d+)\s*元\s*以内', 'max'),
        (r'(\d+)\s*元\s*左右', 'approx'),
        (r'(\d+)\s*元', 'single'),
        (r'预算\s*(\d+)', 'budget'),
        (r'(\d+)\s*k', 'k'),
    ]
    
    def parse(self, query: str) -> Optional[Dict[str, float]]:
        """
        从查询中解析价格范围
        
        Args:
            query: 用户查询字符串
            
        Returns:
            价格范围字典 {'min': float, 'max': float}
        """
        query = query.lower()
        
        for pattern, pattern_type in self.PRICE_PATTERNS:
            match = re.search(pattern, query)
            if match:
                return self._extract_price(match, pattern_type, query)
        
        return None
    
    def _extract_price(self, match, pattern_type: str, query: str) -> Dict[str, float]:
        """根据匹配类型提取价格"""
        groups = match.groups()
        
        # 处理k notation
        if pattern_type == 'k':
            values = [float(g) * 1000 for g in groups]
        else:
            values = [float(g) for g in groups]
        
        if pattern_type == 'range':
            return {'min': min(values), 'max': max(values)}
        elif pattern_type in ['max', 'budget']:
            return {'min': 0, 'max': values[0]}
        elif pattern_type == 'approx':
            center = values[0]
            return {'min': center * 0.8, 'max': center * 1.2}
        else:  # single
            center = values[0]
            return {'min': center * 0.9, 'max': center * 1.1}
```

### 2. 淘宝爬虫 (taobao.py)

```python
import requests
from bs4 import BeautifulSoup
from typing import List, Dict
import time

class TaobaoScraper:
    """淘宝数据采集器"""
    
    BASE_URL = "https://s.taobao.com/search"
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def search_products(self, keyword: str, price_range: Dict = None) -> List[Dict]:
        """
        搜索淘宝产品
        
        Args:
            keyword: 搜索关键词
            price_range: 价格范围 {'min': float, 'max': float}
            
        Returns:
            产品列表
        """
        params = {
            'q': keyword,
            'sort': 'price-asc',  # 按价格排序
        }
        
        if price_range:
            params['price'] = f"{price_range['min']},{price_range['max']}"
        
        response = self.session.get(self.BASE_URL, params=params)
        products = self._parse_search_results(response.text)
        
        return products
    
    def _parse_search_results(self, html: str) -> List[Dict]:
        """解析搜索结果页面"""
        soup = BeautifulSoup(html, 'html.parser')
        products = []
        
        # 提取产品信息（需要根据实际页面结构调整）
        product_items = soup.find_all('div', class_='J_MouserOnverReq')
        
        for item in product_items:
            product = {
                'platform': 'taobao',
                'title': item.get('data-title', ''),
                'price': float(item.get('data-price', 0)),
                'url': item.get('data-href', ''),
                'shop': item.get('data-shop', ''),
            }
            products.append(product)
        
        return products
    
    def get_product_details(self, product_url: str) -> Dict:
        """获取产品详细信息"""
        response = self.session.get(product_url)
        # 解析产品详情页面
        # 提取规格、评价、认证等信息
        pass
```

### 3. 京东爬虫 (jd.py)

```python
import requests
from bs4 import BeautifulSoup
from typing import List, Dict

class JDScraper:
    """京东数据采集器"""
    
    BASE_URL = "https://search.jd.com/Search"
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def search_products(self, keyword: str, price_range: Dict = None) -> List[Dict]:
        """
        搜索京东产品
        
        Args:
            keyword: 搜索关键词
            price_range: 价格范围 {'min': float, 'max': float}
            
        Returns:
            产品列表
        """
        params = {
            'keyword': keyword,
            'sort': 'price_asc',  # 按价格排序
        }
        
        if price_range:
            params['price'] = f"{price_range['min']}-{price_range['max']}"
        
        response = self.session.get(self.BASE_URL, params=params)
        products = self._parse_search_results(response.text)
        
        return products
    
    def _parse_search_results(self, html: str) -> List[Dict]:
        """解析搜索结果页面"""
        soup = BeautifulSoup(html, 'html.parser')
        products = []
        
        # 提取产品信息（需要根据实际页面结构调整）
        product_items = soup.find_all('div', class_='gl-item')
        
        for item in product_items:
            product = {
                'platform': 'jd',
                'title': item.find('div', class_='p-name').get_text(strip=True),
                'price': float(item.find('div', class_='p-price').get_text(strip=True).replace('￥', '')),
                'url': 'https:' + item.find('a')['href'],
                'shop': item.find('div', class_='p-shop').get_text(strip=True),
            }
            products.append(product)
        
        return products
```

### 4. 文件缓存 (cache.py)

```python
import json
import hashlib
import os
from datetime import datetime, timedelta
from typing import Any, Optional

class FileCache:
    """简单的文件缓存系统"""
    
    def __init__(self, cache_dir: str = 'data/cache'):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
    
    def _get_cache_key(self, key: str) -> str:
        """生成缓存文件名"""
        return hashlib.md5(key.encode()).hexdigest()
    
    def _get_cache_path(self, key: str) -> str:
        """获取缓存文件路径"""
        cache_key = self._get_cache_key(key)
        return os.path.join(self.cache_dir, f"{cache_key}.json")
    
    def get(self, key: str, max_age: int = 3600) -> Optional[Any]:
        """
        获取缓存数据
        
        Args:
            key: 缓存键
            max_age: 最大缓存时间（秒）
            
        Returns:
            缓存数据，如果过期或不存在返回None
        """
        cache_path = self._get_cache_path(key)
        
        if not os.path.exists(cache_path):
            return None
        
        try:
            with open(cache_path, 'r', encoding='utf-8') as f:
                cache_data = json.load(f)
            
            # 检查是否过期
            cached_time = datetime.fromisoformat(cache_data['timestamp'])
            if datetime.now() - cached_time > timedelta(seconds=max_age):
                return None
            
            return cache_data['data']
        except Exception:
            return None
    
    def set(self, key: str, data: Any) -> None:
        """
        设置缓存数据
        
        Args:
            key: 缓存键
            data: 要缓存的数据
        """
        cache_path = self._get_cache_path(key)
        
        cache_data = {
            'timestamp': datetime.now().isoformat(),
            'data': data
        }
        
        with open(cache_path, 'w', encoding='utf-8') as f:
            json.dump(cache_data, f, ensure_ascii=False, indent=2)
    
    def clear(self) -> None:
        """清空所有缓存"""
        for filename in os.listdir(self.cache_dir):
            file_path = os.path.join(self.cache_dir, filename)
            if os.path.isfile(file_path):
                os.remove(file_path)
```

### 5. 主程序 (main.py)

```python
from parsers.price_parser import PriceParser
from scrapers.taobao import TaobaoScraper
from scrapers.jd import JDScraper
from analyzers.scoring_engine import ScoringEngine
from utils.cache import FileCache
from utils.logger import setup_logger
import asyncio

class EcommerceAnalyzer:
    """电商产品分析器"""
    
    def __init__(self):
        self.logger = setup_logger()
        self.price_parser = PriceParser()
        self.taobao_scraper = TaobaoScraper()
        self.jd_scraper = JDScraper()
        self.scoring_engine = ScoringEngine()
        self.cache = FileCache()
    
    def analyze(self, query: str):
        """
        分析用户查询
        
        Args:
            query: 用户查询字符串
        """
        self.logger.info(f"开始分析查询: {query}")
        
        # 1. 解析查询和价格范围
        self.logger.info("解析查询...")
        price_range = self.price_parser.parse(query)
        if price_range:
            self.logger.info(f"检测到价格范围: {price_range['min']}-{price_range['max']}元")
        
        # 2. 提取关键词（简化版）
        keyword = self._extract_keyword(query)
        self.logger.info(f"搜索关键词: {keyword}")
        
        # 3. 并行采集数据
        self.logger.info("采集产品数据...")
        products = self._collect_products(keyword, price_range)
        self.logger.info(f"采集到 {len(products)} 个产品")
        
        # 4. 多维分析
        self.logger.info("执行多维分析...")
        analysis_results = self.scoring_engine.analyze(products, query)
        
        # 5. 生成报告
        self.logger.info("生成分析报告...")
        self._generate_report(analysis_results)
        
        return analysis_results
    
    def _extract_keyword(self, query: str) -> str:
        """提取搜索关键词（简化版）"""
        # 移除价格相关的词
        price_words = ['元', '以下', '以内', '左右', '预算', 'k']
        for word in price_words:
            query = query.replace(word, '')
        
        # 移除数字
        import re
        query = re.sub(r'\d+', '', query)
        
        return query.strip()
    
    def _collect_products(self, keyword: str, price_range: Dict = None) -> list:
        """并行采集产品数据"""
        # 检查缓存
        cache_key = f"{keyword}_{price_range}"
        cached_products = self.cache.get(cache_key, max_age=3600)  # 1小时缓存
        if cached_products:
            self.logger.info("使用缓存数据")
            return cached_products
        
        # 并行采集
        taobao_products = self.taobao_scraper.search_products(keyword, price_range)
        jd_products = self.jd_scraper.search_products(keyword, price_range)
        
        products = taobao_products + jd_products
        
        # 缓存结果
        self.cache.set(cache_key, products)
        
        return products
    
    def _generate_report(self, results: dict):
        """生成分析报告"""
        print("\n" + "="*60)
        print("产品分析报告")
        print("="*60)
        
        # 显示排名
        print("\n产品排名:")
        for i, product in enumerate(results['ranking'], 1):
            print(f"{i}. {product['name']} - 评分: {product['score']:.1f}")
        
        # 显示推荐
        print(f"\n推荐产品: {results['recommendation']['name']}")
        print(f"推荐理由: {results['recommendation']['reason']}")
        
        print("\n" + "="*60)


def main():
    """主函数"""
    analyzer = EcommerceAnalyzer()
    
    print("电商产品选购分析系统")
    print("输入查询（如：推荐一款2000元左右的手机）")
    print("输入 'quit' 退出\n")
    
    while True:
        query = input("请输入查询: ").strip()
        
        if query.lower() in ['quit', 'exit', 'q']:
            print("再见！")
            break
        
        if not query:
            continue
        
        try:
            analyzer.analyze(query)
        except Exception as e:
            print(f"分析出错: {e}")


if __name__ == "__main__":
    main()
```

## 依赖包 (requirements.txt)

```
# Web Scraping
requests==2.31.0
beautifulsoup4==4.12.2
lxml==4.9.3

# Data Processing
pandas==2.1.0
numpy==1.24.3

# NLP
spacy==3.7.0

# Fuzzy Matching
fuzzywuzzy==0.18.0
python-Levenshtein==0.21.1

# Analysis
scikit-learn==1.3.0
statsmodels==0.14.0

# Visualization
matplotlib==3.7.2
plotly==5.17.0

# Async
aiohttp==3.8.5
asyncio==3.4.3

# Utilities
tenacity==8.2.3
python-dateutil==2.8.2
```

## 配置文件 (config.py)

```python
"""
配置文件
"""

# 数据库配置
DATABASE_PATH = "data/products.db"

# 缓存配置
CACHE_DIR = "data/cache"
CACHE_ENABLED = True
CACHE_TTL = {
    'product_specs': 86400,      # 24小时
    'price_data': 3600,          # 1小时
    'review_data': 21600,        # 6小时
    'certification_data': 604800 # 7天
}

# 爬虫配置
SCRAPER_CONFIG = {
    'request_timeout': 30,
    'max_retries': 3,
    'retry_delay': 2,
    'rate_limit_delay': 1,
}

# 分析配置
ANALYSIS_CONFIG = {
    'max_products': 10,           # 最多分析的产品数量
    'min_products': 3,            # 最少需要的产品数量
    'weights': {
        'feature': 0.35,
        'price': 0.25,
        'certification': 0.15,
        'scenario': 0.25,
    }
}

# 日志配置
LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'data/analyzer.log',
}
```

## 使用示例

### 示例1: 智能手机推荐

```
输入: 推荐一款2000元左右的手机

系统处理:
1. 解析价格范围: 1600-2400元
2. 提取关键词: 手机
3. 并行搜索淘宝和京东
4. 过滤价格范围内的产品
5. 多维分析并评分
6. 生成推荐报告

输出:
产品排名:
1. 小米13 - 评分: 89.5
2. Redmi K60 - 评分: 87.2
3. 真我GT Neo5 - 评分: 85.8
...

推荐产品: 小米13
推荐理由: 性能强劲，拍照优秀，价格合理
```

### 示例2: 笔记本电脑对比

```
输入: 对比5000-6000元的联想和惠普笔记本

系统处理:
1. 解析价格范围: 5000-6000元
2. 提取关键词: 笔记本, 联想, 惠普
3. 并行搜索两个品牌
4. 对比分析
5. 生成对比报告

输出:
产品对比:
┌─────────────┬──────────┬──────────┐
│ 特征        │ 联想     │ 惠普     │
├─────────────┼──────────┼──────────┤
│ 价格        │ ¥5299    │ ¥5699    │
│ 处理器      │ i5-13500H│ i5-1340H │
│ 内存        │ 16GB     │ 16GB     │
│ 存储        │ 512GB    │ 512GB    │
│ 评分        │ 88.3     │ 86.7     │
└─────────────┴──────────┴──────────┘

推荐: 联想
理由: 性价比更高，处理器性能更强
```

## 开发计划（7周）

### 第1周: 基础框架
- [x] 项目结构搭建
- [ ] 数据模型定义
- [ ] SQLite数据库创建
- [ ] 基础工具类（日志、缓存）

### 第2-3周: 数据采集
- [ ] 淘宝爬虫实现
- [ ] 京东爬虫实现
- [ ] 价格范围解析器
- [ ] 产品详情提取

### 第4周: 分析引擎
- [ ] 特征对比算法
- [ ] 价格分析算法
- [ ] 认证验证模块
- [ ] 场景匹配系统
- [ ] 评分引擎

### 第5周: 用户界面
- [ ] 查询解析器
- [ ] 结果可视化
- [ ] 报告生成器
- [ ] 交互式推荐

### 第6周: 测试优化
- [ ] 单元测试
- [ ] 集成测试
- [ ] 性能优化
- [ ] 错误处理

### 第7周: 文档发布
- [ ] 使用文档
- [ ] API文档
- [ ] 最终测试
- [ ] 发布

## 注意事项

### 1. 爬虫合规
- 遵守robots.txt
- 设置合理的请求间隔
- 不进行恶意爬取
- 尊重网站服务条款

### 2. 数据准确性
- 交叉验证多源数据
- 定期更新基准数据
- 处理异常值和错误数据

### 3. 性能优化
- 使用缓存减少请求
- 并行处理提高效率
- 合理设置超时时间

### 4. 错误处理
- 网络请求失败重试
- 数据解析异常处理
- 用户输入验证

## 下一步

等待用户确认后开始实施。

**状态**: 设计完成，等待实施指令
