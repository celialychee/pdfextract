import os
import re
import json
import requests
from zipfile import ZipFile  
from io import BytesIO
from paddleocr import PaddleOCRVL


class OCREngine:
    def __init__(self, ocr_engine_name, port):
        self.info = {
        "raw_markdown": None,  # 提取的markdown字符串内容
        "normalized_markdown": None,
        "extracted_json": None,
        "location_map": None,  # 文本块的位置
        "global_text": None,
        "char_index_map": None,
        "ocr_engine": {"name":ocr_engine_name, "port":port}
        }

    def to_markdown(self, input_dir, input_name, out_dir):
        port = self.info["ocr_engine"]["port"]
        file_path = os.path.join(input_dir, input_name)
        base_name = input_name.split('.')[0]
        if self.info["ocr_engine"]["name"] == "mineru":
            url = f"http://localhost:{port}/file_parse"
            files = {"files": open(file_path, "rb")}
            data = {
                "backend": "hybrid-auto-engine",
                "return_md": "true"
            }
            response = requests.post(url, files=files, data=data)
            result = response.json()
            # 获取 Markdown 内容
            if response.status_code == 200:
                # 响应结构: {"results": {"filename": {"md_content": "markdown内容"}}}
                for filename, content in result["results"].items():
                    md_content = content.get("md_content")
                    if md_content:
                        print(f"文件 {filename} 的 Markdown 内容:")
                        print(md_content)
                        self.info["raw_markdown"] = md_content
                        # 保存到文件
                        with open(os.path.join(out_dir, f"{input_name}_mineru.md"), "w", encoding="utf-8") as f:
                            f.write(md_content)
            else:
                print(f"错误: {result.get('error', '未知错误')}")
        elif self.info["ocr_engine"]["name"] == "monkeyocr":
            url = f"http://localhost:{port}/parse"
            with open(file_path, "rb") as f:
                files = {"file": (input_name, f, "application/pdf")}
                r = requests.post(url, files=files)
                resp = r.json()
                # 下载 ZIP 并读取
                zip_url = f"http://localhost:{port}{resp['download_url']}"  
                r = requests.get(zip_url)
                md_content = None
                location_content = None
                with ZipFile(BytesIO(r.content)) as zf:  
                    for name in zf.namelist():
                        if md_content and location_content:
                            break
                        # 获取markdown文件 
                        if name.endswith(".md"):  
                            md_content = zf.read(name).decode("utf-8")  
                            continue
                        # 获取文本字符位置
                        if name.endswith('_middle.json'):
                            data = json.loads(zf.read(name))
                            formatted_data = json.dumps(data, indent=4)
                            # # 保存到文件
                            # with open(os.path.join(out_dir, "monkeyocr", f"{base_name}_monkey.json"), "w", encoding="utf-8") as f:
                            #     f.write(formatted_data)
                            self.parse_ocr_location(data)
                            continue
                if not os.path.exists(os.path.join(out_dir, "monkeyocr")):
                    os.makedirs(os.path.join(out_dir, "monkeyocr"))
                # 保存到文件
                self.info["raw_markdown"] = md_content
                with open(os.path.join(out_dir, "monkeyocr", f"{base_name}_monkey.md"), "w", encoding="utf-8") as f:
                # with open(os.path.join(out_dir, f"{base_name}_monkey.md"), "w", encoding="utf-8") as f:
                    f.write(md_content)
        elif self.info["ocr_engine"]["name"] == "paddleocr":
            pipeline = PaddleOCRVL(
                layout_detection_model_dir='/root/paddleocr/models/PaddlePaddle/PP-DocLayoutV3',
                vl_rec_model_dir='/root/paddleocr/models/PaddlePaddle/vllm serve PaddlePaddle/PaddleOCR-VL-1.5-0.9B',
                device='gpu:0',
                precision='fp32',
                vl_rec_backend='vllm-server',
                vl_rec_server_url=f"http://localhost:{port}/v1",
            )
            output = pipeline.predict(file_path, use_seal_recognition = True)
            for res in output:
                res.print()
                # res.save_to_json(save_path=out_dir)
                if not os.path.exists(os.path.join(out_dir, "paddleocr")):
                    os.makedirs(os.path.join(out_dir, "paddleocr"))
                # res.save_to_markdown(save_path=os.path.join(out_dir, "paddleocr", f"{input_name.split(".")[0]}_paddleocr.md"))
                base_name = input_name.split('.')[0]
                res.save_to_markdown(save_path=os.path.join(out_dir, f"{base_name}_paddleocr.md"))
                md_content = res.markdown['markdown_texts']
                # if md_content:
                #     print(f"文件 {input_name} 的 Markdown 内容:")
                #     print(md_content)
                #     self.info["raw_markdown"] = md_content
                #     # 保存到文件
                #     out_name = input_name.split()[0]
                #     with open(os.path.join(out_dir, f"{out_name}_paddleocr.md"), "w", encoding="utf-8") as f:
                #         f.write(md_content)
                # print(res.markdown)
                # print(res.json)
        # else:
        #     pass
        return md_content
    
    # 解析OCR位置信息的函数  
    def parse_ocr_location(self, ocr_data):
        if self.info["ocr_engine"]["name"] == "monkeyocr":
            location_map = {}
            for page_idx, page in enumerate(ocr_data['pdf_info']):
                for block in page['para_blocks']:
                    block_type = block['type']
                    if block_type == 'text' or block_type == 'title':
                        for line_idx, line in enumerate(block['lines']):
                            for span_idx, span in enumerate(line['spans']):
                                content = span['content']
                                # 清洗不可见字符
                                clean_content = re.sub(r'[\x00-\x1F\x7F-\x9F]', '', content)  
                                bbox = span['bbox']  
                                span_key = f"{page_idx}-{block['index']}-{line_idx}-{span_idx}-text"
                                # 记录span级位置信息
                                if span_key not in location_map:  
                                    location_map[span_key] = {
                                        'type': block['type'],  # 类型:'text' 'table'
                                        'page': page_idx,  # 页码
                                        'block': block['index'],  # block序号
                                        'line': line_idx,  # line序号
                                        'span': span_idx,  # span序号
                                        'content': clean_content,  # 文本内容
                                        'bbox': bbox  # 左上角为原点，四个值依次为左上角 x0、左上角 y0、右下角 x1、右下角 y1
                                    }
                    elif block_type == 'table':
                        for line_idx, line in enumerate(block['blocks'][0]['lines']):
                            for span_idx, span in enumerate(line['spans']):
                                content = span['html']
                                bbox = span['bbox']
                                span_key = f"{page_idx}-{block['index']}-{line_idx}-{span_idx}-table"
                                # 记录span级位置信息
                                if span_key not in location_map:  
                                    location_map[span_key] = {
                                        'type': block['type'],  # 类型:'text' 'table'
                                        'page': page_idx,  # 页码
                                        'block': block['index'],  # block序号
                                        'line': line_idx,  # line序号
                                        'span': span_idx,  # span序号
                                        'content': content,  # 文本内容
                                        'bbox': bbox  # 左上角为原点，四个值依次为左上角 x0、左上角 y0、右下角 x1、右下角 y1
                                    }
            self.info["location_map"] = location_map
            global_text = ""
            char_index_map = []  
            # 用于记录 global_text 中每个字符属于哪个 span 以及 span 内偏移
            for span_key in sorted(location_map.keys()):
                span = location_map[span_key]
                text = span["content"]
                for i, ch in enumerate(text):
                    char_index_map.append({
                        "span_key": span_key,
                        "span_char_index": i
                    })

                global_text += text
            self.info["global_text"] = global_text
            self.info["char_index_map"] = char_index_map


if __name__ == "__main__":
    # ===============
    # ---paddleocr---
    # ===============
    # engine = OCREngine("paddleocr", 9123)
    # md_content = engine.to_markdown("./input", "合同信息提取模板.pdf", "./output")
    # print(md_content)
    # ===============
    # ---monkeyocr---
    # ===============
    engine = OCREngine("monkeyocr", 9122)
    # md_content = engine.to_markdown("./input", "合同信息提取模板.pdf", "./output")
    md_content = engine.to_markdown("./input", "合同信息提取模板_multipages.pdf", "./output")
    # print(md_content)
