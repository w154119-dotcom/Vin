"""
Odoo RPC 客户端核心类
支持完整的 CRUD 操作和自定义方法调用
"""

import xmlrpc.client
import logging
from typing import List, Dict, Any, Optional, Union
from urllib.parse import urlparse


class OdooClient:
    """
    Odoo RPC 客户端

    提供与 Odoo 服务器交互的完整功能，包括：
    - 用户认证
    - 记录的创建、读取、更新、删除（CRUD）
    - 搜索和计数
    - 调用模型的自定义方法
    - 字段信息获取
    """

    def __init__(
        self,
        url: str,
        database: str,
        username: str,
        password: str,
        protocol: str = "https"
    ):
        """
        初始化 Odoo 客户端

        Args:
            url: Odoo 服务器地址（如：office.onespace.hk）
            database: 数据库名称
            username: 用户名
            password: 密码或 API Key
            protocol: 协议（http 或 https），默认 https
        """
        self.url = url.strip('/')
        if not self.url.startswith(('http://', 'https://')):
            self.url = f"{protocol}://{self.url}"

        self.database = database
        self.username = username
        self.password = password
        self.uid = None

        # 设置日志
        self.logger = logging.getLogger(__name__)

        # XML-RPC 端点
        self.common = None
        self.models = None

        # 初始化连接
        self._init_connection()

    def _init_connection(self):
        """初始化 XML-RPC 连接"""
        try:
            self.common = xmlrpc.client.ServerProxy(
                f"{self.url}/xmlrpc/2/common",
                allow_none=True
            )
            self.models = xmlrpc.client.ServerProxy(
                f"{self.url}/xmlrpc/2/object",
                allow_none=True
            )
            self.logger.info(f"成功连接到 Odoo 服务器: {self.url}")
        except Exception as e:
            self.logger.error(f"连接 Odoo 服务器失败: {e}")
            raise

    def authenticate(self) -> int:
        """
        认证用户并获取 UID

        Returns:
            用户 UID

        Raises:
            Exception: 认证失败时抛出异常
        """
        try:
            self.uid = self.common.authenticate(
                self.database,
                self.username,
                self.password,
                {}
            )

            if not self.uid:
                raise Exception("认证失败：用户名或密码错误")

            self.logger.info(f"用户 '{self.username}' 认证成功，UID: {self.uid}")
            return self.uid

        except Exception as e:
            self.logger.error(f"认证失败: {e}")
            raise

    def get_version(self) -> Dict[str, Any]:
        """
        获取 Odoo 服务器版本信息

        Returns:
            包含服务器版本信息的字典
        """
        try:
            version_info = self.common.version()
            self.logger.info(f"Odoo 版本: {version_info}")
            return version_info
        except Exception as e:
            self.logger.error(f"获取版本信息失败: {e}")
            raise

    def execute_kw(
        self,
        model: str,
        method: str,
        args: List = None,
        kwargs: Dict = None
    ) -> Any:
        """
        执行 Odoo 模型方法

        Args:
            model: 模型名称（如：'res.partner'）
            method: 方法名称（如：'search', 'read'）
            args: 位置参数列表
            kwargs: 关键字参数字典

        Returns:
            方法执行结果
        """
        if not self.uid:
            self.authenticate()

        args = args or []
        kwargs = kwargs or {}

        try:
            result = self.models.execute_kw(
                self.database,
                self.uid,
                self.password,
                model,
                method,
                args,
                kwargs
            )
            return result
        except Exception as e:
            self.logger.error(f"执行方法 {model}.{method} 失败: {e}")
            raise

    def search(
        self,
        model: str,
        domain: List = None,
        offset: int = 0,
        limit: Optional[int] = None,
        order: Optional[str] = None
    ) -> List[int]:
        """
        搜索记录 ID

        Args:
            model: 模型名称
            domain: 搜索域（如：[('name', '=', 'John')]）
            offset: 偏移量
            limit: 限制返回数量
            order: 排序规则（如：'name desc'）

        Returns:
            记录 ID 列表
        """
        domain = domain or []
        kwargs = {'offset': offset}

        if limit is not None:
            kwargs['limit'] = limit
        if order:
            kwargs['order'] = order

        return self.execute_kw(model, 'search', [domain], kwargs)

    def search_count(self, model: str, domain: List = None) -> int:
        """
        统计符合条件的记录数量

        Args:
            model: 模型名称
            domain: 搜索域

        Returns:
            记录数量
        """
        domain = domain or []
        return self.execute_kw(model, 'search_count', [domain])

    def read(
        self,
        model: str,
        ids: Union[int, List[int]],
        fields: Optional[List[str]] = None
    ) -> Union[Dict, List[Dict]]:
        """
        读取记录

        Args:
            model: 模型名称
            ids: 记录 ID 或 ID 列表
            fields: 要读取的字段列表（None 表示所有字段）

        Returns:
            记录字典或记录字典列表
        """
        if isinstance(ids, int):
            ids = [ids]
            single = True
        else:
            single = False

        kwargs = {}
        if fields:
            kwargs['fields'] = fields

        result = self.execute_kw(model, 'read', [ids], kwargs)

        return result[0] if (single and result) else result

    def search_read(
        self,
        model: str,
        domain: List = None,
        fields: Optional[List[str]] = None,
        offset: int = 0,
        limit: Optional[int] = None,
        order: Optional[str] = None
    ) -> List[Dict]:
        """
        搜索并读取记录（组合操作）

        Args:
            model: 模型名称
            domain: 搜索域
            fields: 要读取的字段列表
            offset: 偏移量
            limit: 限制返回数量
            order: 排序规则

        Returns:
            记录字典列表
        """
        domain = domain or []
        kwargs = {'offset': offset}

        if fields:
            kwargs['fields'] = fields
        if limit is not None:
            kwargs['limit'] = limit
        if order:
            kwargs['order'] = order

        return self.execute_kw(model, 'search_read', [domain], kwargs)

    def create(self, model: str, values: Dict) -> int:
        """
        创建记录

        Args:
            model: 模型名称
            values: 字段值字典

        Returns:
            新创建记录的 ID
        """
        return self.execute_kw(model, 'create', [values])

    def write(
        self,
        model: str,
        ids: Union[int, List[int]],
        values: Dict
    ) -> bool:
        """
        更新记录

        Args:
            model: 模型名称
            ids: 记录 ID 或 ID 列表
            values: 要更新的字段值字典

        Returns:
            操作是否成功
        """
        if isinstance(ids, int):
            ids = [ids]

        return self.execute_kw(model, 'write', [ids, values])

    def unlink(self, model: str, ids: Union[int, List[int]]) -> bool:
        """
        删除记录

        Args:
            model: 模型名称
            ids: 记录 ID 或 ID 列表

        Returns:
            操作是否成功
        """
        if isinstance(ids, int):
            ids = [ids]

        return self.execute_kw(model, 'unlink', [ids])

    def fields_get(
        self,
        model: str,
        fields: Optional[List[str]] = None,
        attributes: Optional[List[str]] = None
    ) -> Dict:
        """
        获取模型字段信息

        Args:
            model: 模型名称
            fields: 要获取信息的字段列表（None 表示所有字段）
            attributes: 要获取的属性列表（如：['string', 'type', 'required']）

        Returns:
            字段信息字典
        """
        args = []
        kwargs = {}

        if fields:
            kwargs['allfields'] = fields
        if attributes:
            kwargs['attributes'] = attributes

        return self.execute_kw(model, 'fields_get', args, kwargs)

    def name_get(self, model: str, ids: Union[int, List[int]]) -> List[tuple]:
        """
        获取记录的显示名称

        Args:
            model: 模型名称
            ids: 记录 ID 或 ID 列表

        Returns:
            [(id, name), ...] 格式的列表
        """
        if isinstance(ids, int):
            ids = [ids]

        return self.execute_kw(model, 'name_get', [ids])

    def name_search(
        self,
        model: str,
        name: str = '',
        domain: List = None,
        operator: str = 'ilike',
        limit: int = 100
    ) -> List[tuple]:
        """
        按名称搜索记录

        Args:
            model: 模型名称
            name: 搜索的名称
            domain: 额外的搜索域
            operator: 搜索操作符（'ilike', '=', 'like' 等）
            limit: 限制返回数量

        Returns:
            [(id, name), ...] 格式的列表
        """
        domain = domain or []

        return self.execute_kw(
            model,
            'name_search',
            [],
            {
                'name': name,
                'args': domain,
                'operator': operator,
                'limit': limit
            }
        )

    def call_method(
        self,
        model: str,
        method: str,
        record_ids: Optional[List[int]] = None,
        *args,
        **kwargs
    ) -> Any:
        """
        调用模型的自定义方法

        Args:
            model: 模型名称
            method: 方法名称
            record_ids: 记录 ID 列表（如果方法需要）
            *args: 其他位置参数
            **kwargs: 其他关键字参数

        Returns:
            方法执行结果
        """
        method_args = []
        if record_ids is not None:
            method_args.append(record_ids)
        method_args.extend(args)

        return self.execute_kw(model, method, method_args, kwargs)

    def get_metadata(self, model: str, ids: Union[int, List[int]]) -> List[Dict]:
        """
        获取记录的元数据（创建者、创建时间、修改者、修改时间等）

        Args:
            model: 模型名称
            ids: 记录 ID 或 ID 列表

        Returns:
            元数据字典列表
        """
        if isinstance(ids, int):
            ids = [ids]

        return self.execute_kw(model, 'get_metadata', [ids])

    def check_access_rights(
        self,
        model: str,
        operation: str,
        raise_exception: bool = False
    ) -> bool:
        """
        检查当前用户对模型的访问权限

        Args:
            model: 模型名称
            operation: 操作类型（'read', 'write', 'create', 'unlink'）
            raise_exception: 是否在无权限时抛出异常

        Returns:
            是否有权限
        """
        return self.execute_kw(
            model,
            'check_access_rights',
            [operation],
            {'raise_exception': raise_exception}
        )

    def __repr__(self) -> str:
        """对象的字符串表示"""
        return f"OdooClient(url='{self.url}', database='{self.database}', user='{self.username}')"

    def __enter__(self):
        """上下文管理器入口"""
        self.authenticate()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        pass
