# Vin - Odoo RPC 客户端工具包

> 功能完善的 Python Odoo XML-RPC 客户端，提供简洁的 API 用于与 Odoo 服务器交互

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## ✨ 特性

- 🚀 **简单易用** - 提供直观的 API，轻松连接和操作 Odoo
- 🔒 **安全可靠** - 支持环境变量配置，保护敏感信息
- 📦 **功能完整** - 支持完整的 CRUD 操作和高级功能
- 🎯 **类型友好** - 清晰的方法签名和返回类型
- 📚 **文档详尽** - 提供完整的使用文档和示例代码
- ⚡ **零依赖** - 仅使用 Python 标准库，无需额外依赖

## 📋 目录

- [快速开始](#快速开始)
- [功能特性](#功能特性)
- [安装](#安装)
- [配置](#配置)
- [基本使用](#基本使用)
- [高级功能](#高级功能)
- [示例代码](#示例代码)
- [文档](#文档)
- [项目结构](#项目结构)
- [贡献](#贡献)
- [许可证](#许可证)

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone <repository-url>
cd Vin
```

### 2. 配置连接信息

复制环境变量模板并填入你的 Odoo 连接信息：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```env
ODOO_URL=office.onespace.hk
ODOO_PROTOCOL=https
ODOO_DATABASE=odoo
ODOO_USERNAME=vincent
ODOO_PASSWORD=your_password_or_api_key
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

## 🎯 功能特性

### 核心功能

- ✅ **用户认证** - 安全的用户身份验证
- ✅ **CRUD 操作** - 创建、读取、更新、删除记录
- ✅ **搜索功能** - 强大的搜索和过滤
- ✅ **批量操作** - 高效的批量数据处理
- ✅ **关系字段** - 完整支持 Many2one、One2many、Many2many
- ✅ **自定义方法** - 调用 Odoo 模型的任意方法

### 高级功能

- 🔍 **字段信息** - 获取模型字段的元数据
- 📊 **记录统计** - search_count 快速统计
- 🔐 **权限检查** - 检查用户对模型的访问权限
- 📝 **元数据查询** - 获取记录的创建/修改信息
- 🏷️ **名称搜索** - name_search 和 name_get 支持
- ⚙️ **上下文管理** - 支持 Python 上下文管理器

## 📦 安装

### 要求

- Python 3.7+
- 访问 Odoo 服务器的网络连接

### 依赖

本项目仅使用 Python 标准库，无需安装额外依赖即可运行。

如需安装可选依赖（用于开发或增强功能）：

```bash
# 安装基础依赖（可选）
pip install -r requirements.txt

# 安装开发依赖（可选）
pip install -r requirements-dev.txt
```

## ⚙️ 配置

### 环境变量

在 `.env` 文件中配置以下变量：

| 变量名 | 说明 | 必填 | 默认值 |
|--------|------|------|--------|
| `ODOO_URL` | Odoo 服务器地址 | ✅ | - |
| `ODOO_PROTOCOL` | 协议（http/https） | ❌ | `https` |
| `ODOO_DATABASE` | 数据库名称 | ✅ | - |
| `ODOO_USERNAME` | 用户名 | ✅ | - |
| `ODOO_PASSWORD` | 密码或 API Key | ✅ | - |
| `LOG_LEVEL` | 日志级别 | ❌ | `INFO` |

### 安全建议

- 🔑 **使用 API Key** - 推荐使用 API Key 而不是密码
- 🚫 **不要提交 .env** - `.env` 文件已在 `.gitignore` 中
- 🔒 **限制权限** - 为 API 用户分配最小必要权限

## 💻 基本使用

### 连接到 Odoo

```python
from odoo_client import OdooClient
from odoo_client.config import Config, setup_logging

# 设置日志
setup_logging('INFO')

# 加载配置
config = Config()

# 创建客户端并连接
with OdooClient(**config.get_connection_params()) as client:
    # 获取版本信息
    version = client.get_version()
    print(f"Odoo 版本: {version['server_version']}")
```

### CRUD 操作

```python
# 创建记录
partner_id = client.create('res.partner', {
    'name': '张三',
    'email': 'zhangsan@example.com'
})

# 读取记录
partner = client.read('res.partner', partner_id, fields=['name', 'email'])

# 更新记录
client.write('res.partner', partner_id, {
    'phone': '+86-138-0000-0000'
})

# 删除记录
client.unlink('res.partner', partner_id)
```

### 搜索数据

```python
# 搜索记录
partner_ids = client.search(
    'res.partner',
    domain=[('email', '!=', False)],
    limit=10
)

# 搜索并读取（组合操作）
partners = client.search_read(
    'res.partner',
    domain=[('active', '=', True)],
    fields=['name', 'email', 'phone'],
    limit=10,
    order='name'
)

# 统计记录数量
count = client.search_count('res.partner', domain=[('customer_rank', '>', 0)])
```

## 🔥 高级功能

### 复杂搜索域

```python
# OR 条件
domain = [
    '|',  # OR 操作符
    ('email', '!=', False),
    ('phone', '!=', False)
]

# AND + OR 组合
domain = [
    '&',  # AND
    ('active', '=', True),
    '|',  # OR
    ('customer_rank', '>', 0),
    ('supplier_rank', '>', 0)
]

partners = client.search_read('res.partner', domain=domain)
```

### 调用自定义方法

```python
# 调用模型方法
result = client.call_method(
    'sale.order',
    'action_confirm',
    record_ids=[order_id]
)

# 使用 execute_kw 调用任意方法
result = client.execute_kw(
    'res.partner',
    'custom_method',
    [arg1, arg2],
    {'kwarg1': value1}
)
```

### 获取字段信息

```python
# 获取模型字段信息
fields_info = client.fields_get(
    'res.partner',
    fields=['name', 'email'],
    attributes=['string', 'type', 'required']
)

for field, info in fields_info.items():
    print(f"{field}: {info['string']} ({info['type']})")
```

### 权限检查

```python
# 检查访问权限
can_read = client.check_access_rights('res.partner', 'read')
can_write = client.check_access_rights('res.partner', 'write')
can_create = client.check_access_rights('res.partner', 'create')
can_delete = client.check_access_rights('res.partner', 'unlink')
```

## 📚 示例代码

项目包含三个完整的示例文件：

### 1. 基础使用 (`examples/basic_usage.py`)

演示：
- 连接和认证
- 获取版本信息
- 基本的搜索和读取操作
- 使用 search_read

### 2. CRUD 操作 (`examples/crud_operations.py`)

演示：
- 创建记录
- 读取记录
- 更新记录
- 搜索记录
- 删除记录

### 3. 高级功能 (`examples/advanced_usage.py`)

演示：
- 获取字段信息
- name_get 和 name_search
- 获取记录元数据
- 检查访问权限
- 复杂搜索域
- 批量操作
- 调用自定义方法

运行示例：

```bash
python examples/basic_usage.py
python examples/crud_operations.py
python examples/advanced_usage.py
```

## 📖 文档

- [详细使用文档](docs/USAGE.md) - 完整的 API 文档和使用指南
- [AI 助手指南](CLAUDE.md) - 项目开发规范和约定

## 📁 项目结构

```
Vin/
├── src/                        # 源代码
│   └── odoo_client/           # Odoo 客户端包
│       ├── __init__.py        # 包初始化
│       ├── client.py          # 核心客户端类
│       └── config.py          # 配置管理
├── examples/                   # 示例代码
│   ├── basic_usage.py         # 基础使用示例
│   ├── crud_operations.py     # CRUD 操作示例
│   └── advanced_usage.py      # 高级功能示例
├── docs/                       # 文档
│   └── USAGE.md               # 使用文档
├── tests/                      # 测试文件（待添加）
├── .env.example               # 环境变量模板
├── .env                       # 环境变量（不提交到 git）
├── .gitignore                 # Git 忽略文件
├── requirements.txt           # Python 依赖
├── requirements-dev.txt       # 开发依赖
├── CLAUDE.md                  # AI 助手开发指南
└── README.md                  # 项目说明（本文件）
```

## 🎓 常见使用场景

### 批量导入数据

```python
import csv

with open('data.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        client.create('res.partner', {
            'name': row['name'],
            'email': row['email']
        })
```

### 导出数据

```python
partners = client.search_read(
    'res.partner',
    domain=[('customer_rank', '>', 0)],
    fields=['name', 'email', 'phone']
)

with open('export.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['name', 'email', 'phone'])
    writer.writeheader()
    writer.writerows(partners)
```

### 自动化业务流程

```python
# 自动确认销售订单
draft_orders = client.search('sale.order', domain=[('state', '=', 'draft')])

for order_id in draft_orders:
    client.call_method('sale.order', 'action_confirm', record_ids=[order_id])
    print(f"订单 {order_id} 已确认")
```

## 🤝 贡献

欢迎贡献代码、报告问题或提出建议！

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 🔗 相关链接

- [Odoo 官方网站](https://www.odoo.com/)
- [Odoo 开发文档](https://www.odoo.com/documentation/)
- [Odoo External API](https://www.odoo.com/documentation/16.0/developer/misc/api/odoo.html)

## 💡 技术支持

如有问题或需要帮助，请：

1. 查看[使用文档](docs/USAGE.md)
2. 运行示例代码了解用法
3. 查看 Odoo 官方文档
4. 提交 Issue

---

**Made with ❤️ for Odoo developers**
