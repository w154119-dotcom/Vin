"""
基础使用示例
展示如何连接 Odoo 并执行基本操作
"""

import sys
from pathlib import Path

# 添加项目路径到 sys.path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / 'src'))

from odoo_client import OdooClient
from odoo_client.config import Config, setup_logging


def main():
    # 设置日志
    setup_logging('INFO')

    # 加载配置
    config = Config()

    # 验证配置
    if not config.validate():
        print("❌ 配置无效，请检查 .env 文件")
        return

    print("=" * 60)
    print("Odoo RPC 基础使用示例")
    print("=" * 60)

    try:
        # 方式 1: 直接创建客户端
        client = OdooClient(**config.get_connection_params())

        # 认证
        uid = client.authenticate()
        print(f"\n✅ 认证成功！用户 ID: {uid}")

        # 获取版本信息
        version = client.get_version()
        print(f"\n📌 Odoo 版本信息:")
        print(f"   服务器版本: {version.get('server_version', 'N/A')}")
        print(f"   协议版本: {version.get('protocol_version', 'N/A')}")

        # 示例 1: 搜索合作伙伴
        print("\n" + "=" * 60)
        print("示例 1: 搜索合作伙伴（res.partner）")
        print("=" * 60)

        # 搜索前 5 个合作伙伴
        partner_ids = client.search('res.partner', limit=5)
        print(f"找到合作伙伴 ID: {partner_ids}")

        # 读取合作伙伴信息
        if partner_ids:
            partners = client.read(
                'res.partner',
                partner_ids,
                fields=['name', 'email', 'phone', 'country_id']
            )

            print("\n合作伙伴信息:")
            for partner in partners:
                print(f"\n  📇 ID: {partner['id']}")
                print(f"     姓名: {partner.get('name', 'N/A')}")
                print(f"     邮箱: {partner.get('email', 'N/A')}")
                print(f"     电话: {partner.get('phone', 'N/A')}")
                if partner.get('country_id'):
                    print(f"     国家: {partner['country_id'][1]}")

        # 示例 2: 统计记录数量
        print("\n" + "=" * 60)
        print("示例 2: 统计记录数量")
        print("=" * 60)

        total_partners = client.search_count('res.partner')
        print(f"合作伙伴总数: {total_partners}")

        total_users = client.search_count('res.users')
        print(f"用户总数: {total_users}")

        # 示例 3: 使用 search_read（组合操作）
        print("\n" + "=" * 60)
        print("示例 3: 使用 search_read 查询用户")
        print("=" * 60)

        users = client.search_read(
            'res.users',
            domain=[('active', '=', True)],
            fields=['name', 'login', 'email'],
            limit=5
        )

        print(f"\n活跃用户列表 (前 5 个):")
        for user in users:
            print(f"\n  👤 {user.get('name', 'N/A')}")
            print(f"     登录名: {user.get('login', 'N/A')}")
            print(f"     邮箱: {user.get('email', 'N/A')}")

        print("\n" + "=" * 60)
        print("✅ 示例执行完成！")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
