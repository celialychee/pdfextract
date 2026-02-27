import os
import json
import re
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, Border, Side, Alignment
from openpyxl.utils import get_column_letter
from bs4 import BeautifulSoup
from prompts import *
from client import Qwen3Client

OUT_DIR = "./output"

def extract_table_to_excel(input_str):
    """
    从包含HTML表格的字符串中提取表格数据并保存为Excel文件
    参数:
    input_str (str): 包含HTML表格的输入字符串
    返回:
    str: 生成的Excel文件路径
    """
    # 提取HTML表格部分
    start_index = input_str.find('<table>')
    end_index = input_str.find('</table>') + len('</table>')
    html_table = input_str[start_index:end_index]
    
    # 解析HTML表格
    soup = BeautifulSoup(html_table, 'html.parser')
    rows = soup.find_all('tr')
    
    # 提取表头
    headers = [header.get_text() for header in rows[0].find_all('td')]
    
    # 提取数据行
    data = []
    for row in rows[1:]:
        data.append([cell.get_text() for cell in row.find_all('td')])
    
    # 创建DataFrame
    df = pd.DataFrame(data, columns=headers)
    
    return df, html_table

def insert_contract_info(df, contract_info):  
    """  
    在DataFrame顶部插入合同信息行，
    并在合同信息与原表之间增加一行空行  
      
    参数：  
    df -- 原始DataFrame  
    contract_info -- 格式为{"合同编号": {"value":xxx, "raw_text":xxx}, 
                            "甲方": {"value":xxx, "raw_text":xxx}, 
                            "乙方": {"value":xxx, "raw_text":xxx}}  
      
    返回：  
    处理后的DataFrame  
    """  
    columns = df.columns.tolist()
    n_columns = len(columns)

    # 1️⃣ 合同信息行（只填前两列）
    contract_rows = []
    for key, dic in contract_info.items():
        row = [""] * n_columns
        row[0] = key
        if n_columns > 1:
            row[1] = dic["value"]
        contract_rows.append(row)
    contract_df = pd.DataFrame(contract_rows, columns=columns)

    # 2️⃣ 空行
    blank_df = pd.DataFrame([[""] * n_columns], columns=columns)

    # 3️⃣ 把原表头变成普通数据行
    header_row_df = pd.DataFrame([columns], columns=columns)

    # 4️⃣ 原数据（重置索引避免错位）
    data_df = df.reset_index(drop=True)

    # 5️⃣ 拼接：合同信息 + 空行 + 表头行 + 数据
    result_df = pd.concat(
        [contract_df, blank_df, header_row_df, data_df],
        ignore_index=True
    )

    return result_df


def export_contract_excel(file_path, df, contract_info):
    """
    导出Excel格式：
    1. 合同信息表（加框线 + 第一列加粗）
    2. 空一行
    3. 数据表（加框线 + 第一行加粗）
    """

    # 创建工作簿
    wb = Workbook()
    ws = wb.active
    ws.title = "合同表"

    # 边框样式（细框线）
    thin = Side(style="thin")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    current_row = 1
    n_columns = len(df.columns)

    # =========================
    # 第一部分：合同信息表
    # 第一列加粗 + 加框线
    # =========================
    start_contract_row = current_row

    for key, dic in contract_info.items():
        # 写入名称和值
        ws.cell(row=current_row, column=1, value=key)
        ws.cell(row=current_row, column=2, value=dic["value"])

        # 第一列加粗
        ws.cell(row=current_row, column=1).font = Font(bold=True)

        # 设置边框（只给前两列加框）
        for col in range(1, 3):
            cell = ws.cell(row=current_row, column=col)
            cell.border = border
            cell.alignment = Alignment(vertical="center")

        current_row += 1

    end_contract_row = current_row - 1

    # （可选）给合同信息表外框加粗一点更美观
    for r in range(start_contract_row, end_contract_row + 1):
        for c in range(1, 3):
            ws.cell(row=r, column=c).border = border

    # 空一行（分隔）
    current_row += 1

    # =========================
    # 第二部分：数据表
    # 第一行加粗 + 整体加框线
    # =========================
    header_row = current_row

    # 写表头（加粗）
    for col_idx, col_name in enumerate(df.columns, start=1):
        cell = ws.cell(row=current_row, column=col_idx, value=col_name)
        cell.font = Font(bold=True)
        cell.border = border
        cell.alignment = Alignment(horizontal="center", vertical="center")

    current_row += 1

    # 写数据（加框线）
    for _, row in df.iterrows():
        for col_idx, value in enumerate(row, start=1):
            cell = ws.cell(row=current_row, column=col_idx, value=value)
            cell.border = border
            cell.alignment = Alignment(vertical="center")
        current_row += 1

    # =========================
    # 自动列宽（更美观）
    # =========================
    for col in range(1, n_columns + 1):
        max_length = 0
        col_letter = get_column_letter(col)

        for row in ws.iter_rows(min_col=col, max_col=col):
            for cell in row:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[col_letter].width = max_length + 4

    # 保存文件
    wb.save(file_path)


