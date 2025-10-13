# __init__.py

# 版本信息

import toml
import os

# 读取 pyproject.toml 文件路径
pyproject_path = os.path.join(os.path.dirname(__file__), '../../pyproject.toml')

# 解析 toml 文件并提取版本信息
try:
    pyproject_data = toml.load(pyproject_path)
    __version__ = pyproject_data['project']['version']
except Exception as e:
    # 如果解析失败，回退到手动定义版本
    __version__ = "0.0.0"
    print(f"Warning: Could not read version from pyproject.toml. Defaulting to {__version__}. Error: {e}")

from . import collect
from . import util

from .collect import etf_daily, get_price
from .util import get_code_id, trans_num  # 替换为你的函数名

# 定义 __all__，提示哪些是公开接口
__all__ = [
    "collect",
    "util",
    "etf_daily",
    "get_price",
    "get_code_id",
    "trans_num"
]
