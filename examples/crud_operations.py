"""
CRUD 操作示例
展示创建、读取、更新、删除记录的完整流程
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

    if not config.validate():
        print("❌ 配置无效，请检查 .env 文件")
        return

    print("=" * 60)
    print("Odoo RPC CRUD 操作示例")
    print("=" * 60)

    try:
        # 使用上下文管理器（自动认证）
        with OdooClient(**config.get_connection_params()) as client:

            # ============ CREATE（创建）============
            print("\n" + "=" * 60)
            print("1. 创建新合作伙伴")
            print("=" * 60)

            new_partner_data = {
                'name': '测试合作伙伴 - Python RPC',
                'email': 'test@example.com',
                'phone': '+86-138-0000-0000',
                'comment': '这是通过 Python RPC 创建的测试记录'
            }

            print(f"\n创建数据: {new_partner_data}")

            # 创建记录
            partner_id = client.create('res.partner', new_partner_data)
            print(f"\n✅ 成功创建合作伙伴，ID: {partner_id}")

            # ============ READ（读取）============
            print("\n" + "=" * 60)
            print("2. 读取刚创建的记录")
            print("=" * 60)

            # 读取记录
            partner = client.read('res.partner', partner_id)
            print(f"\n读取到的记录:")
            print(f"  ID: {partner['id']}")
            print(f"  姓名: {partner['name']}")
            print(f"  邮箱: {partner['email']}")
            print(f"  电话: {partner['phone']}")
            print(f"  备注: {partner.get('comment', 'N/A')}")

            # ============ UPDATE（更新）============
            print("\n" + "=" * 60)
            print("3. 更新记录")
            print("=" * 60)

            update_data = {
                'phone': '+86-138-1111-1111',
                'comment': '这条记录已被更新'
            }

            print(f"\n更新数据: {update_data}")

            # 更新记录
            success = client.write('res.partner', partner_id, update_data)
            print(f"\n✅ 更新{'成功' if success else '失败'}")

            # 再次读取验证更新
            partner = client.read('res.partner', partner_id, fields=['name', 'phone', 'comment'])
            print(f"\n更新后的记录:")
            print(f"  姓名: {partner['name']}")
            print(f"  电话: {partner['phone']}")
            print(f"  备注: {partner.get('comment', 'N/A')}")

            # ============ SEARCH（搜索）============
            print("\n" + "=" * 60)
            print("4. 搜索记录")
            print("=" * 60)

            # 搜索包含 "测试" 的合作伙伴
            domain = [('name', 'ilike', '测试')]
            test_partner_ids = client.search('res.partner', domain=domain)
            print(f"\n找到 {len(test_partner_ids)} 个包含'测试'的合作伙伴")

            # 使用 search_read 获取详细信息
            test_partners = client.search_read(
                'res.partner',
                domain=domain,
                fields=['name', 'email', 'phone'],
                limit=10
            )

            print("\n搜索结果:")
            for p in test_partners:
                print(f"  - {p['name']} (ID: {p['id']})")

            # ============ DELETE（删除）============
            print("\n" + "=" * 60)
            print("5. 删除测试记录")
            print("=" * 60)

            # 询问用户是否删除
            print(f"\n是否删除刚创建的测试记录 (ID: {partner_id})？")
            print("警告：这将永久删除记录！")
            choice = input("输入 'yes' 确认删除，其他键取消: ").strip().lower()

            if choice == 'yes':
                success = client.unlink('res.partner', partner_id)
                print(f"\n✅ 删除{'成功' if success else '失败'}")

                # 验证删除
                remaining = client.search('res.partner', domain=[('id', '=', partner_id)])
                if not remaining:
                    print("✅ 确认：记录已被删除")
                else:
                    print("⚠️  警告：记录似乎还存在")
            else:
                print("\n⏭️  跳过删除操作，记录保留")

            print("\n" + "=" * 60)
            print("✅ CRUD 操作示例完成！")
            print("=" * 60)

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
