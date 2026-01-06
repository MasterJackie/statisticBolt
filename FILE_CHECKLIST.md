# 项目文件清单

## 必须推送的文件

### 配置文件
- ✅ `config/agent_llm_config.json` - Agent配置文件（包含模型配置和系统提示词）

### 源代码
- ✅ `src/agents/agent.py` - Agent核心逻辑
- ✅ `src/tools/chart_generator_tool.py` - 图表生成工具
- ✅ `src/tools/excel_generator_tool.py` - Excel生成工具

### 存储和数据库
- ✅ `src/storage/database/db.py` - 数据库连接管理
- ✅ `src/storage/database/shared/model.py` - ORM模型定义
- ✅ `src/storage/database/shared/__init__.py` - 包初始化文件
- ✅ `src/storage/memory/memory_saver.py` - 记忆管理

### 资源文件
- ✅ `assets/统计表语句.txt` - 数据库表创建SQL语句

### 依赖配置
- ✅ `requirements.txt` - Python依赖包列表

### 文档文件
- ✅ `README.md` - 项目说明文档
- ✅ `AGENT.md` - Agent规范文档
- ✅ `PROJECT_README.md` - 项目详细说明
- ✅ `LOCAL_DEPLOYMENT.md` - 本地部署指南

### 脚本文件
- ✅ `push_to_github.sh` - GitHub推送脚本

### 配置文件
- ✅ `.coze` - 项目配置

## 目录结构

```
statisticBolt/
├── .git/
├── .coze
├── config/
│   └── agent_llm_config.json
├── src/
│   ├── agents/
│   │   └── agent.py
│   ├── tools/
│   │   ├── chart_generator_tool.py
│   │   └── excel_generator_tool.py
│   ├── storage/
│   │   ├── database/
│   │   │   ├── db.py
│   │   │   └── shared/
│   │   │       ├── model.py
│   │   │       └── __init__.py
│   │   └── memory/
│   │       └── memory_saver.py
│   ├── main.py
│   └── biz/ (业务代码，无需修改)
├── assets/
│   └── 统计表语句.txt
├── config/ (数据库配置，已存在)
├── docs/
├── scripts/ (脚本，已存在)
├── tests/ (测试，已存在)
├── requirements.txt
├── README.md
├── AGENT.md
├── PROJECT_README.md
├── LOCAL_DEPLOYMENT.md
└── push_to_github.sh
```

## 文件说明

### 核心功能文件

| 文件路径 | 说明 | 必要性 |
|---------|------|--------|
| `src/agents/agent.py` | Agent主逻辑，创建Agent实例 | ✅ 必需 |
| `src/tools/chart_generator_tool.py` | 图表生成工具，支持多种图表类型 | ✅ 必需 |
| `src/tools/excel_generator_tool.py` | Excel生成工具，导出数据 | ✅ 必需 |
| `config/agent_llm_config.json` | Agent配置，模型和提示词 | ✅ 必需 |

### 数据库相关文件

| 文件路径 | 说明 | 必要性 |
|---------|------|--------|
| `src/storage/database/db.py` | 数据库连接管理 | ✅ 必需 |
| `src/storage/database/shared/model.py` | ORM模型定义 | ✅ 必需 |
| `assets/统计表语句.txt` | 数据库表结构SQL | ✅ 必需 |

### 文档文件

| 文件路径 | 说明 | 必要性 |
|---------|------|--------|
| `README.md` | 项目基础说明 | ✅ 必需 |
| `PROJECT_README.md` | 项目详细说明 | ✅ 推荐 |
| `LOCAL_DEPLOYMENT.md` | 本地部署指南 | ✅ 推荐 |
| `AGENT.md` | Agent规范 | ✅ 必需 |

## Git提交历史

```
906ac90 fix: 解决图表中文乱码问题，安装中文字体并优化字体配置
b041a61 feat: 优化图表生成工具，支持在对话界面直接展示图表
006d664 feat: 创建统计数据库查询Agent，支持数据查询、Excel生成和图表展示
66fad70 Initial commit
```

## 推送检查清单

推送前请确认：

- [ ] 所有核心代码文件已包含
- [ ] 配置文件完整
- [ ] 依赖文件 `requirements.txt` 包含matplotlib
- [ ] 文档文件完整
- [ ] SQL语句文件 `assets/统计表语句.txt` 存在
- [ ] 敏感信息已删除（如数据库密码等）

## 快速推送命令

### 方法1：使用推送脚本

```bash
chmod +x push_to_github.sh
./push_to_github.sh
```

### 方法2：手动推送

```bash
git add .
git commit -m "feat: 完成统计查询Agent项目开发"
git push -u origin main
```

### 方法3：选择推送

```bash
# 只推送核心文件
git add config/ src/ assets/ requirements.txt README.md
git commit -m "feat: 更新核心文件"
git push -u origin main
```

## 注意事项

1. **敏感信息**: 不要推送包含密码、API密钥等敏感信息的文件
2. **环境变量**: `.env` 文件应在 `.gitignore` 中
3. **临时文件**: 不要推送 `__pycache__`、`*.pyc` 等临时文件
4. **大文件**: 如果有大文件，考虑使用Git LFS

## .gitignore 建议内容

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# 环境
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo

# 日志
*.log

# 临时文件
/tmp/
*.tmp

# 缓存
.cache/
matplotlib_cache/
```

## 文件大小统计

```
config/                ~1 KB
src/agents/           ~2 KB
src/tools/             ~8 KB
src/storage/           ~5 KB
assets/                ~1 KB
docs/                  ~1 KB
requirements.txt       ~2 KB
*.md                   ~10 KB
```

总计：约30 KB

---

最后更新：2024年12月
