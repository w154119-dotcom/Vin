# Odoo RPC 客户端使用文档

## 目录

- [快速开始](#快速开始)
- [配置说明](#配置说明)
- [基本操作](#基本操作)
- [CRUD 操作](#crud-操作)
- [高级功能](#高级功能)
- [常见问题](#常见问题)
- [最佳实践](#最佳实践)

---

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并填入你的 Odoo 连接信息：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```env
ODOO_URL=office.onespace.hk
ODOO_PROTOCOL=https
ODOO_DATABASE=odoo
ODOO_USERNAME=vincent
ODOO_PASSWORD=your_password_here
LOG_LEVEL=INFO
```

### 3. 运行示例

```bash
# 基础使用示例
python examples/basic_usage.py

# CRUD 操作示例
python examples/crud_operations.py

# 高级功能示例
python examples/advanced_usage.py
```

---

## 配置说明

### 环境变量

| 变量名 | 说明 | 默认值 | 必填 |
|--------|------|--------|------|
| `ODOO_URL` | Odoo 服务器地址 | `localhost:8069` | ✅ |
| `ODOO_PROTOCOL` | 协议（http/https） | `https` | ❌ |
| `ODOO_DATABASE` | 数据库名称 | `odoo` | ✅ |
| `ODOO_USERNAME` | 用户名 | - | ✅ |
| `ODOO_PASSWORD` | 密码或 API Key | - | ✅ |
| `LOG_LEVEL` | 日志级别 | `INFO` | ❌ |

### 使用配置类

```python
from odoo_client.config import Config, setup_logging

# 设置日志
setup_logging('INFO')

# 加载配置
config = Config()

# 验证配置
if config.validate():
    # 获取连接参数
    params = config.get_connection_params()
```

---

## 基本操作

### 创建客户端并认证

#### 方式 1: 手动认证

```python
from odoo_client import OdooClient

client = OdooClient(
    url='office.onespace.hk',
    database='odoo',
    username='vincent',
    password='your_password',
    protocol='https'
)

# 认证
uid = client.authenticate()
print(f"用户 ID: {uid}")
```

#### 方式 2: 使用配置类

```python
from odoo_client import OdooClient
from odoo_client.config import Config

config = Config()
client = OdooClient(**config.get_connection_params())
client.authenticate()
```

#### 方式 3: 使用上下文管理器（推荐）

```python
from odoo_client import OdooClient
from odoo_client.config import Config

config = Config()

with OdooClient(**config.get_connection_params()) as client:
    # 自动认证
    # 在这里执行操作
    pass
```

### 获取版本信息

```python
version = client.get_version()
print(f"Odoo 版本: {version['server_version']}")
```

---

## CRUD 操作

### Create（创建）

```python
# 创建新记录
new_partner = {
    'name': '张三',
    'email': 'zhangsan@example.com',
    'phone': '+86-138-0000-0000'
}

partner_id = client.create('res.partner', new_partner)
print(f"创建成功，ID: {partner_id}")
```

### Read（读取）

```python
# 读取单个记录
partner = client.read('res.partner', partner_id)
print(partner)

# 读取多个记录
partners = client.read('res.partner', [1, 2, 3])

# 只读取特定字段
partner = client.read(
    'res.partner',
    partner_id,
    fields=['name', 'email', 'phone']
)
```

### Update（更新）

```python
# 更新单个记录
client.write('res.partner', partner_id, {
    'phone': '+86-138-1111-1111'
})

# 批量更新
client.write('res.partner', [1, 2, 3], {
    'active': True
})
```

### Delete（删除）

```python
# 删除单个记录
client.unlink('res.partner', partner_id)

# 批量删除
client.unlink('res.partner', [1, 2, 3])
```

---

## 搜索操作

### Search（搜索 ID）

```python
# 搜索所有记录
all_ids = client.search('res.partner')

# 带条件搜索
partner_ids = client.search(
    'res.partner',
    domain=[('email', '!=', False)],
    limit=10
)

# 带排序
partner_ids = client.search(
    'res.partner',
    domain=[('active', '=', True)],
    order='name desc',
    limit=20,
    offset=0
)
```

### Search Count（统计）

```python
# 统计所有记录
total = client.search_count('res.partner')

# 统计符合条件的记录
active_count = client.search_count(
    'res.partner',
    domain=[('active', '=', True)]
)
```

### Search Read（搜索并读取）

```python
# 组合操作：搜索并读取
partners = client.search_read(
    'res.partner',
    domain=[('email', '!=', False)],
    fields=['name', 'email', 'phone'],
    limit=10,
    order='name'
)

for partner in partners:
    print(f"{partner['name']}: {partner['email']}")
```

### 搜索域（Domain）语法

```python
# 简单条件
domain = [('name', '=', '张三')]

# 多个条件（AND）
domain = [
    ('active', '=', True),
    ('email', '!=', False)
]

# OR 条件
domain = [
    '|',  # OR 操作符
    ('email', '!=', False),
    ('phone', '!=', False)
]

# 复杂组合
domain = [
    '&',  # AND 操作符
    ('active', '=', True),
    '|',  # OR 操作符
    ('email', '!=', False),
    ('phone', '!=', False)
]

# 常用操作符
# =, !=, >, >=, <, <=
# like, ilike, not like, not ilike
# in, not in
# child_of, parent_of
```

---

## 高级功能

### 获取字段信息

```python
# 获取所有字段信息
fields_info = client.fields_get('res.partner')

# 获取特定字段
fields_info = client.fields_get(
    'res.partner',
    fields=['name', 'email'],
    attributes=['string', 'type', 'required']
)

for field, info in fields_info.items():
    print(f"{field}: {info['string']} ({info['type']})")
```

### Name Get / Name Search

```python
# 获取显示名称
names = client.name_get('res.partner', [1, 2, 3])
# 返回: [(1, '张三'), (2, '李四'), (3, '王五')]

# 按名称搜索
results = client.name_search(
    'res.partner',
    name='张',
    limit=10
)
# 返回: [(1, '张三'), (10, '张四'), ...]
```

### 获取元数据

```python
# 获取创建/修改信息
metadata = client.get_metadata('res.partner', [1, 2, 3])

for meta in metadata:
    print(f"记录 {meta['id']}:")
    print(f"  创建者: {meta['create_uid']}")
    print(f"  创建时间: {meta['create_date']}")
    print(f"  修改者: {meta['write_uid']}")
    print(f"  修改时间: {meta['write_date']}")
```

### 检查访问权限

```python
# 检查读权限
can_read = client.check_access_rights('res.partner', 'read')

# 检查写权限
can_write = client.check_access_rights('res.partner', 'write')

# 检查创建权限
can_create = client.check_access_rights('res.partner', 'create')

# 检查删除权限
can_delete = client.check_access_rights('res.partner', 'unlink')
```

### 调用自定义方法

```python
# 调用不带参数的方法
result = client.call_method('res.partner', 'custom_method')

# 调用带记录 ID 的方法
result = client.call_method(
    'res.partner',
    'action_confirm',
    record_ids=[1, 2, 3]
)

# 调用带额外参数的方法
result = client.call_method(
    'res.partner',
    'send_email',
    record_ids=[partner_id],
    'subject text',
    template_id=5
)

# 使用 execute_kw 调用任意方法
result = client.execute_kw(
    'res.partner',
    'method_name',
    [arg1, arg2],
    {'kwarg1': value1, 'kwarg2': value2}
)
```

---

## 常见使用场景

### 1. 查询销售订单

```python
# 查询本月的销售订单
from datetime import datetime

orders = client.search_read(
    'sale.order',
    domain=[
        ('date_order', '>=', '2024-01-01'),
        ('state', 'in', ['sale', 'done'])
    ],
    fields=['name', 'partner_id', 'amount_total', 'state'],
    order='date_order desc'
)

for order in orders:
    print(f"订单: {order['name']}")
    print(f"客户: {order['partner_id'][1]}")
    print(f"金额: {order['amount_total']}")
    print(f"状态: {order['state']}")
    print("-" * 40)
```

### 2. 创建销售订单

```python
# 创建销售订单
order_data = {
    'partner_id': partner_id,
    'date_order': datetime.now().strftime('%Y-%m-%d'),
    'order_line': [(0, 0, {
        'product_id': product_id,
        'product_uom_qty': 5,
        'price_unit': 100.0
    })]
}

order_id = client.create('sale.order', order_data)
print(f"订单创建成功: {order_id}")
```

### 3. 批量导入数据

```python
# 批量创建合作伙伴
partners_data = [
    {'name': '客户A', 'email': 'a@example.com'},
    {'name': '客户B', 'email': 'b@example.com'},
    {'name': '客户C', 'email': 'c@example.com'}
]

created_ids = []
for data in partners_data:
    partner_id = client.create('res.partner', data)
    created_ids.append(partner_id)

print(f"创建了 {len(created_ids)} 个合作伙伴")
```

### 4. 数据导出

```python
# 导出所有客户数据
partners = client.search_read(
    'res.partner',
    domain=[('customer_rank', '>', 0)],
    fields=['name', 'email', 'phone', 'country_id']
)

# 保存为 CSV
import csv

with open('partners_export.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['name', 'email', 'phone', 'country'])
    writer.writeheader()

    for partner in partners:
        writer.writerow({
            'name': partner['name'],
            'email': partner.get('email', ''),
            'phone': partner.get('phone', ''),
            'country': partner['country_id'][1] if partner.get('country_id') else ''
        })

print(f"导出了 {len(partners)} 个客户")
```

---

## 常见问题

### Q: 认证失败怎么办？

**A:** 检查以下内容：
1. URL 是否正确（不要包含 `/web` 等路径）
2. 数据库名称是否正确
3. 用户名和密码是否正确
4. 是否使用了 API Key（推荐使用 API Key 而不是密码）

### Q: 如何生成 API Key？

**A:** 在 Odoo 界面：
1. 进入"设置" → "用户"
2. 选择你的用户
3. 点击"账户安全" → "新建 API 密钥"
4. 复制生成的 API Key 并在 `.env` 中替换密码

### Q: 如何处理关系字段？

**A:** Many2one 字段：
```python
# 读取时返回 [id, name] 格式
partner = client.read('sale.order', order_id, fields=['partner_id'])
# partner['partner_id'] = [5, '张三']

# 创建/更新时只需 ID
client.write('sale.order', order_id, {'partner_id': 5})
```

One2many/Many2many 字段：
```python
# 创建时使用特殊语法
order_data = {
    'partner_id': partner_id,
    'order_line': [
        (0, 0, {'product_id': 1, 'product_uom_qty': 5}),  # 创建新行
        (0, 0, {'product_id': 2, 'product_uom_qty': 3})
    ]
}

# 更新时
client.write('sale.order', order_id, {
    'order_line': [
        (1, line_id, {'product_uom_qty': 10}),  # 更新现有行
        (2, line_id, 0),  # 删除行
        (0, 0, {'product_id': 3, 'product_uom_qty': 2})  # 添加新行
    ]
})
```

### Q: 如何调试？

**A:** 启用详细日志：
```python
from odoo_client.config import setup_logging

setup_logging('DEBUG')
```

### Q: 性能优化建议？

**A:**
1. 使用 `search_read` 而不是分别调用 `search` 和 `read`
2. 只查询需要的字段
3. 使用 `limit` 限制返回数量
4. 批量操作而不是循环单个操作
5. 缓存不常变化的数据

---

## 最佳实践

### 1. 使用上下文管理器

```python
with OdooClient(**config.get_connection_params()) as client:
    # 操作
    pass
```

### 2. 错误处理

```python
try:
    partner_id = client.create('res.partner', data)
except Exception as e:
    print(f"创建失败: {e}")
    # 处理错误
```

### 3. 只查询需要的字段

```python
# ❌ 不推荐：查询所有字段
partners = client.search_read('res.partner', domain, limit=100)

# ✅ 推荐：只查询需要的字段
partners = client.search_read(
    'res.partner',
    domain,
    fields=['name', 'email'],
    limit=100
)
```

### 4. 批量操作

```python
# ❌ 不推荐：循环单个更新
for partner_id in partner_ids:
    client.write('res.partner', partner_id, {'active': True})

# ✅ 推荐：批量更新
client.write('res.partner', partner_ids, {'active': True})
```

### 5. 使用环境变量保护敏感信息

```python
# ❌ 不推荐：硬编码密码
client = OdooClient(
    url='...',
    database='...',
    username='...',
    password='hardcoded_password'  # 不安全！
)

# ✅ 推荐：使用配置类
config = Config()
client = OdooClient(**config.get_connection_params())
```

### 6. 记录日志

```python
import logging

logger = logging.getLogger(__name__)

try:
    result = client.create('res.partner', data)
    logger.info(f"成功创建合作伙伴: {result}")
except Exception as e:
    logger.error(f"创建合作伙伴失败: {e}")
```

---

## 更多资源

- [Odoo 官方文档](https://www.odoo.com/documentation/)
- [Odoo External API 文档](https://www.odoo.com/documentation/16.0/developer/misc/api/odoo.html)
- [示例代码](../examples/)

---

**遇到问题？** 请检查日志输出或查看 Odoo 官方文档。
