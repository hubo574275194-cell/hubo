# 导入 logging 模块，用于日志记录
import logging
# 导入 os 模块，用于文件路径操作
import os
# 导入 logging.handlers 模块，用于日志轮转
from logging.handlers import RotatingFileHandler
# 导入 typing 模块，用于类型提示
from typing import Optional


# 定义日志管理器类
class Logger:
    """日志管理器类 - 负责管理日志的配置和记录，采用单例模式"""
    
    # 类属性：存储单例实例
    _instance: Optional['Logger'] = None

    # 初始化方法
    def __init__(self, log_level: str = "INFO"):
        """
        初始化日志管理器
        
        :param log_level: 日志级别，可选值：DEBUG、INFO、WARNING、ERROR、CRITICAL
        """
        # 创建日志记录器
        self.logger = logging.getLogger("WebTest")
        # 设置日志级别
        self.logger.setLevel(getattr(logging, log_level))
        
        # 如果日志记录器已经有处理器，直接返回（避免重复添加）
        if self.logger.handlers:
            return
        
        # 创建日志格式
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

        # 创建控制台处理器
        console_handler = logging.StreamHandler()
        # 设置控制台日志级别为 INFO
        console_handler.setLevel(logging.INFO)
        # 设置日志格式
        console_handler.setFormatter(formatter)
        # 将控制台处理器添加到日志记录器
        self.logger.addHandler(console_handler)

        # 创建日志目录
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        # 创建文件处理器（轮转日志）
        file_handler = RotatingFileHandler(
            os.path.join(log_dir, "webtest.log"),  # 日志文件路径
            maxBytes=10 * 1024 * 1024,  # 单个文件最大10MB
            backupCount=10,  # 保留10个备份文件
            encoding="utf-8"  # 文件编码
        )
        # 设置文件日志级别为 DEBUG
        file_handler.setLevel(logging.DEBUG)
        # 设置日志格式
        file_handler.setFormatter(formatter)
        # 将文件处理器添加到日志记录器
        self.logger.addHandler(file_handler)

        # 创建错误日志文件处理器（轮转日志）
        error_file_handler = RotatingFileHandler(
            os.path.join(log_dir, "error.log"),  # 错误日志文件路径
            maxBytes=10 * 1024 * 1024,  # 单个文件最大10MB
            backupCount=10,  # 保留10个备份文件
            encoding="utf-8"  # 文件编码
        )
        # 设置错误日志级别为 ERROR
        error_file_handler.setLevel(logging.ERROR)
        # 设置日志格式
        error_file_handler.setFormatter(formatter)
        # 将错误日志处理器添加到日志记录器
        self.logger.addHandler(error_file_handler)

    # 定义获取单例实例的方法
    @classmethod
    def get_instance(cls, log_level: str = "INFO") -> 'Logger':
        """
        获取日志管理器的单例实例
        
        :param log_level: 日志级别
        :return: 日志管理器实例
        """
        # 如果实例不存在，创建新实例
        if cls._instance is None:
            cls._instance = Logger(log_level)
        # 返回实例
        return cls._instance

    # 定义 DEBUG 级别日志方法
    def debug(self, message: str):
        """
        记录 DEBUG 级别日志
        
        :param message: 日志消息
        """
        self.logger.debug(message)

    # 定义 INFO 级别日志方法
    def info(self, message: str):
        """
        记录 INFO 级别日志
        
        :param message: 日志消息
        """
        self.logger.info(message)

    # 定义 WARNING 级别日志方法
    def warning(self, message: str):
        """
        记录 WARNING 级别日志
        
        :param message: 日志消息
        """
        self.logger.warning(message)

    # 定义 ERROR 级别日志方法
    def error(self, message: str, exc_info: bool = False):
        """
        记录 ERROR 级别日志
        
        :param message: 日志消息
        :param exc_info: 是否包含异常信息，默认为 False
        """
        self.logger.error(message, exc_info=exc_info)

    # 定义 CRITICAL 级别日志方法
    def critical(self, message: str, exc_info: bool = False):
        """
        记录 CRITICAL 级别日志
        
        :param message: 日志消息
        :param exc_info: 是否包含异常信息，默认为 False
        """
        self.logger.critical(message, exc_info=exc_info)


# 创建全局日志实例
logger = Logger.get_instance()

# 兼容旧的导入名称 log
log = logger

# 兼容旧的函数名 get_logger
def get_logger(log_level: str = "INFO") -> Logger:
    """
    获取日志管理器实例（兼容旧接口）
    
    :param log_level: 日志级别
    :return: 日志管理器实例
    """
    return Logger.get_instance(log_level)
