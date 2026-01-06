# GitHub 推送说明

## 当前状态

项目已推送到GitHub仓库：https://github.com/MasterJackie/statisticBolt

## 项目结构

```
statisticBolt/
├── src/
│   ├── agents/
│   │   └── agent.py              # Agent主程序
│   └── tools/
│       ├── chart_generator_tool.py  # 图表生成工具
│       └── excel_generator_tool.py  # Excel生成工具
├── config/
│   └── agent_llm_config.json     # 模型配置文件
├── assets/                       # 资源目录
├── tests/                        # 测试目录
├── scripts/                      # 脚本目录
├── requirements.txt              # Python依赖
├── PROJECT_README.md             # 项目文档
├── LOCAL_DEPLOYMENT.md           # 本地部署指南
└── FILE_CHECKLIST.md             # 文件清单
```

## 功能特性

1. **自然语言查询**：使用豆包大模型解析用户的自然语言请求
2. **数据查询**：支持PostgreSQL数据库查询
3. **Excel生成**：支持将查询结果导出为Excel文件
4. **图表展示**：支持柱状图、折线图、饼图、面积图等多种图表类型
5. **中文支持**：图表支持中文显示

## 本地部署

详细的部署指南请参考：`LOCAL_DEPLOYMENT.md`

快速开始：

```bash
# 1. 克隆仓库
git clone https://github.com/MasterJackie/statisticBolt.git
cd statisticBolt

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置环境变量
export COZE_WORKLOAD_IDENTITY_API_KEY="your_api_key"
export COZE_INTEGRATION_MODEL_BASE_URL="your_base_url"

# 4. 运行Agent
python -m src.main
```

## 注意事项

- 请勿在代码中提交敏感信息（如API密钥、token等）
- 使用环境变量或配置文件管理敏感配置
- 遵循GitHub的安全最佳实践
