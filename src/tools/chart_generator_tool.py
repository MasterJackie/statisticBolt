import os
import json
import base64
from datetime import datetime
from typing import List, Dict, Any, Optional
from io import BytesIO
from langchain.tools import tool


@tool
def generate_chart(
    data: str,
    chart_type: str = "bar",
    title: str = "统计图表",
    x_label: str = None,
    y_label: str = None,
    filename: str = None
) -> str:
    """
    生成统计图表，支持柱状图、折线图、饼图等多种类型。
    生成的图表会以base64编码形式返回，可直接在对话界面显示。

    Args:
        data (str): 数据内容，JSON格式的字符串，例如：[{"label":"北京","value":100},{"label":"上海","value":200}]
        chart_type (str): 图表类型，支持：
            - "bar": 柱状图（默认）
            - "line": 折线图
            - "pie": 饼图
            - "area": 面积图
        title (str): 图表标题
        x_label (str): X轴标签
        y_label (str): Y轴标签
        filename (str, optional): 图表文件名，不指定则使用时间戳生成

    Returns:
        str: 包含图表信息的JSON字符串，包含base64编码的图片数据和文件路径

    Examples:
        - 柱状图: chart_type="bar", data='[{"label":"北京","value":100},{"label":"上海","value":200}]'
        - 饼图: chart_type="pie", data='[{"label":"已完成","value":80},{"label":"未完成","value":20}]'
    """
    import matplotlib.pyplot as plt
    import matplotlib
    from matplotlib.font_manager import FontManager

    # 配置中文字体 - 尝试多种常见中文字体
    try:
        fm = FontManager()
        # 按优先级尝试中文字体
        chinese_fonts = [
            'WQY Zen Hei',        # 文泉驿正黑
            'WQY Micro Hei',      # 文泉驿微米黑
            'SimHei',             # 黑体
            'Microsoft YaHei',    # 微软雅黑
            'DejaVu Sans',        # 兜底字体
        ]

        # 查找第一个可用的中文字体
        available_font = None
        for font in chinese_fonts:
            try:
                available_font = fm.findfont(font)
                if available_font and os.path.exists(available_font):
                    matplotlib.rcParams['font.sans-serif'] = [font]
                    break
            except:
                continue

        # 如果没有找到中文字体，使用默认设置
        if not available_font:
            matplotlib.rcParams['font.sans-serif'] = ['DejaVu Sans']

        matplotlib.rcParams['axes.unicode_minus'] = False
        matplotlib.rcParams['font.size'] = 10

    except Exception as e:
        # 如果字体配置失败，使用默认设置
        matplotlib.rcParams['font.sans-serif'] = ['DejaVu Sans']
        matplotlib.rcParams['axes.unicode_minus'] = False

    try:
        # 解析数据
        if isinstance(data, str):
            parsed_data = json.loads(data)
        else:
            parsed_data = data

        # 提取标签和数值
        if isinstance(parsed_data, list):
            labels = [str(item.get('label', item.get('name', item.get('key', i)))) for i, item in enumerate(parsed_data)]
            values = [float(item.get('value', item.get('count', item.get('num', 0)))) for item in parsed_data]
        else:
            # 如果是字典，尝试提取键值对
            labels = list(parsed_data.keys())
            values = [float(v) for v in parsed_data.values()]

        # 创建图表
        plt.figure(figsize=(10, 6))

        if chart_type == "bar":
            plt.bar(labels, values, color='steelblue', edgecolor='navy')
            if x_label:
                plt.xlabel(x_label)
            if y_label:
                plt.ylabel(y_label)
        elif chart_type == "line":
            plt.plot(labels, values, marker='o', linewidth=2, markersize=8, color='steelblue')
            if x_label:
                plt.xlabel(x_label)
            if y_label:
                plt.ylabel(y_label)
        elif chart_type == "pie":
            colors = plt.cm.get_cmap('Set3')(range(len(values)))
            plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors)
            # 饼图不需要坐标轴标签
            x_label = None
            y_label = None
        elif chart_type == "area":
            plt.fill_between(labels, values, color='steelblue', alpha=0.4)
            plt.plot(labels, values, color='steelblue', linewidth=2)
            if x_label:
                plt.xlabel(x_label)
            if y_label:
                plt.ylabel(y_label)
        else:
            # 默认使用柱状图
            plt.bar(labels, values, color='steelblue', edgecolor='navy')
            if x_label:
                plt.xlabel(x_label)
            if y_label:
                plt.ylabel(y_label)

        # 设置标题和标签
        plt.title(title, fontsize=14, fontweight='bold')
        plt.grid(axis='y', linestyle='--', alpha=0.7)

        # 旋转x轴标签以防重叠
        if len(labels) > 5:
            plt.xticks(rotation=45, ha='right')

        plt.tight_layout()

        # 生成文件名
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"统计图表_{timestamp}.png"
        elif not filename.endswith('.png'):
            filename = f"{filename}.png"

        # 确定保存路径
        save_path = os.path.join('/tmp', filename)

        # 保存图表到内存buffer，获取base64编码
        buffer = BytesIO()
        plt.savefig(buffer, format='png', dpi=300, bbox_inches='tight')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.read()).decode('utf-8')
        plt.close()

        # 同时保存到文件
        with open(save_path, 'wb') as f:
            f.write(base64.b64decode(image_base64))

        # 返回包含base64编码和文件路径的JSON
        result = {
            "success": True,
            "message": "图表生成成功",
            "file_path": save_path,
            "image_base64": image_base64,
            "chart_type": chart_type,
            "title": title,
            "data": {
                "labels": labels,
                "values": values
            }
        }

        return json.dumps(result, ensure_ascii=False)

    except Exception as e:
        plt.close()
        error_result = {
            "success": False,
            "message": f"生成图表失败: {str(e)}",
            "file_path": None,
            "image_base64": None,
            "chart_type": None,
            "title": title,
            "data": None
        }
        return json.dumps(error_result, ensure_ascii=False)
