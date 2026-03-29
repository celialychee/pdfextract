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
        "imgspath_spankeys": None,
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
                '''
                imgs_content = {  
                    "images/original_name_img_001.png": b'\x89PNG\r\n\x1a\n...',  # 二进制图片数据  
                    "images/original_name_img_002.png": b'\x89PNG\r\n\x1a\n...',  # 二进制图片数据  
                    # ...  
                }
                '''
                imgs_content = {}
                with ZipFile(BytesIO(r.content)) as zf:  
                    for name in zf.namelist():
                        # if md_content and location_content:
                        #     break
                        # 获取markdown文件 
                        if name.endswith(".md"):  
                            md_content = zf.read(name).decode("utf-8")  
                            continue
                        # 获取文本字符位置
                        if name.endswith('_middle.json'):
                            data = json.loads(zf.read(name))
                            formatted_data = json.dumps(data, indent=4)
                            # 保存到文件
                            with open(os.path.join(out_dir, "monkeyocr", f"{base_name}_monkey.json"), "w", encoding="utf-8") as f:
                                f.write(formatted_data)
                            self.parse_ocr_location(data)
                            continue
                        # 获取图片文件
                        if not os.path.exists(os.path.join(out_dir, "monkeyocr", "images", f"{base_name}")):
                            os.makedirs(os.path.join(out_dir, "monkeyocr", "images", f"{base_name}"))
                        if name.startswith('images/') and (name.endswith('.png') or name.endswith('.jpg') or name.endswith('.jpeg')):  
                            img_base_name = os.path.basename(name)
                            # 判断图片的block_type是否是image
                            if img_base_name in self.info["imgspath_spankeys"]:
                                image_data = zf.read(name)
                                # imgs_content[name] = image_data
                                # 保存图片文件  
                                with open(os.path.join(out_dir, "monkeyocr", "images", f"{base_name}", img_base_name), 'wb') as f:  
                                    f.write(image_data)
                                    self.info["imgspath_spankeys"]["path"] = os.path.join(out_dir, "monkeyocr", "images", f"{base_name}", img_base_name)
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
                vl_rec_model_dir='/root/paddleocr/models/PaddlePaddle/PaddleOCR-VL-1.5-0.9B',
                device='gpu:0',
                precision='fp32',
                vl_rec_backend='vllm-server',
                vl_rec_server_url=f"http://localhost:{port}/v1",
            )
            output = pipeline.predict(file_path, use_seal_recognition = True)
            
            for res in output:
                res.print()
                # res.save_to_json(save_path=out_dir)
                if not os.path.exists(os.path.join(out_dir, "paddleocr", f"{base_name}")):
                    os.makedirs(os.path.join(out_dir, "paddleocr", f"{base_name}"))
                # res.save_to_markdown(save_path=os.path.join(out_dir, "paddleocr", f"{input_name.split(".")[0]}_paddleocr.md"))
                print(res.json)
                page_num = res.json['res']["page_index"]
                res.save_to_markdown(save_path=os.path.join(out_dir, "paddleocr", f"{base_name}", f"{page_num}.md"))
                # 提取文本块位置
                res.save_to_json(save_path=os.path.join(out_dir, "paddleocr", f"{base_name}", f"{page_num}.json"))
            # 合并成一个文件
            pages_res = list(output)  
            # Restructure pages to merge multi-page results  
            restructured_output = pipeline.restructure_pages(pages_res, merge_tables=True, concatenate_pages=True)  
            
            # Now save the merged result  
            if not os.path.exists(os.path.join(out_dir, "paddleocr", f"{base_name}")):
                os.makedirs(os.path.join(out_dir, "paddleocr", f"{base_name}"))
             
            for res in restructured_output:
                res.print()
                res.save_to_markdown(save_path=os.path.join(out_dir, "paddleocr", f"{base_name}", "merged.md"))
                res.save_to_json(save_path=os.path.join(out_dir, "paddleocr", f"{base_name}", "merged.json"))
                md_content = res.markdown['markdown_texts']
                print(md_content)
        # else:
        #     pass
        return md_content
    
    # 解析OCR位置信息的函数  
    def parse_ocr_location(self, ocr_data):
        if self.info["ocr_engine"]["name"] == "monkeyocr":
            location_map = {}
            imgspath_spankeys = {}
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
                    elif block_type == 'image':
                        for line_idx, line in enumerate(block['blocks'][0]['lines']):
                            for span_idx, span in enumerate(line['spans']):
                                image_path = span['image_path']
                                bbox = span['bbox']
                                span_key = f"{page_idx}-{block['index']}-{line_idx}-{span_idx}-image"
                                # 记录span级位置信息
                                if span_key not in location_map:
                                    location_map[span_key] = {
                                        'type': block['type'],  # 类型:'text' 'table'
                                        'page': page_idx,  # 页码
                                        'block': block['index'],  # block序号
                                        'line': line_idx,  # line序号
                                        'span': span_idx,  # span序号
                                        'content': image_path,  # 图片位置
                                        'bbox': bbox  # 左上角为原点，四个值依次为左上角 x0、左上角 y0、右下角 x1、右下角 y1
                                    }
                                    # 将图片路径和span_key对应起来
                                    imgspath_spankeys[image_path] = {}
                                    imgspath_spankeys[image_path]["span_key"] = span_key 
            self.info["location_map"] = location_map
            self.info["imgspath_spankeys"] = imgspath_spankeys
            global_text = ""
            char_index_map = []  
            # 用于记录 global_text 中每个字符属于哪个 span 以及 span 内偏移
            for span_key in sorted(location_map.keys()):
                # 跳过图片
                if span_key.split("-")[-1] != "image":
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
        elif self.info["ocr_engine"]["name"] == "paddleocr":
            location_map = {}
            # 获取当前解析结果存储主目录
            ocr_data_dir = ocr_data['main_dir']
            # ocr结果合并json文件路径
            ocr_merged_path = os.path.join(ocr_data_dir, "merged.json")
            # 读取该文件
            try:
                with open(file) as file:
                    merged_json = json.load(file)
            except FileNotFoundError:
                print("错误：文件不存在")
            except json.JSONDecodeError:
                print("错误：JSON格式无效")
            # 获取pdf总页数
            page_count = ocr_data['page_count']
            # 遍历所有页码的文本框
            for page_idx in range(page_count):  
                json_file = "{}.json".format(page_idx)
                json_path = os.path.join(main_dir, json_file)
                try:
                    with open(json_path) as f:
                        page_json = json.load(f)
                except FileExistsError:
                    print("错误：文件不存在")
                except json.JSONDecodeError:
                    print("错误：JSON格式无效")
                block_lists = page_json["parsing_res_list"]
                for block_idx, block in enumerate(block_lists):
                    type_ = block["block_label"]
                    block_key = f"{page_idx}-{block_idx}"
                    # 记录span级位置信息
                    if block_key not in location_map:  
                        location_map[span_key] = {
                            'type': block["block_label"],  # 类型:'text' 'table'
                            'page': page_idx,  # 页码
                            'block': block_idx,  # block序号
                            'line': None,  # line序号
                            'span': None,  # span序号
                            'content': block["block_content"],  # 文本内容
                            'bbox': block["block_bbox"]  # 左上角为原点，四个值依次为左上角 x0、左上角 y0、右下角 x1、右下角 y1
                        }
            self.info["location_map"] = location_map
            # 全局文本记录
            global_text = ""
            char_index_map = []
            # 用于记录 global_text 中每个字符属于哪个 block 以及 block 内偏移
            for block_key in sorted(location_map.keys()):
                block = location_map[block_key]
                text = block["content"]
                for i, ch in enumerate(text):
                    char_index_map.append({
                        "span_key": block_key,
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
    # md_content = engine.to_markdown("./input", "合同信息提取模板_multipages.pdf", "./output")
    # md_content = engine.to_markdown("./input", "C78960_环境光传感器_BH1750FVI-TR_规格书_环境光传感器_BH1750FVI-TR_英文规格书.pdf", "./output")
    # print(md_content)
    # ===============
    # ---monkeyocr---
    # ===============
    engine = OCREngine("monkeyocr", 9122)
    # # md_content = engine.to_markdown("./input", "合同信息提取模板.pdf", "./output")
    # md_content = engine.to_markdown("./input", "合同信息提取模板_multipages.pdf", "./output")
    md_content = engine.to_markdown("./input", "C78960_环境光传感器_BH1750FVI-TR_规格书_环境光传感器_BH1750FVI-TR_英文规格书.PDF", "./output")
    # # print(md_content)
