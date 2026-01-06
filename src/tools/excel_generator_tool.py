import os
import json
from datetime import datetime
from typing import List, Dict, Any
from langchain.tools import tool


@tool
def generate_excel(data: str, filename: str = None) -> str:
    """
    生成Excel文件，将查询结果导出为Excel格式。

    Args:
        data (str): 数据内容，可以是查询结果的JSON字符串或表格数据
        filename (str, optional): Excel文件名，不指定则使用时间戳生成

    Returns:
        str: 生成的Excel文件路径

    Examples:
        - data: '[{"name":"北京","count":100},{"name":"上海","count":200}]'
        - filename: "订单统计.xlsx"
    """
    import pandas as pd

    try:
        # 解析数据
        if isinstance(data, str):
            # 尝试解析JSON
            try:
                parsed_data = json.loads(data)
                if isinstance(parsed_data, list) and len(parsed_data) > 0:
                    # 如果是列表，转换为DataFrame
                    df = pd.DataFrame(parsed_data)
                else:
                    # 如果是其他格式，尝试直接使用
                    df = pd.DataFrame([{"result": data}])
            except json.JSONDecodeError:
                # 如果不是JSON，当作表格数据处理
                lines = data.strip().split('\n')
                df = pd.DataFrame([line.split('\t') for line in lines])
        else:
            df = pd.DataFrame(data)

        # 生成文件名
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"统计数据_{timestamp}.xlsx"
        elif not filename.endswith('.xlsx'):
            filename = f"{filename}.xlsx"

        # 确定保存路径（优先保存到对象存储，否则保存到本地临时目录）
        # 用户可以配置是否使用对象存储
        use_object_storage = os.getenv('USE_OBJECT_STORAGE', 'false').lower() == 'true'

        if use_object_storage:
            # 这里可以集成对象存储的保存逻辑
            # 暂时保存到本地，后续可以通过其他工具上传到对象存储
            save_path = os.path.join('/tmp', filename)
            df.to_excel(save_path, index=False, engine='openpyxl')
            return f"Excel文件已生成并保存到临时路径: {save_path} (待上传到对象存储)"
        else:
            # 保存到本地临时目录
            save_path = os.path.join('/tmp', filename)
            df.to_excel(save_path, index=False, engine='openpyxl')
            return f"Excel文件已生成并保存到: {save_path}"

    except Exception as e:
        return f"生成Excel文件失败: {str(e)}"
