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
from PIL import Image

OUT_DIR = "./output"

def clean_html_table(html_string):
    """
    清理HTML表格中多余的样式和属性
    :param html_string: 原始HTML表格字符串
    :return: 清理后的HTML字符串
    """
    soup = BeautifulSoup(html_string, 'html.parser')
    
    # 清理表格属性
    table = soup.find('table')
    if table:
        table.attrs = {}
        
    # 清理所有单元格属性
    for td in soup.find_all('td'):
        td.attrs = {}
    
    return str(soup)

def extract_table_to_excel(input_str):
    """
    从包含HTML表格的字符串中提取表格数据并保存为Excel文件
    参数:
    input_str (str): 包含HTML表格的输入字符串
    返回:
    str: 生成的Excel文件路径
    """
    # # 提取HTML表格部分
    # start_index = input_str.find('<table>')
    # end_index = input_str.find('</table>') + len('</table>')
    # 提取HTML表格部分(适配带样式table)
    start_index = input_str.find('<table')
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

def vlm_select_best_image(client,
    image_paths: str,
    target_field: str,
    model: str = "/root/models/Qwen/Qwen3.5-9B"):
    '''
    使用VLM（视觉语言模型）从指定目录筛选最符合目标字段的图片

    Args:
        client: 兼容OpenAI接口的VLM客户端对象（若为None则使用transformers原生加载）
        image_paths (str): 图片目录路径（如"./images"）
        target_field (str): 用户定义的目标字段（如"封装尺寸图"）
        model (str, optional): VLM模型路径/名称，默认llava-1.5-7b-hf
        device (str, optional): 运行设备（"cuda"/"cpu"），自动检测则传None

    Returns:
        dict: 包含筛选结果的字典，示例：
              {
                  "best_image_path": "/path/to/best_img.png",
                  "match_score": 9.5,
                  "all_scores": {"/path/to/img1.png": 8.0, "/path/to/img2.png": 9.5}
              }
    '''
    # 1. 加载图片列表（过滤有效格式）
    # image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif')
    # image_paths = [
    #     os.path.join(image_dir, f)
    #     for f in os.listdir(image_dir)
    #     if os.path.isfile(os.path.join(image_dir, f)) and f.lower().endswith(image_extensions)
    # ]
    if not image_paths:
        return {
            "best_image_path": None,
            "match_score": 0.0,
            "all_scores": {}
        }

    # 2. 使用OpenAI兼容客户端调用（和你原代码风格对齐）
    def vlm_score_image(image_path, target_field):
        """客户端调用VLM评分函数"""
        try:
            # 构造OpenAI格式消息（支持图片URL/本地路径，需客户端兼容）
            messages = [
                {"role": "system", "content": VLM_MATCH_PROMPT},
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": f"目标字段：{target_field}\n请按要求输出评分JSON"},
                        {"type": "image_url", "image_url": {"url": f"file://{os.path.abspath(image_path)}"}}
                    ]
                }
            ]
            # 调用客户端（和你原代码的chat_completions参数对齐）
            response = client.chat_completions(
                messages=messages,
                model=model,
                temperature=0.0,
                top_p=0.9,
                max_tokens=100,
                presence_penalty=0.0,
                frequency_penalty=0.0,
                stream=False,
                stop=None
            )
            # 解析响应（兼容tool call和直出JSON）
            message = response["choices"][0]["message"]
            if "tool_calls" in message and message["tool_calls"]:
                args_str = message["tool_calls"][0]["function"]["arguments"]
                data = json.loads(args_str)
            else:
                data = _clean_and_parse_json(message.get("content", ""))
            return data.get("match_score", 0.0) if data else 0.0
        except Exception as e:
            print(f"图片{image_path}评分失败: {e}")
            return 0.0

    # 3. 遍历图片计算评分
    all_scores = {}
    for img_path in image_paths:
        score = vlm_score_image(img_path, target_field)
        # 校准评分范围（0-10）
        score = max(0.0, min(10.0, float(score)))
        all_scores[img_path] = score
        print(f"图片 {img_path} 匹配度: {score:.1f}/10")

    # 4. 筛选最高分图片（兜底逻辑：无有效评分时返回第一个）
    if all_scores:
        best_img_path = max(all_scores.items(), key=lambda x: x[1])[0]
        best_score = all_scores[best_img_path]
    else:
        best_img_path = image_paths[0] if image_paths else None
        best_score = 0.0

    # 5. 返回结构化结果（和你原代码的返回格式对齐）
    return {
        "best_image_path": best_img_path,
        "match_score": best_score,
        "all_scores": all_scores
    }

