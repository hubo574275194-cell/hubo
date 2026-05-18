# 导入 yaml 模块，用于读取 YAML 配置文件
import yaml
# 导入 os 模块，用于文件路径操作
import os
# 导入 typing 模块，用于类型提示
from typing import Any, Optional


# 定义配置类
class Config:
    """配置类 - 负责读取和管理配置文件，采用单例模式"""
    
    # 类属性：存储单例实例
    _instance: Optional['Config'] = None

    # 初始化方法
    def __init__(self):
        """初始化配置类，从 YAML 文件加载配置"""
        # 获取配置文件路径
        config_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),  # 项目根目录
            "config",  # 配置目录
            "config.yaml"  # 配置文件名
        )
        
        # 如果配置文件存在，加载配置
        if os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                # 读取 YAML 文件内容
                self._config = yaml.safe_load(f)
        else:
            # 如果配置文件不存在，使用默认配置
            self._config = {
                "base_url": "https://hmshop-test.itheima.net/",
                "browser": "chromium",
                "headless": False,
                "timeout": 30000,
                "navigation_timeout": 60000,
                "viewport": {"width": 1920, "height": 1080},
                "screenshot_on_failure": True,
                "log_level": "INFO"
            }

    # 定义获取单例实例的方法
    @classmethod
    def get_instance(cls) -> 'Config':
        """
        获取配置类的单例实例
        
        :return: 配置类实例
        """
        # 如果实例不存在，创建新实例
        if cls._instance is None:
            cls._instance = Config()
        # 返回实例
        return cls._instance

    # 定义获取配置值的方法
    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值，支持点号路径（如 "database.host"）
        
        :param key: 配置键，可以是简单键或点号分隔的路径
        :param default: 默认值，如果键不存在则返回默认值
        :return: 配置值
        """
        # 将键按点号分割
        keys = key.split(".")
        # 从配置字典开始查找
        value = self._config
        
        # 遍历键路径
        for k in keys:
            # 如果当前值是字典且包含该键，继续查找
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                # 如果找不到键，返回默认值
                return default
        
        # 返回找到的值
        return value

    # 定义设置配置值的方法
    def set(self, key: str, value: Any):
        """
        设置配置值，支持点号路径（如 "database.host"）
        
        :param key: 配置键，可以是简单键或点号分隔的路径
        :param value: 要设置的配置值
        """
        # 将键按点号分割
        keys = key.split(".")
        # 获取配置字典的引用
        config = self._config
        
        # 遍历键路径（除了最后一个键）
        for k in keys[:-1]:
            # 如果当前键不存在，创建空字典
            if k not in config:
                config[k] = {}
            # 移动到下一级字典
            config = config[k]
        
        # 设置最后一个键的值
        config[keys[-1]] = value

    # 定义获取基础 URL 的属性
    @property
    def base_url(self) -> str:
        """获取基础 URL"""
        return self.get("base_url", "https://www.saucedemo.com")

    # 定义获取浏览器类型的属性
    @property
    def browser_type(self) -> str:
        """获取浏览器类型"""
        return self.get("browser", "chromium")

    # 定义获取无头模式的属性
    @property
    def headless(self) -> bool:
        """获取是否使用无头模式"""
        return self.get("headless", False)

    # 定义获取超时时间的属性
    @property
    def timeout(self) -> int:
        """获取默认超时时间（毫秒）"""
        return self.get("timeout", 30000)

    # 定义获取导航超时时间的属性
    @property
    def navigation_timeout(self) -> int:
        """获取导航超时时间（毫秒）"""
        return self.get("navigation_timeout", 60000)


# 创建全局配置实例
config = Config.get_instance()
