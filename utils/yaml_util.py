# 导入 yaml 模块，用于处理 YAML 文件
import yaml
# 导入 os 模块，用于文件路径操作
import os
# 导入 typing 模块，用于类型提示
from typing import Any, Dict, List, Optional


# 定义读取 YAML 文件的函数
def read_yaml(path: str) -> Dict[str, Any]:
    """
    读取 YAML 文件
    
    :param path: YAML 文件路径
    :return: YAML 文件内容（字典格式）
    """
    # 打开 YAML 文件并读取内容
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


# 定义写入 YAML 文件的函数
def write_yaml(path: str, data: Dict[str, Any]):
    """
    写入 YAML 文件
    
    :param path: YAML 文件路径
    :param data: 要写入的数据（字典格式）
    """
    # 打开 YAML 文件并写入内容
    with open(path, "w", encoding="utf-8") as f:
        yaml.dump(data, f, default_flow_style=False, allow_unicode=True)


# 定义获取 YAML 数据的函数
def get_yaml_data(path: str, *keys: str) -> Any:
    """
    获取 YAML 文件中的数据，支持嵌套键路径
    
    :param path: YAML 文件路径
    :param keys: 键路径（可变参数）
    :return: 指定路径的数据
    """
    # 读取 YAML 文件
    data = read_yaml(path)
    
    # 遍历键路径
    for key in keys:
        # 如果当前数据是字典且包含该键，继续查找
        if isinstance(data, dict) and key in data:
            data = data[key]
        else:
            # 如果找不到键，返回 None
            return None
    
    # 返回找到的数据
    return data


# 定义更新 YAML 数据的函数
def update_yaml_data(path: str, updates: Dict[str, Any]):
    """
    更新 YAML 文件中的数据
    
    :param path: YAML 文件路径
    :param updates: 要更新的数据（字典格式）
    """
    # 如果文件不存在，创建空字典
    if os.path.exists(path):
        data = read_yaml(path)
    else:
        data = {}
    
    # 更新数据（递归更新嵌套字典）
    for key, value in updates.items():
        if isinstance(value, dict) and key in data and isinstance(data[key], dict):
            data[key].update(value)
        else:
            data[key] = value
    
    # 写入更新后的数据
    write_yaml(path, data)


# 定义获取测试数据的函数（兼容旧接口）
def get_test_data() -> List[Dict[str, str]]:
    """
    获取测试数据（兼容旧接口）
    
    :return: 测试数据列表
    """
    return load_login_data()


# 定义加载登录测试数据的函数
def load_login_data() -> List[Dict[str, str]]:
    """
    加载登录测试数据
    
    :return: 登录测试数据列表，每个元素是包含 username 和 password 的字典
    """
    # 获取测试数据文件路径
    data_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),  # 项目根目录
        "data",  # 数据目录
        "login.yaml"  # 登录数据文件名
    )
    
    # 如果文件存在，读取数据
    if os.path.exists(data_path):
        data = read_yaml(data_path)
        # 支持两种格式：列表格式，或带 test_users 键的字典格式
        if isinstance(data, list):
            return data
        elif isinstance(data, dict):
            return data.get("test_users", [])
    # 如果文件不存在，返回空列表
    return []


# 定义 YAML 数据管理类
class YamlData:
    """YAML 数据管理类 - 提供 YAML 文件的缓存读取功能"""
    
    # 类属性：存储已加载的数据缓存
    _cache: Dict[str, Any] = {}

    # 定义加载 YAML 文件的方法
    @classmethod
    def load(cls, path: str) -> Dict[str, Any]:
        """
        加载 YAML 文件（带缓存）
        
        :param path: YAML 文件路径
        :return: YAML 文件内容（字典格式）
        """
        # 如果路径已在缓存中，返回缓存的数据
        if path in cls._cache:
            return cls._cache[path]
        
        # 否则读取文件并缓存
        data = read_yaml(path)
        cls._cache[path] = data
        
        # 返回数据
        return data

    # 定义获取数据的方法
    @classmethod
    def get(cls, path: str, *keys: str) -> Any:
        """
        获取 YAML 文件中的数据（带缓存）
        
        :param path: YAML 文件路径
        :param keys: 键路径（可变参数）
        :return: 指定路径的数据
        """
        # 加载数据
        data = cls.load(path)
        
        # 遍历键路径
        for key in keys:
            # 如果当前数据是字典且包含该键，继续查找
            if isinstance(data, dict) and key in data:
                data = data[key]
            else:
                # 如果找不到键，返回 None
                return None
        
        # 返回找到的数据
        return data

    # 定义清除缓存的方法
    @classmethod
    def clear_cache(cls):
        """清除所有缓存的数据"""
        cls._cache.clear()
