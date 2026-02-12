"""
高级用法示例
展示字段信息获取、自定义方法调用、元数据等高级功能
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
    print("Odoo RPC 高级用法示例")
    print("=" * 60)

    try:
        with OdooClient(**config.get_connection_params()) as client:

            # ============ 获取字段信息 ============
            print("\n" + "=" * 60)
            print("1. 获取模型字段信息")
            print("=" * 60)

            # 获取 res.partner 的部分字段信息
            fields_info = client.fields_get(
                'res.partner',
                fields=['name', 'email', 'phone', 'country_id'],
                attributes=['string', 'type', 'required', 'help']
            )

            print("\nres.partner 字段信息:")
            for field_name, field_info in fields_info.items():
                print(f"\n  📋 {field_name}:")
                print(f"     标签: {field_info.get('string', 'N/A')}")
                print(f"     类型: {field_info.get('type', 'N/A')}")
                print(f"     必填: {field_info.get('required', False)}")
                if field_info.get('help'):
                    print(f"     说明: {field_info['help']}")

            # ============ name_get 和 name_search ============
            print("\n" + "=" * 60)
            print("2. 使用 name_get 和 name_search")
            print("=" * 60)

            # 按名称搜索
            results = client.name_search(
                'res.partner',
                name='',
                limit=5
            )

            print("\nname_search 结果 (前 5 个):")
            for rec_id, rec_name in results:
                print(f"  - ID: {rec_id}, 名称: {rec_name}")

            # 获取特定记录的显示名称
            if results:
                record_ids = [r[0] for r in results[:3]]
                names = client.name_get('res.partner', record_ids)
                print(f"\nname_get 结果:")
                for rec_id, rec_name in names:
                    print(f"  - ID: {rec_id}, 名称: {rec_name}")

            # ============ 获取元数据 ============
            print("\n" + "=" * 60)
            print("3. 获取记录元数据")
            print("=" * 60)

            # 搜索一些记录
            partner_ids = client.search('res.partner', limit=3)

            if partner_ids:
                metadata = client.get_metadata('res.partner', partner_ids)

                print("\n记录元数据:")
                for meta in metadata:
                    print(f"\n  📊 记录 ID: {meta['id']}")
                    print(f"     创建者: {meta.get('create_uid', ['N/A'])[1] if meta.get('create_uid') else 'N/A'}")
                    print(f"     创建时间: {meta.get('create_date', 'N/A')}")
                    print(f"     修改者: {meta.get('write_uid', ['N/A'])[1] if meta.get('write_uid') else 'N/A'}")
                    print(f"     修改时间: {meta.get('write_date', 'N/A')}")

            # ============ 检查访问权限 ============
            print("\n" + "=" * 60)
            print("4. 检查访问权限")
            print("=" * 60)

            models_to_check = ['res.partner', 'res.users', 'ir.model']
            operations = ['read', 'write', 'create', 'unlink']

            print("\n访问权限检查:")
            for model in models_to_check:
                print(f"\n  🔒 {model}:")
                for operation in operations:
                    try:
                        has_access = client.check_access_rights(model, operation)
                        status = "✅" if has_access else "❌"
                        print(f"     {status} {operation}")
                    except Exception as e:
                        print(f"     ❌ {operation} (错误: {e})")

            # ============ 复杂搜索域 ============
            print("\n" + "=" * 60)
            print("5. 使用复杂搜索域")
            print("=" * 60)

            # 组合条件搜索
            domain = [
                '|',  # OR 操作符
                ('email', '!=', False),
                ('phone', '!=', False)
            ]

            partners_with_contact = client.search_read(
                'res.partner',
                domain=domain,
                fields=['name', 'email', 'phone'],
                limit=5
            )

            print("\n有联系方式的合作伙伴:")
            for partner in partners_with_contact:
                print(f"\n  📧 {partner['name']}")
                if partner.get('email'):
                    print(f"     邮箱: {partner['email']}")
                if partner.get('phone'):
                    print(f"     电话: {partner['phone']}")

            # ============ 批量操作 ============
            print("\n" + "=" * 60)
            print("6. 批量读取记录")
            print("=" * 60)

            # 获取多个记录
            partner_ids = client.search('res.partner', limit=10)

            if partner_ids:
                partners = client.read(
                    'res.partner',
                    partner_ids,
                    fields=['name', 'company_type']
                )

                # 统计公司和个人数量
                companies = [p for p in partners if p.get('company_type') == 'company']
                persons = [p for p in partners if p.get('company_type') == 'person']

                print(f"\n统计 (前 {len(partner_ids)} 个记录):")
                print(f"  公司数量: {len(companies)}")
                print(f"  个人数量: {len(persons)}")

            # ============ 调用自定义方法示例 ============
            print("\n" + "=" * 60)
            print("7. 调用模型方法")
            print("=" * 60)

            # 获取当前登录用户信息
            try:
                # 调用 res.users 的方法
                user_context = client.execute_kw(
                    'res.users',
                    'context_get',
                    []
                )
                print(f"\n用户上下文: {user_context}")
            except Exception as e:
                print(f"\n⚠️  获取用户上下文失败: {e}")

            # 获取当前用户信息
            current_user = client.read(
                'res.users',
                client.uid,
                fields=['name', 'login', 'lang', 'tz']
            )

            print(f"\n当前登录用户信息:")
            print(f"  用户名: {current_user.get('name', 'N/A')}")
            print(f"  登录名: {current_user.get('login', 'N/A')}")
            print(f"  语言: {current_user.get('lang', 'N/A')}")
            print(f"  时区: {current_user.get('tz', 'N/A')}")

            print("\n" + "=" * 60)
            print("✅ 高级用法示例完成！")
            print("=" * 60)

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