import requests
import json

# 配置大模型API地址
LLM_EXTRACT_PORT = 8000
API_URL = f"http://localhost:{LLM_EXTRACT_PORT}/v1/completion"  # 根据实际部署端口修改

def extract_fields(markdown_text, target_fields):  
    """  
    通用字段提取函数（适配v1/completion路由）  
    :param markdown_text: 待解析的Markdown文本  
    :param target_fields: 目标字段列表，如["合同编号", "甲方", "标的物"]  
    :return: 结构化提取结果  
    """  
    # 构建结构化提示词（纯文本格式）  
    prompt = (  
        "你是一位专业的数据提取助手，请严格按以下规则提取信息：\n"  
        "1. 仅提取用户指定的字段：" + ', '.join(target_fields) + "\n"  
        "2. 每个字段只返回实际值，禁止包含置信度、注释等元数据\n"  
        "3. 表格数据转换为列表结构，每个条目仅保留：标的物名称、标的物编号、标的物数量\n"  
        "4. 输出必须为纯JSON格式，禁止包含其他说明文本\n\n"  
        "输入文本：\n" + markdown_text  
    )  
      
    # 构建API请求体  
    payload = {
        "prompt": prompt,  
        "response_format": "json_object"  
    }  
  
    try:  
        # 调用大模型API  
        response = requests.post(API_URL, json=payload, timeout=10)  
        response.raise_for_status()  
          
        # 解析响应  
        result = response.json()  
          
        # 后处理验证  
        if "items" in result:  
            for item in result["items"]:  
                if "quantity" in item:  
                    try:  
                        item["quantity"] = int(item["quantity"])  
                    except ValueError:  
                        item["quantity"] = None  # 标记无效值  
          
        return result  
          
    except requests.exceptions.RequestException as e:  
        return {"error": f"API请求失败: {str(e)}"}  
    except json.JSONDecodeError:  
        return {"error": "响应解析失败"}

# 修复OCR处理结果
def normalize_markdown(md: str) -> str:
    # 1. 去除页眉页脚（常见噪音）
    md = remove_header_footer(md)
    # 2. 修复断行（OCR常见问题）
    md = fix_line_breaks(md)
    # 3. 合并被拆分的段落
    md = merge_paragraphs(md)
    return md

# 字段抽取
def extract_pipeline(pdf_path, ocr_engine):
    # 1. OCR转Markdown（可切换后端）
    markdown = ocr_engine.to_markdown(pdf_path)
    # 2. 标准化（统一语义结构）
    normalized_md = normalize_markdown(markdown)
    # 3. LLM语义抽取（同一个Prompt）
    result = llm_extract(normalized_md)
    return result

TARGET_FIELDS = {
    "合同编号",
    "甲方",
    "乙方",
}

def _clean_and_parse_json(content: str):
    if not content:
        return None

    content = content.strip()

    # 1. 去掉 ```json ``` 代码块包裹（最关键修复点）
    content = re.sub(r"^```json\s*", "", content, flags=re.IGNORECASE)
    content = re.sub(r"^```\s*", "", content)
    content = re.sub(r"\s*```$", "", content)
    content = content.strip()

    # 2. 从文本中提取第一个 JSON 对象（适配模型多说废话的情况）
    json_match = re.search(r"\{.*\}", content, re.S)
    if json_match:
        content = json_match.group(0)

    try:
        return json.loads(content)
    except Exception as e:
        print("JSON解析失败:", e)
        print("清洗后的content:", content)
        return None