def build_fields_description(fields_list):
    """
    将字段列表转换为提示词可读的描述格式
    输入: [{'name': '合同编号', 'type': 'text', 'description': '...'}, ...]
    输出: 格式化的字符串
    """
    lines = []
    for i, field in enumerate(fields_list, 1):
        name = field['name']
        f_type = field.get('type', 'text')
        desc = field.get('description', '无具体描述，请根据上下文语义推断')
        
        # 构建每一行的描述，强调语义定义
        line = f"{i}. **{name}** (类型: {f_type}): {desc}"
        lines.append(line)
    
    return "\n".join(lines)

def llm_extract(client, markdown_text: str, fields, model="/root/share/new_models/qwen3/Qwen3-0.6B"):
    '''
    使用大语言模型从OCR解析的Markdown文本中提取指定字段信息

    Args:
        client: 支持OpenAI兼容接口的LLM客户端对象，需包含chat_completions方法
        markdown_text (str): 经过OCR解析后的合同Markdown格式文本
        fields (list): 需要提取的字段名称列表，如["合同编号", "甲方", "乙方"]
        model (str, optional): 使用的LLM模型路径，默认使用Qwen3-0.6B模型

    Returns:
        dict: 包含指定字段的字典，示例：{"合同编号": "HT20240001", "甲方": "XX公司", "乙方": "YY集团"}
              若字段未提取到则对应值为None，如{"合同编号": None, "甲方": None}
    '''
    # system_prompt = EXTRACT_FIELDS_PROMPT
    # system_prompt = EXTRACT_FIELDS_WITH_RAW_PROMPT
    fields_text = build_fields_description(fields)
    print(fields_text)
    system_prompt = EXTRACT_FIELDS_WITH_ADAPTIVE_PROMPT.format(fields_text=fields_text) 
    print(system_prompt)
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
        return_json = {}
        # # 3. 过滤掉不需要的字段（如 标的物名称/编号/数量）
        # return {
        #     "合同编号": data.get("合同编号"),
        #     "甲方": data.get("甲方"),
        #     "乙方": data.get("乙方"),
        #     # "raw_output": content
        # }
        for field in fields:
            return_json[field["name"]] = data.get(field["name"])
        return return_json

    # 4. 最终强兜底（系统绝不崩）
    # return {
    #     "合同编号": None,
    #     "甲方": None,
    #     "乙方": None,
    #     # "raw_output": content
    # }
    return {field: None for field in fields}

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
# #     markdown_sample = """合同编号:1234567
# # 甲方:甲公司
# # 乙方:乙公司
# # |标的物名称|标的物编号|标的物数量|
# # |---------|---------|---------|
# # |A        |2233     |1        |
# # |B        |4457     |2        |"""
#     markdown_sample = """合同序号:1234567
#     买方:甲公司
#     卖方:乙公司
#     |标的物名称|标的物编号|标的物数量|
#     |---------|---------|---------|
#     |A        |2233     |1        |
#     |B        |4457     |2        |"""
#     target_fields = ["合同编号", "甲方", "标的物"]
#     client = Qwen3Client()
#     extracted_data = llm_extract(client, markdown_sample)
#     print(json.dumps(extracted_data, indent=2, ensure_ascii=False))
    # -----------
    # 图片匹配测试
    # -----------
    img_dir = "/root/pdf2excel/backend/output/monkeyocr/images/C78960_环境光传感器_BH1750FVI-TR_规格书_环境光传感器_BH1750FVI-TR_英文规格书"
    img_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif')
    img_paths = [
        os.path.join(img_dir, f)
        for f in os.listdir(img_dir)
        if os.path.isfile(os.path.join(img_dir, f)) and f.lower().endswith(img_extensions)
    ]
    target_field = "封装尺寸图"
    client = Qwen3Client(base_url="http://localhost:54258")
    extracted_data = vlm_select_best_image(client, img_paths, target_field)
    print(json.dumps(extracted_data, indent=2, ensure_ascii=False))
    # ---------------
    # 去除HTML多余属性
    # ---------------
    # # 读取原始HTML数据
    # html_data = '''<table border=1 style='margin: auto; word-wrap: break-word;'>
    # <tr><td style='text-align: center; word-wrap: break-word;'>标的物名称</td>
    # <td style='text-align: center; word-wrap: break-word;'>标的物编号</td>
    # <td style='text-align: center; word-wrap: break-word;'>标的物数量</td></tr>
    # <tr><td style='text-align: center; word-wrap: break-word;'>A</td>
    # <td style='text-align: center; word-wrap: break-word;'>2233</td>
    # <td style='text-align: center; word-wrap: break-word;'>1</td></tr>
    # <tr><td style='text-align: center; word-wrap: break-word;'>B</td>
    # <td style='text-align: center; word-wrap: break-word;'>4457</td>
    # <td style='text-align: center; word-wrap: break-word;'>2</td></tr>
    # </table>'''

    # # 执行清理并输出结果
    # clean_result = clean_html_table(html_data)
    # print(clean_result)