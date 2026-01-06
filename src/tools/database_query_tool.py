from langchain.tools import tool


@tool
def database_query(sql: str) -> str:
    """
    执行SQL查询，获取统计数据。

    注意：此工具目前不支持数据库连接，请在Agent中直接使用系统的exec_sql工具执行查询。

    Args:
        sql (str): SQL查询语句，用于查询统计数据库

    Returns:
        str: 提示信息

    Examples:
        - 查询某日的订单总数: "SELECT COUNT(*) FROM order_count WHERE date='20240101'"
        - 查询特定地市的交易金额: "SELECT company_name, SUM(money) FROM order_count GROUP BY company_name"
        - 查询用户注册情况: "SELECT company_name, register_count FROM day_user_statistics WHERE date=20240101"
    """
    return "请直接使用系统的exec_sql工具执行SQL查询，本工具已弃用。"
