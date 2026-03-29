from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import shutil
import os
from pathlib import Path
import uuid
from pydantic import BaseModel
import json
from ocr_engine import OCREngine
from utils import llm_extract, locate_raw_text, rec_raw_text_bbox
from pdf_annotation import highlight_bbox_in_pdf
from client import Qwen3Client


API_PORT = 8888  # uvicorn main:app --reload --port 8888

app = FastAPI()
# app.mount("/pdf", StaticFiles(directory="./input"), name="pdf")
app.mount(
    "/pdf", 
    StaticFiles(directory="./input"), 
    name="pdf",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 用于缓存当前文档上下文（很关键）
DOC_CACHE = {
    "global_text": None,
    "location_map": None,
    "char_index_map": None,
    "md_content": None,
}

class RematchRequest(BaseModel):
    field_name: str
    new_value: str

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    # 1️⃣ 生成安全唯一文件名（避免覆盖 & 注入）
    suffix = Path(file.filename).suffix
    safe_name = f"{uuid.uuid4().hex}{suffix}"
    input_path = f"./input/{safe_name}"
    # 2️⃣ 保存文件（更简洁）
    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    # 3️⃣ OCR解析
    engine = OCREngine("monkeyocr", 9122)
    engine.to_markdown("./input", safe_name, "./output")

    info = engine.info  # ⭐ 简化引用
    # 4️⃣ 缓存关键上下文（给 extract / rematch 用）
    DOC_CACHE["global_text"] = info["global_text"]
    DOC_CACHE["location_map"] = info["location_map"]
    DOC_CACHE["char_index_map"] = info["char_index_map"]
    DOC_CACHE["md_content"] = info["raw_markdown"]  # ⭐ 强烈建议一起缓存

    # 5️⃣ 返回最小必要数据（更快更干净）
    return {
        "md_content": info["raw_markdown"],  # extract要用
        "pdf_url": f"http://localhost:{API_PORT}/pdf/{safe_name}"
    }

@app.post("/extract")
async def extract_fields(data: dict):
    # 从缓存拿，不再要求前端传
    md_content = DOC_CACHE["md_content"]
    print(md_content)
    global_text = DOC_CACHE["global_text"]
    location_map = DOC_CACHE["location_map"]
    char_index_map = DOC_CACHE["char_index_map"]
    if md_content is None:
        return {"error": "No document uploaded"}

    fields = data["fields"]
    print(fields)
    
    try:
        client = Qwen3Client()
        extracted_data = llm_extract(client, md_content, fields, model="/root/share/new_models/qwen3/Qwen3-0.6B") or {}

        field_pos = {}
        page_bboxes = {}
        for field in extracted_data:
            if field != "raw_output":
                raw_text = extracted_data[field]["raw_text"]
                span_lists = locate_raw_text(
                    raw_text,
                    global_text,
                    char_index_map
                )
                page_bbox_lists = rec_raw_text_bbox(
                    span_lists,
                    location_map
                )
                field_pos[field] = page_bbox_lists[0] if page_bbox_lists else []
                for item in field_pos[field]:
                    page = item["page"]
                    bbox = item["bbox"]
                    page_bboxes.setdefault(page, []).append(bbox)
        print(f"field_pos:{field_pos}")
        return {
            "fields": extracted_data,
            "field_positions": field_pos,
            "page_bboxes": page_bboxes
        }
    except Exception as e:
        # 捕获所有异常，返回友好错误
        return {"error": f"字段提取失败：{str(e)}"}
    # return {
    #     # {"合同编号": {
    #     #     "value": "...",
    #     #     "raw_text": "合同编号：XXX"
    #     # },
    #     #  "甲方":{
    #     #     "value": "...",
    #     #     "raw_text": "买方：XXX"
    #     # },
    #     #  "乙方":{
    #     #     "value": "...",
    #     #     "raw_text": "卖方：XXX"
    #     # },
    #     # }
    #     "fields": extracted_data,
    #     # {"field":[{"page":page_num, "bbox":(x0,y0,x1,y1)},{"page":xx, "bbox":(...)}]}
    #     "field_positions": field_pos,
    #     # {page_num:[(x0,y0,x1,y1),(...)], page_num:[(x0,y0,x1,y1),(...)], ...}
    #     "page_bboxes": page_bboxes
    # }

# @app.post("/rematch")
# async def rematch(req: RematchRequest):
#     """
#     双击字段后重新匹配原文位置
#     """
#     global_text = DOC_CACHE["global_text"]
#     location_map = DOC_CACHE["location_map"]
#     char_index_map = DOC_CACHE["char_index_map"]

#     if not global_text:
#         return {"error": "No document loaded"}
#     # 1️⃣ 用新值在全文中定位
#     span_lists = locate_raw_text(
#         req.new_value,
#         global_text,
#         char_index_map
#     )
#     if not span_lists:
#         return {
#             "positions": [],
#             "page_bboxes": {}
#         }
#     # 2️⃣ 恢复bbox
#     page_bbox_lists = rec_raw_text_bbox(
#         span_lists,
#         location_map
#     )
#     # 3️⃣ 转成前端可用格式
#     page_bboxes = {}
#     for page, bbox in page_bbox_lists:
#         page_bboxes.setdefault(page, []).append(bbox)
#     return {
#         "field_name": req.field_name,
#         "positions": page_bbox_lists,
#         "page_bboxes": page_bboxes
#     }