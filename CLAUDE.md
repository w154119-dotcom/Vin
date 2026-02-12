# CLAUDE.md - AI 助手开发指南

> 本文档为 AI 助手（如 Claude）提供关于 Vin 项目的全面指导，包括代码库结构、开发工作流程和关键约定。

## 📋 目录

- [项目概述](#项目概述)
- [代码库结构](#代码库结构)
- [开发环境设置](#开发环境设置)
- [开发工作流程](#开发工作流程)
- [编码规范与约定](#编码规范与约定)
- [Git 工作流程](#git-工作流程)
- [测试策略](#测试策略)
- [文档规范](#文档规范)
- [常见任务](#常见任务)
- [故障排除](#故障排除)

---

## 项目概述

### 当前状态

**Vin** 是一个新初始化的项目，目前处于早期开发阶段。

- **项目名称**: Vin
- **初始化时间**: 2026年2月12日
- **当前版本**: 初始化阶段
- **开发分支**: `claude/add-claude-documentation-oJSw9`
- **主分支**: `main`

### 项目目标

> ⚠️ **待定义**: 项目的具体目标和用途尚未在文档中明确说明。需要与项目所有者确认。

### 技术栈

> ⚠️ **待定义**: 技术栈尚未确定。建议在开始开发前确定以下内容：
> - 编程语言（Python, JavaScript/TypeScript, Go, Rust 等）
> - 框架和库
> - 构建工具
> - 包管理器

---

## 代码库结构

### 当前目录结构

```
Vin/
├── .git/                 # Git 版本控制目录
├── README.md            # 项目说明文档
└── CLAUDE.md            # AI 助手开发指南（本文档）
```

### 建议的目录结构

根据项目类型，建议采用以下目录结构之一：

#### 选项 A: Web 应用程序（Node.js/TypeScript）

```
Vin/
├── src/                 # 源代码目录
│   ├── components/      # React/Vue 组件（如适用）
│   ├── utils/          # 工具函数
│   ├── services/       # 服务层
│   ├── models/         # 数据模型
│   └── index.ts        # 入口文件
├── tests/              # 测试文件
├── docs/               # 项目文档
├── .github/            # GitHub 工作流和配置
│   └── workflows/      # CI/CD 配置
├── package.json        # 依赖管理
├── tsconfig.json       # TypeScript 配置
├── .gitignore          # Git 忽略文件
├── README.md           # 项目说明
└── CLAUDE.md           # AI 助手指南
```

#### 选项 B: Python 项目

```
Vin/
├── src/                # 源代码目录
│   └── vin/           # 主模块
│       ├── __init__.py
│       ├── core/      # 核心功能
│       └── utils/     # 工具函数
├── tests/             # 测试文件
├── docs/              # 文档
├── requirements.txt   # 依赖列表
├── setup.py          # 安装配置
├── .gitignore        # Git 忽略文件
├── README.md         # 项目说明
└── CLAUDE.md         # AI 助手指南
```

#### 选项 C: Go 项目

```
Vin/
├── cmd/              # 命令行工具
│   └── vin/         # 主应用
├── internal/        # 私有代码
├── pkg/             # 公共库
├── api/             # API 定义
├── test/            # 测试文件
├── docs/            # 文档
├── go.mod           # Go 模块定义
├── go.sum           # 依赖校验
├── .gitignore       # Git 忽略文件
├── README.md        # 项目说明
└── CLAUDE.md        # AI 助手指南
```

---

## 开发环境设置

### 前置要求

> ⚠️ **待定义**: 根据选择的技术栈，需要安装相应的工具。

**通用要求**:
- Git (已安装)
- 代码编辑器（VS Code, Vim, 等）
- 操作系统：Linux 4.4.0 (当前环境)

**根据技术栈可能需要**:
- Node.js 和 npm/yarn/pnpm
- Python 3.x 和 pip
- Go 1.x+
- Docker (如需容器化)

### 初始化开发环境

```bash
# 1. 克隆仓库（如果尚未克隆）
git clone <repository-url>
cd Vin

# 2. 切换到开发分支
git checkout claude/add-claude-documentation-oJSw9

# 3. 安装依赖（根据技术栈）
# Node.js 项目:
# npm install 或 yarn install

# Python 项目:
# pip install -r requirements.txt

# Go 项目:
# go mod download

# 4. 验证环境
# 运行测试或构建命令确保环境正确设置
```

---

## 开发工作流程

### 分支策略

项目采用以下分支模型：

- **`main`**: 主分支，包含稳定的生产代码
- **`claude/add-claude-documentation-oJSw9`**: 当前开发分支（AI 助手工作分支）
- **`claude/*`**: AI 助手创建的功能分支（格式: `claude/<描述>-<session-id>`）

### 开发流程

1. **创建或切换到功能分支**
   ```bash
   git checkout -b claude/feature-name-xxxxx
   ```

2. **开发和测试**
   - 编写代码
   - 编写测试
   - 本地验证

3. **提交更改**
   ```bash
   git add .
   git commit -m "feat: 添加新功能的描述

   详细说明更改内容和原因。

   https://claude.ai/code/session_xxxxx"
   ```

4. **推送到远程**
   ```bash
   git push -u origin claude/feature-name-xxxxx
   ```

5. **创建 Pull Request**
   - 使用 `gh pr create` 或 GitHub 界面
   - 提供清晰的标题和描述
   - 包含测试计划

### 提交信息规范

遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```
<类型>(<范围>): <简短描述>

[可选的详细描述]

[可选的脚注，如 BREAKING CHANGE、issue 引用等]

https://claude.ai/code/session_xxxxx
```

**类型**:
- `feat`: 新功能
- `fix`: 错误修复
- `docs`: 文档更新
- `style`: 代码格式调整（不影响功能）
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建过程或辅助工具的变动

**示例**:
```
feat(auth): 添加用户认证功能

实现了基于 JWT 的用户认证系统，包括登录、注册和令牌刷新功能。

- 添加 JWT 中间件
- 实现用户模型
- 添加认证路由

https://claude.ai/code/session_01234567
```

---

## 编码规范与约定

### 通用原则

1. **代码清晰性优先于聪明技巧**
   - 编写易于理解和维护的代码
   - 避免过度工程化
   - 只在必要时添加抽象

2. **保持简洁**
   - 不添加未被请求的功能
   - 不进行不必要的重构
   - 只修改直接相关的代码

3. **安全第一**
   - 防止常见漏洞（XSS, SQL 注入, CSRF 等）
   - 验证所有外部输入
   - 使用安全的依赖版本

4. **测试覆盖**
   - 为新功能编写测试
   - 确保测试通过后再提交
   - 保持高测试覆盖率

### 命名约定

> ⚠️ **待定义**: 根据选择的编程语言，需要确定具体的命名规范。

**通用建议**:
- 使用描述性的变量名
- 函数名应该表明其功能
- 类名使用名词，函数名使用动词
- 常量使用大写（如适用）

### 代码注释

**何时添加注释**:
- 复杂的业务逻辑
- 非显而易见的算法
- 重要的架构决策
- API 文档字符串

**何时不需要注释**:
- 自解释的代码
- 简单的变量赋值
- 显而易见的操作

**示例**:
```typescript
// 好的注释：解释"为什么"
// 使用二分查找以优化大数据集的性能
const index = binarySearch(sortedArray, target);

// 不必要的注释：重复代码的内容
// 设置用户名为 "John"
const username = "John";
```

### 错误处理

- 在系统边界验证输入（用户输入、外部 API）
- 不为不可能发生的场景添加错误处理
- 信任内部代码和框架保证
- 提供有意义的错误消息

---

## Git 工作流程

### 分支命名规范

所有 AI 助手创建的分支必须：
- 以 `claude/` 开头
- 以会话 ID 结尾
- 格式：`claude/<功能描述>-<session-id>`

**示例**:
- `claude/add-user-auth-oJSw9`
- `claude/fix-login-bug-xY9Zp`

### Git 操作最佳实践

#### Push 操作

```bash
# 总是使用 -u 标志建立跟踪关系
git push -u origin claude/feature-name-xxxxx

# 如果遇到网络错误，重试最多 4 次（2s, 4s, 8s, 16s 指数退避）
```

#### Fetch/Pull 操作

```bash
# 优先获取特定分支
git fetch origin claude/feature-name-xxxxx

# Pull 操作
git pull origin claude/feature-name-xxxxx
```

#### 提交前检查

```bash
# 查看状态（永远不使用 -uall 标志）
git status

# 查看更改
git diff

# 查看暂存的更改
git diff --staged

# 查看最近的提交以了解提交消息风格
git log --oneline -10
```

### Git 安全协议

**禁止的操作**（除非用户明确要求）:
- ❌ 更新 git 配置
- ❌ 强制推送（`git push --force`）
- ❌ 硬重置（`git reset --hard`）
- ❌ 清理未跟踪文件（`git clean -f`）
- ❌ 强制删除分支（`git branch -D`）
- ❌ 跳过钩子（`--no-verify`, `--no-gpg-sign`）
- ❌ 强制推送到 main/master
- ❌ 修改提交（`git commit --amend`）除非明确要求

**推荐的操作**:
- ✅ 创建新提交而不是修改现有提交
- ✅ 明确添加文件而不是 `git add -A` 或 `git add .`
- ✅ 在提交前检查将要提交的内容
- ✅ 避免提交敏感文件（.env, credentials.json 等）

---

## 测试策略

### 测试类型

> ⚠️ **待定义**: 根据项目类型设置测试框架。

**建议的测试层级**:

1. **单元测试**
   - 测试单个函数和类
   - 快速执行
   - 高覆盖率

2. **集成测试**
   - 测试组件之间的交互
   - 测试数据库操作
   - 测试 API 端点

3. **端到端测试**（如适用）
   - 测试完整的用户流程
   - 模拟真实场景

### 测试框架建议

**JavaScript/TypeScript**:
- Jest, Vitest, Mocha
- React Testing Library (React 项目)
- Cypress, Playwright (E2E)

**Python**:
- pytest, unittest
- pytest-cov (覆盖率)
- pytest-mock (模拟)

**Go**:
- 内置 testing 包
- testify (断言库)
- httptest (HTTP 测试)

### 运行测试

```bash
# 运行所有测试
# npm test (Node.js)
# pytest (Python)
# go test ./... (Go)

# 运行特定测试
# npm test -- <test-file> (Node.js)
# pytest tests/test_specific.py (Python)
# go test ./pkg/specific (Go)

# 查看覆盖率
# npm test -- --coverage (Node.js)
# pytest --cov (Python)
# go test -cover ./... (Go)
```

---

## 文档规范

### README.md

应包含：
- 项目简介
- 安装说明
- 使用示例
- 配置选项
- 贡献指南
- 许可证信息

### CLAUDE.md（本文档）

- 为 AI 助手提供上下文
- 记录开发约定
- 解释架构决策
- 保持更新

### API 文档

> ⚠️ **待定义**: 如果项目包含 API，选择文档工具。

**建议**:
- OpenAPI/Swagger (REST API)
- GraphQL Schema (GraphQL API)
- JSDoc/TSDoc (JavaScript/TypeScript)
- Pydoc/Sphinx (Python)
- GoDoc (Go)

### 代码注释

- 使用文档字符串记录公共 API
- 解释复杂的业务逻辑
- 记录重要的架构决策

---

## 常见任务

### 添加新功能

```bash
# 1. 创建功能分支
git checkout -b claude/new-feature-xxxxx

# 2. 实现功能
# - 编写代码
# - 添加测试
# - 更新文档

# 3. 运行测试
# <运行测试命令>

# 4. 提交更改
git add <files>
git commit -m "feat: 添加新功能描述"

# 5. 推送并创建 PR
git push -u origin claude/new-feature-xxxxx
# gh pr create --title "..." --body "..."
```

### 修复 Bug

```bash
# 1. 创建修复分支
git checkout -b claude/fix-bug-description-xxxxx

# 2. 重现问题
# - 编写失败的测试

# 3. 修复问题
# - 修改代码
# - 确保测试通过

# 4. 提交更改
git add <files>
git commit -m "fix: 修复 bug 描述"

# 5. 推送并创建 PR
git push -u origin claude/fix-bug-description-xxxxx
```

### 重构代码

```bash
# 1. 确保有测试覆盖
# - 重构前测试应该通过

# 2. 进行重构
# - 保持功能不变
# - 改进代码结构

# 3. 验证测试仍然通过
# <运行测试命令>

# 4. 提交更改
git commit -m "refactor: 重构描述"
```

### 更新依赖

```bash
# Node.js
# npm update 或 npm outdated

# Python
# pip list --outdated
# pip install --upgrade <package>

# Go
# go get -u ./...
# go mod tidy

# 运行测试确保兼容性
# <运行测试命令>
```

---

## 故障排除

### 常见问题

#### Git Push 失败（403 错误）

**原因**: 分支名称不符合规范
**解决方案**: 确保分支名称以 `claude/` 开头并以会话 ID 结尾

```bash
# 重命名分支
git branch -m claude/correct-name-xxxxx
git push -u origin claude/correct-name-xxxxx
```

#### Git Push 网络错误

**解决方案**: 使用指数退避重试（2s, 4s, 8s, 16s）

```bash
# 第一次尝试
git push -u origin <branch>

# 如果失败，等待 2 秒后重试
# 如果再次失败，等待 4 秒后重试
# 最多重试 4 次
```

#### 测试失败

1. 检查错误消息
2. 运行单个失败的测试以隔离问题
3. 检查最近的代码更改
4. 验证依赖是否正确安装
5. 检查环境配置

#### 构建失败

1. 清理构建缓存
2. 重新安装依赖
3. 检查环境变量
4. 查看构建日志以获取详细错误信息

---

## AI 助手特别说明

### 工作原则

1. **始终先读取代码**
   - 在修改文件之前先使用 Read 工具读取
   - 理解现有代码后再提出修改建议

2. **使用 TodoWrite 工具**
   - 对于复杂任务创建待办列表
   - 实时更新任务状态
   - 完成任务后立即标记为完成

3. **并行操作**
   - 当操作独立时，并行调用多个工具
   - 提高效率和响应速度

4. **安全第一**
   - 永远不提交敏感文件
   - 检查常见安全漏洞
   - 验证外部输入

5. **避免过度工程化**
   - 只实现被请求的功能
   - 保持解决方案简单
   - 不添加"可能有用"的功能

### 推荐的工作流程

**对于简单任务**（1-2 步）:
- 直接执行，不需要 TodoWrite

**对于复杂任务**（3+ 步）:
1. 使用 TodoWrite 创建任务列表
2. 标记第一个任务为 in_progress
3. 完成任务后立即标记为 completed
4. 移动到下一个任务
5. 确保始终只有一个任务为 in_progress

**对于探索性任务**:
1. 使用 Task 工具和 Explore 子代理
2. 不要直接运行搜索命令
3. 让专门的代理处理代码库探索

### 提交 Pull Request 检查清单

创建 PR 前确保：
- [ ] 所有测试通过
- [ ] 代码已经过审查（自我审查）
- [ ] 文档已更新（如适用）
- [ ] 提交消息清晰且遵循规范
- [ ] 没有提交敏感文件
- [ ] PR 描述清晰说明更改和测试计划
- [ ] 分支名称符合 `claude/*` 规范

---

## 附录

### 有用的命令参考

#### Git 命令

```bash
# 查看状态
git status

# 查看差异
git diff
git diff --staged

# 查看日志
git log --oneline -10
git log --graph --oneline --all

# 分支操作
git branch -a                           # 列出所有分支
git checkout -b <branch-name>          # 创建并切换分支
git branch -d <branch-name>            # 删除分支（安全）

# 暂存操作
git stash                              # 暂存更改
git stash pop                          # 恢复暂存
git stash list                         # 列出暂存

# 远程操作
git fetch origin <branch>              # 获取远程分支
git pull origin <branch>               # 拉取并合并
git push -u origin <branch>            # 推送并设置上游
```

### 参考资源

- [Conventional Commits](https://www.conventionalcommits.org/)
- [Git 文档](https://git-scm.com/doc)
- [GitHub CLI 文档](https://cli.github.com/manual/)

### 文档维护

本文档应该：
- 随项目发展保持更新
- 反映当前的最佳实践
- 记录重要的架构决策
- 为所有 AI 助手提供一致的指导

**最后更新**: 2026-02-12
**维护者**: AI 助手（Claude）
**版本**: 1.0.0

---

## 贡献到本文档

如果发现本文档需要更新或改进：
1. 直接编辑 `CLAUDE.md`
2. 确保更改清晰且有用
3. 更新"最后更新"日期
4. 提交更改时在提交消息中说明对文档的修改

---

**祝开发顺利！** 🚀
