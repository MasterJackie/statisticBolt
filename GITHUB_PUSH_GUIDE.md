# GitHub推送指南

## 📦 项目已准备就绪！

你的统计查询Agent项目已经完成开发，所有代码和文档都已准备好。

## 🚀 推送方式

### 方式一：在本地克隆并推送（推荐）

```bash
# 1. 克隆空仓库到本地
git clone https://github.com/MasterJackie/statisticBolt.git
cd statisticBolt

# 2. 查看现有文件
ls -la

# 3. 复制服务器上的文件到这里
# 方法A: 使用scp（如果你有服务器访问权限）
scp -r user@your-server:/workspace/projects/* .

# 方法B: 手动下载文件
# 从服务器下载 statisticBolt.tar.gz
# 解压到当前目录

# 4. 查看文件
git status

# 5. 提交并推送
git add .
git commit -m "feat: 初始化统计查询Agent项目"
git push -u origin main
```

### 方式二：使用SSH推送（需要配置SSH密钥）

1. **在服务器上配置SSH**：

```bash
# 生成SSH密钥（如果还没有）
ssh-keygen -t ed25519 -C "your_email@example.com"

# 复制公钥
cat ~/.ssh/id_ed25519.pub
```

2. **在GitHub添加SSH密钥**：

   - 访问 https://github.com/settings/keys
   - 点击 "New SSH key"
   - 粘贴公钥内容
   - 保存

3. **修改远程仓库地址**：

```bash
cd /workspace/projects
git remote set-url origin git@github.com:MasterJackie/statisticBolt.git
git push -u origin main
```

### 方式三：使用GitHub Desktop（图形界面）

1. 下载并安装 GitHub Desktop
2. 克隆你的仓库：`https://github.com/MasterJackie/statisticBolt.git`
3. 将服务器上的文件复制到克隆的目录
4. 在GitHub Desktop中提交并推送

## 📋 项目包含的内容

### 核心功能代码
- ✅ Agent主逻辑（`src/agents/agent.py`）
- ✅ 图表生成工具（`src/tools/chart_generator_tool.py`）
- ✅ Excel生成工具（`src/tools/excel_generator_tool.py`）
- ✅ 数据库连接管理（`src/storage/database/`）
- ✅ 记忆管理（`src/storage/memory/`）

### 配置文件
- ✅ Agent配置（`config/agent_llm_config.json`）
- ✅ 依赖配置（`requirements.txt`）

### 文档文件
- ✅ README.md - 项目基础说明
- ✅ PROJECT_README.md - 项目详细说明
- ✅ LOCAL_DEPLOYMENT.md - 本地部署指南
- ✅ FILE_CHECKLIST.md - 文件清单
- ✅ GITHUB_PUSH_GUIDE.md - 本推送指南
- ✅ AGENT.md - Agent规范

### 脚本文件
- ✅ push_to_github.sh - 自动推送脚本

### 资源文件
- ✅ assets/统计表语句.txt - 数据库表结构

## 📝 提交历史

```
a7fcb6f docs: 添加本地部署指南和项目文档
906ac90 fix: 解决图表中文乱码问题，安装中文字体并优化字体配置
b041a61 feat: 优化图表生成工具，支持在对话界面直接展示图表
006d664 feat: 创建统计数据库查询Agent，支持数据查询、Excel生成和图表展示
66fad70 Initial commit
```

## 🔐 认证说明

### HTTPS方式
需要输入GitHub用户名和密码（或Personal Access Token）

**获取Personal Access Token**：
1. 访问 https://github.com/settings/tokens
2. 点击 "Generate new token (classic)"
3. 勾选必要的权限（repo, workflow）
4. 生成并复制token
5. 在推送时使用token作为密码

### SSH方式（推荐）
- 无需每次输入密码
- 更安全
- 适合频繁推送

## 📦 文件结构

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
│   │   └── memory/
│   └── main.py
├── assets/
│   └── 统计表语句.txt
├── requirements.txt
├── README.md
├── PROJECT_README.md
├── LOCAL_DEPLOYMENT.md
├── FILE_CHECKLIST.md
├── push_to_github.sh
└── GITHUB_PUSH_GUIDE.md
```

## ⚡ 快速命令

### 检查状态
```bash
git status
git log --oneline -5
```

### 查看远程仓库
```bash
git remote -v
```

### 推送到GitHub
```bash
git push -u origin main
```

## 🆘 常见问题

### Q: 推送时提示"Permission denied"怎么办？
A: 检查你的GitHub账号是否有该仓库的写入权限。

### Q: 如何查看仓库地址？
A: 访问 https://github.com/MasterJackie/statisticBolt 可以看到仓库地址。

### Q: 忘记GitHub密码怎么办？
A: 使用Personal Access Token代替密码，或者使用SSH方式推送。

### Q: 推送后文件不对怎么办？
A: 使用 `git reset --soft HEAD~1` 撤销上一次提交，然后重新添加文件。

## 📖 相关文档

- `LOCAL_DEPLOYMENT.md` - 详细的本地部署指南
- `FILE_CHECKLIST.md` - 文件清单和检查列表
- `PROJECT_README.md` - 项目功能说明

## 🎉 下一步

推送成功后，你可以：
1. 访问 https://github.com/MasterJackie/statisticBolt 查看你的仓库
2. 继续开发新功能
3. 邀请团队成员协作
4. 发布Release版本
5. 设置GitHub Actions进行CI/CD

---

祝你推送顺利！🚀
