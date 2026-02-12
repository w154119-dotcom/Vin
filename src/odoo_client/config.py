"""
配置管理模块
从环境变量加载 Odoo 连接配置
"""

import os
import logging
from typing import Dict, Optional
from pathlib import Path


class Config:
    """配置类，从环境变量或 .env 文件加载配置"""

    def __init__(self, env_file: Optional[str] = None):
        """
        初始化配置

        Args:
            env_file: .env 文件路径（可选）
        """
        if env_file:
            self.load_env_file(env_file)
        else:
            # 尝试从项目根目录加载 .env
            root_path = Path(__file__).parent.parent.parent
            env_path = root_path / '.env'
            if env_path.exists():
                self.load_env_file(str(env_path))

    @staticmethod
    def load_env_file(filepath: str):
        """
        从 .env 文件加载环境变量

        Args:
            filepath: .env 文件路径
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        os.environ[key.strip()] = value.strip()
        except FileNotFoundError:
            logging.warning(f"环境变量文件未找到: {filepath}")
        except Exception as e:
            logging.error(f"加载环境变量文件失败: {e}")

    @property
    def odoo_url(self) -> str:
        """Odoo 服务器 URL"""
        return os.getenv('ODOO_URL', 'localhost:8069')

    @property
    def odoo_protocol(self) -> str:
        """Odoo 服务器协议"""
        return os.getenv('ODOO_PROTOCOL', 'https')

    @property
    def odoo_database(self) -> str:
        """Odoo 数据库名称"""
        return os.getenv('ODOO_DATABASE', 'odoo')

    @property
    def odoo_username(self) -> str:
        """Odoo 用户名"""
        return os.getenv('ODOO_USERNAME', '')

    @property
    def odoo_password(self) -> str:
        """Odoo 密码"""
        return os.getenv('ODOO_PASSWORD', '')

    @property
    def log_level(self) -> str:
        """日志级别"""
        return os.getenv('LOG_LEVEL', 'INFO')

    def to_dict(self) -> Dict[str, str]:
        """
        将配置转换为字典

        Returns:
            配置字典（不包含密码）
        """
        return {
            'url': self.odoo_url,
            'protocol': self.odoo_protocol,
            'database': self.odoo_database,
            'username': self.odoo_username,
            'log_level': self.log_level
        }

    def get_connection_params(self) -> Dict[str, str]:
        """
        获取 Odoo 连接参数

        Returns:
            包含连接参数的字典
        """
        return {
            'url': self.odoo_url,
            'database': self.odoo_database,
            'username': self.odoo_username,
            'password': self.odoo_password,
            'protocol': self.odoo_protocol
        }

    def validate(self) -> bool:
        """
        验证配置是否完整

        Returns:
            配置是否有效
        """
        required_fields = [
            self.odoo_url,
            self.odoo_database,
            self.odoo_username,
            self.odoo_password
        ]

        if not all(required_fields):
            logging.error("配置不完整，请检查环境变量")
            return False

        return True


def setup_logging(level: str = 'INFO'):
    """
    配置日志系统

    Args:
        level: 日志级别
    """
    numeric_level = getattr(logging, level.upper(), logging.INFO)

    logging.basicConfig(
        level=numeric_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
