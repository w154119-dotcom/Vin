#!/usr/bin/env python3
"""
快速测试 Odoo 连接
"""

import sys
from pathlib import Path

# 添加项目路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root / 'src'))

from odoo_client import OdooClient
from odoo_client.config import Config, setup_logging


def main():
    print("=" * 60)
    print("测试 Odoo RPC 连接")
    print("=" * 60)

    # 设置日志
    setup_logging('INFO')

    # 加载配置
    config = Config()

    # 显示配置（不显示密码）
    print("\n配置信息:")
    for key, value in config.to_dict().items():
        print(f"  {key}: {value}")

    # 验证配置
    if not config.validate():
        print("\n❌ 配置无效！请检查 .env 文件")
        return 1

    print("\n正在连接到 Odoo...")

    try:
        # 创建客户端
        client = OdooClient(**config.get_connection_params())

        # 认证
        uid = client.authenticate()
        print(f"\n✅ 连接成功！")
        print(f"   用户 ID: {uid}")

        # 获取版本信息
        version = client.get_version()
        print(f"\n📌 服务器信息:")
        print(f"   版本: {version.get('server_version', 'N/A')}")
        print(f"   系列: {version.get('server_serie', 'N/A')}")
        print(f"   协议版本: {version.get('protocol_version', 'N/A')}")

        # 获取当前用户信息
        user_info = client.read('res.users', uid, fields=['name', 'login', 'lang'])
        print(f"\n👤 当前用户:")
        print(f"   姓名: {user_info.get('name', 'N/A')}")
        print(f"   登录名: {user_info.get('login', 'N/A')}")
        print(f"   语言: {user_info.get('lang', 'N/A')}")

        # 测试基本查询
        partner_count = client.search_count('res.partner')
        print(f"\n📊 数据库统计:")
        print(f"   合作伙伴数量: {partner_count}")

        print("\n" + "=" * 60)
        print("✅ 所有测试通过！Odoo RPC 客户端工作正常。")
        print("=" * 60)

        return 0

    except Exception as e:
        print(f"\n❌ 连接失败: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
