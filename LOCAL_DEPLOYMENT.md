# 本地部署指南

## 项目GitHub地址
https://github.com/MasterJackie/statisticBolt

## 方案一：在服务器导出后本地推送

### 步骤1：在服务器上打包项目

```bash
cd /workspace/projects
tar -czf statisticBolt.tar.gz .
```

### 步骤2：下载压缩包到本地

通过你的方式将 `statisticBolt.tar.gz` 下载到本地

### 步骤3：在本地解压并推送

```bash
# 解压项目
tar -xzf statisticBolt.tar.gz
cd statisticBolt

# 添加远程仓库（如果还没有）
git remote add origin https://github.com/MasterJackie/statisticBolt.git

# 推送到GitHub
git push -u origin main
```

## 方案二：直接在本地创建项目并推送

### 步骤1：克隆仓库到本地

```bash
git clone https://github.com/MasterJackie/statisticBolt.git
cd statisticBolt
```

### 步骤2：复制项目文件

将以下文件和目录从服务器复制到本地：

```
config/                    # Agent配置文件
src/                       # 源代码
  ├── agents/
  ├── tools/
  └── storage/
assets/                    # 资源文件
requirements.txt           # Python依赖
README.md                  # 项目说明
```

### 步骤3：提交并推送

```bash
git add .
git commit -m "feat: 初始化统计查询Agent项目"
git push -u origin main
```

## 方案三：使用SSH密钥推送（推荐）

如果你经常需要推送代码，建议配置SSH密钥：

### 步骤1：生成SSH密钥（如果还没有）

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

### 步骤2：添加SSH密钥到GitHub

1. 复制公钥内容：
```bash
cat ~/.ssh/id_ed25519.pub
```

2. 访问 https://github.com/settings/keys
3. 点击 "New SSH key"
4. 粘贴公钥内容

### 步骤3：修改远程仓库地址

```bash
cd /workspace/projects
git remote set-url origin git@github.com:MasterJackie/statisticBolt.git
git push -u origin main
```

## 项目文件清单

以下是项目中需要推送的核心文件：

### 配置文件
- `config/agent_llm_config.json` - Agent配置和系统提示词

### 源代码
- `src/agents/agent.py` - Agent核心逻辑
- `src/tools/chart_generator_tool.py` - 图表生成工具
- `src/tools/excel_generator_tool.py` - Excel生成工具
- `src/storage/database/db.py` - 数据库连接
- `src/storage/memory/memory_saver.py` - 记忆管理

### 资源文件
- `assets/统计表语句.txt` - 数据库表创建SQL

### 依赖配置
- `requirements.txt` - Python依赖包

## 提交历史

项目包含以下提交：

```
906ac90 fix: 解决图表中文乱码问题，安装中文字体并优化字体配置
b041a61 feat: 优化图表生成工具，支持在对话界面直接展示图表
006d664 feat: 创建统计数据库查询Agent，支持数据查询、Excel生成和图表展示
66fad70 Initial commit
```

## 快速开始

如果你只想快速推送代码，最简单的方式：

```bash
# 在本地执行
git clone https://github.com/MasterJackie/statisticBolt.git
cd statisticBolt

# 手动复制服务器上的文件到这里
# 或者使用scp命令：
scp -r user@server:/workspace/projects/* .

# 然后提交推送
git add .
git commit -m "feat: 完成统计查询Agent开发"
git push -u origin main
```

## 常见问题

### Q: 推送时提示身份验证失败？
A: 使用SSH方式推送，或者配置GitHub Personal Access Token。

### Q: 忘记GitHub密码怎么办？
A: 使用Personal Access Token代替密码：
1. 访问 https://github.com/settings/tokens
2. 生成新的Token
3. 在推送时使用Token作为密码

### Q: 如何查看远程仓库地址？
A: 运行 `git remote -v` 查看。

## 联系支持

如果遇到问题，可以：
1. 查看Git文档：https://git-scm.com/doc
2. 查看GitHub文档：https://docs.github.com
3. 在GitHub仓库的Issues中提问