def llm_extract(client, markdown_text: str, model="/root/share/new_models/qwen3/Qwen3-0.6B"):
    # system_prompt = EXTRACT_FIELDS_PROMPT
    system_prompt = EXTRACT_FIELDS_WITH_RAW_PROMPT
    user_prompt = f"""
    以下是OCR解析后的合同Markdown文本：
    {markdown_text}
    """
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
    response = client.chat_completions(
        messages=messages,
        model=model,
        temperature=0.0,        # 抽取任务必须低温
        top_p=0.9,
        max_tokens=1024,        # 抽取不需要太长输出
        presence_penalty=0.0,
        frequency_penalty=0.0,
        stream=False,
        # vLLM 已开启 auto-tool-choice
        stop=None
    )
    message = response["choices"][0]["message"]
    # 优先解析 tool call（如果模型调用了函数）
    if "tool_calls" in message and message["tool_calls"]:
        try:
            args_str = message["tool_calls"][0]["function"]["arguments"]
            return json.loads(args_str)
        except Exception as e:
            print(f"工具解析失败: {e}")

    # 兜底：如果模型没触发tool call，强制解析JSON
    content = message.get("content", "")
    print(content)
    data = _clean_and_parse_json(content)

    if data is not None:
        # 3. 过滤掉不需要的字段（如 标的物名称/编号/数量）
        return {
            "合同编号": data.get("合同编号"),
            "甲方": data.get("甲方"),
            "乙方": data.get("乙方"),
            # "raw_output": content
        }

    # 4. 最终强兜底（系统绝不崩）
    return {
        "合同编号": None,
        "甲方": None,
        "乙方": None,
        # "raw_output": content
    }

def locate_raw_text(raw_text, global_text, char_index_map):
    """
    定位 raw_text 在 global_text 中的所有出现位置，
    并映射到 span 内的起止位置
    """
    results = []
    if not raw_text:
        return results
    # if not raw_text:
    #     return []
    start = 0
    while True:
        idx = global_text.find(raw_text, start)
        if idx == -1:
            break
        end_idx = idx + len(raw_text) - 1
        span_positions = {}
        for global_pos in range(idx, end_idx + 1):
            mapping = char_index_map[global_pos]
            span_key = mapping["span_key"]
            span_char_index = mapping["span_char_index"]

            if span_key not in span_positions:
                span_positions[span_key] = {
                    "start": span_char_index,
                    "end": span_char_index
                }
            else:
                span_positions[span_key]["end"] = span_char_index

        # 转成 list
        span_list = []
        for span_key, pos in span_positions.items():
            span_list.append({
                "span_key": span_key,
                "start": pos["start"],
                "end": pos["end"]
            })
        results.append(span_list)
        start = idx + 1
    return results

def rec_raw_text_bbox(span_lists, location_map):
    bbox_lists = []
    for span_list in span_lists:
        bbox_list = []
        for span in span_list:
            span_key = span["span_key"]
            start = span["start"]
            end = span["end"]
            span_bbox = location_map[span_key]["bbox"]
            span_content = location_map[span_key]["content"]
            span_page = location_map[span_key]['page']
            avg_char_width = (span_bbox[2] - span_bbox[0]) / len(span_content)
            x0 = span_bbox[0] + start * avg_char_width
            y0 = span_bbox[1]
            x1 = span_bbox[0] + end * avg_char_width
            y1 = span_bbox[3]
            bbox_list.append({"page":span_page, "bbox":(x0,y0,x1,y1)})
        bbox_lists.append(bbox_list)
    return bbox_lists

# 测试用例
if __name__ == "__main__":
    # 提取表格测试
#     test_str = '''合同编号:1234567
# 甲方:甲公司
# 乙方:乙公司
# <table><tr><td>标的物名称</td><td>标的物编号</td><td>标的物数量</td></tr><tr><td>A</td><td>2233</td><td>1</td></tr><tr><td>B</td><td>4457</td><td>2</td></tr></table>'''
    
#     df = extract_table_to_excel(test_str)
#     # 保存到Excel
#     output_file = 'output.xlsx'
#     if not os.path.exists(OUT_DIR):
#         os.makedirs(OUT_DIR)
#     df.to_excel(os.path.join(OUT_DIR, output_file), index=False)
#     print(f'表格已成功保存到：{os.path.join(OUT_DIR, output_file)}')
    # -----------
    # 字段提取测试
    # -----------
#     markdown_sample = """合同编号:1234567
# 甲方:甲公司
# 乙方:乙公司
# |标的物名称|标的物编号|标的物数量|
# |---------|---------|---------|
# |A        |2233     |1        |
# |B        |4457     |2        |"""
    markdown_sample = """合同序号:1234567
    买方:甲公司
    卖方:乙公司
    |标的物名称|标的物编号|标的物数量|
    |---------|---------|---------|
    |A        |2233     |1        |
    |B        |4457     |2        |"""
    target_fields = ["合同编号", "甲方", "标的物"]
    client = Qwen3Client()
    extracted_data = llm_extract(client, markdown_sample)
    print(json.dumps(extracted_data, indent=2, ensure_ascii=False))