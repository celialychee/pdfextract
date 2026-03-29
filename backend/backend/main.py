import os
import json
from ocr_engine import OCREngine
from utils import llm_extract, locate_raw_text, rec_raw_text_bbox
from utils import extract_table_to_excel, insert_contract_info, export_contract_excel
from pdf_annotation import highlight_bbox_in_pdf
from client import Qwen3Client

FIXED_FIELDS = ["合同编号", "甲方", "乙方"]

def main():
    # ocr
    INPUT_DIR = "./input"
    # INPUT_NAME = "合同信息提取模板_multipages.pdf"
    INPUT_NAME = "合同信息提取模板2_multipages.pdf"
    OUTPUT_DIR = "./output"
    ENGINE_NAME = "monkeyocr"
    ENGINE_PORT = 9122
    engine = OCREngine(ENGINE_NAME, ENGINE_PORT)
    engine.to_markdown(INPUT_DIR, INPUT_NAME, OUTPUT_DIR)
    md_content = engine.info["raw_markdown"]
    location_map = engine.info["location_map"]
    global_text = engine.info["global_text"]
    print(global_text)
    char_index_map = engine.info["char_index_map"]
    # 字段匹配
    client = Qwen3Client()
    fields = ["合同编号", "甲方", "乙方"]
    extracted_data = llm_extract(client, md_content)
    formatted_extracted_data = json.dumps(extracted_data, indent=2, ensure_ascii=False)
    # 原文位置匹配
    field_pos = {}
    page_bboxes = {}
    print(formatted_extracted_data)
    for field in extracted_data:
        if field in FIXED_FIELDS:
            raw_text = extracted_data[field]["raw_text"]
            span_lists = locate_raw_text(raw_text, global_text, char_index_map)
            page_bbox_lists = rec_raw_text_bbox(span_lists, location_map)
            # 找到全文中第一个出现的位置
            field_pos[field] = page_bbox_lists[0]
            # 加入高亮列表
            for page_bbox in field_pos[field]:
                page = page_bbox["page"]
                bbox = page_bbox["bbox"]
                if page not in page_bboxes:
                    page_bboxes[page] = [bbox]
                else:
                    page_bboxes[page].append(bbox)
    # 标的物表格位置匹配
    df, html_table= extract_table_to_excel(md_content)
    # complete_df = insert_contract_info(df, extracted_data)
    raw_text = html_table
    print(raw_text)
    span_lists = locate_raw_text(raw_text, global_text, char_index_map)
    print(span_lists)
    page_bbox_lists = rec_raw_text_bbox(span_lists, location_map)
    # 找到全文中第一个出现的位置
    print(page_bbox_lists)
    pos = page_bbox_lists[0]
    # 加入高亮列表
    for page_bbox in pos:
        page = page_bbox["page"]
        bbox = page_bbox["bbox"]
        if page not in page_bboxes:
            page_bboxes[page] = [bbox]
        else:
            page_bboxes[page].append(bbox)
    # 保存表格输出
    base_name = INPUT_NAME.split('.')[0]
    output_file = f'{base_name}.xlsx'
    if not os.path.exists(os.path.join(OUTPUT_DIR, ENGINE_NAME)):
        os.makedirs(os.path.join(OUTPUT_DIR, ENGINE_NAME))
    # complete_df.to_excel(os.path.join(OUTPUT_DIR, ENGINE_NAME, output_file), index=False, header=False)
    xlsx_path = os.path.join(OUTPUT_DIR, ENGINE_NAME, output_file)
    export_contract_excel(xlsx_path, df, extracted_data)
    print(f'表格已成功保存到：{os.path.join(OUTPUT_DIR, ENGINE_NAME, output_file)}')
    # 高亮标记pdf
    input_path = os.path.join(INPUT_DIR, INPUT_NAME)
    base_name = INPUT_NAME.split('.')[0]
    if not os.path.exists(os.path.join(OUTPUT_DIR, "annoted_pdf", ENGINE_NAME)):
        os.makedirs(os.path.join(OUTPUT_DIR, "annoted_pdf", ENGINE_NAME))
    output_path = os.path.join(OUTPUT_DIR, "annoted_pdf", ENGINE_NAME, f"{base_name}_monkeyocr.pdf")
    highlight_bbox_in_pdf(input_path, output_path, page_bboxes)


if __name__ == "__main__":
    main()
                