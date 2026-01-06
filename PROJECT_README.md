# 统计查询Agent

一个专业的统计分析Agent，支持自然语言查询数据库、生成Excel报表和可视化图表。

## 功能特性

### ✨ 核心功能

1. **自然语言查询**
   - 支持对话式交互
   - 自动理解查询意图
   - 智能生成SQL语句

2. **数据库查询**
   - 支持7个统计表的查询
   - 自动分析查询结果
   - 提供数据洞察和建议

3. **多模态输出**
   - 📊 图表展示：柱状图、折线图、饼图、面积图
   - 📈 Excel导出：支持数据表格导出
   - 📝 文字描述：详细的数据分析和建议

4. **对话记忆**
   - 支持连续对话
   - 自动保存会话历史
   - 上下文理解

## 技术栈

- **框架**: LangChain + LangGraph
- **模型**: 豆包大模型 (doubao-seed-1-6-251015)
- **数据库**: PostgreSQL
- **图表**: Matplotlib
- **Excel**: OpenPyXL
- **Python**: 3.10+

## 数据库表结构

### 1. day_user_statistics - 用户统计（每日）
- company_name: 地市名称
- total_count: 用户总数
- activate_count: 激活用户数
- register_count: 当天注册数
- cancel_count: 当天注销数
- date: 日期

### 2. epay_customer_statistics - 客户统计
- bank_name: 银行名称
- company_name: 地市名称
- register_user: 注册用户数
- active_user: 新增激活用户数
- date: 日期

### 3. epay_error_code - 错误码统计
- bank_name: 银行名称
- resp_code: 交易错误码
- num: 交易错误次数
- date: 日期

### 4. epay_intertemporal_order - 跨期订单
- channel_id: 通道id
- company_name: 地市名称
- mch_no: 商户号
- bill_acct: 订单金额
- date: 交易年月日

### 5. epay_order_record - 支付成功订单记录
- from_order_no: 新商盟订单号
- bill_acct: 订单金额
- p_day: 支付日期
- bank_name: 银行名称

### 6. order_bank_count - 银行订单统计
- bank_name: 银行名称
- date: 统计日
- date_count: 日统计次数
- date_money: 日交易金额

### 7. order_count - 订单统计
- channel_id: 通道code
- company_name: 地市名称
- mch_no: 商户号
- order_type: 订单类型
- card_type: 卡类型
- date: 统计日
- money: 日交易金额
- count: 日交易笔数

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/MasterJackie/statisticBolt.git
cd statisticBolt
```

### 2. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置环境变量

创建 `.env` 文件：

```env
# 数据库连接（必须）
PGDATABASE_URL=postgresql://username:password@localhost:5432/database_name

# 对象存储（可选）
USE_OBJECT_STORAGE=true
```

### 4. 初始化数据库

执行 `assets/统计表语句.txt` 中的SQL创建表结构：

```bash
psql -U your_username -d your_database -f assets/统计表语句.txt
```

### 5. 配置模型（如果需要）

编辑 `config/agent_llm_config.json`：

```json
{
    "config": {
        "model": "doubao-seed-1-6-251015",
        "temperature": 0.7,
        "top_p": 0.9,
        "max_completion_tokens": 10000,
        "timeout": 600,
        "thinking": "disabled"
    },
    "sp": "系统提示词..."
}
```

### 6. 运行项目

```bash
python -m src.main
```

## 使用示例

### 查询订单数据

```
用户: 我想查询2024年1月1日各地市的订单总数
```

### 生成图表

```
用户: 请生成一个柱状图展示各地市的订单数据
```

### 导出Excel

```
用户: 请将查询结果导出为Excel文件
```

### 饼图展示占比

```
用户: 请生成一个饼图展示各地市的订单占比
```

## 项目结构

```
statisticBolt/
├── config/
│   └── agent_llm_config.json    # Agent配置
├── src/
│   ├── agents/
│   │   └── agent.py              # Agent核心逻辑
│   ├── tools/
│   │   ├── chart_generator_tool.py  # 图表生成工具
│   │   └── excel_generator_tool.py  # Excel生成工具
│   ├── storage/
│   │   ├── database/             # 数据库相关
│   │   └── memory/               # 记忆管理
│   └── main.py                   # 运行入口
├── assets/
│   └── 统计表语句.txt             # 数据库表创建SQL
├── requirements.txt              # Python依赖
├── LOCAL_DEPLOYMENT.md           # 本地部署指南
├── push_to_github.sh             # 推送脚本
└── README.md                      # 项目说明
```

## 核心工具

### chart_generator_tool.py

生成统计图表，支持：
- 柱状图（bar）
- 折线图（line）
- 饼图（pie）
- 面积图（area）

特性：
- 直接在对话界面展示图表
- 自动保存到本地文件
- 支持中文字体显示
- 高清晰度输出（300 DPI）

### excel_generator_tool.py

导出数据为Excel文件：
- 支持JSON数据格式
- 自动创建DataFrame
- 可自定义文件名

## 开发指南

### 添加新的查询表

1. 在数据库中创建表
2. 更新系统提示词中的表结构说明
3. 测试查询功能

### 添加新的图表类型

1. 修改 `chart_generator_tool.py`
2. 在 `if chart_type == "xxx"` 中添加新的图表逻辑
3. 更新系统提示词

### 自定义系统提示词

编辑 `config/agent_llm_config.json` 中的 `sp` 字段。

## 常见问题

### Q: 图表中文显示乱码？

A: 系统会自动安装中文字体，如果仍有问题：
```bash
# Linux/Mac
sudo apt-get install fonts-wqy-microhei fonts-wqy-zenhei

# 清除matplotlib缓存
rm -rf ~/.cache/matplotlib
```

### Q: 数据库连接失败？

A: 检查 `.env` 文件中的 `PGDATABASE_URL` 配置是否正确。

### Q: 如何修改图表样式？

A: 编辑 `src/tools/chart_generator_tool.py` 中的matplotlib配置。

## 贡献指南

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 联系方式

GitHub: https://github.com/MasterJackie/statisticBolt

---

**注意**: 请勿在生产环境中使用默认的数据库配置和密钥！
