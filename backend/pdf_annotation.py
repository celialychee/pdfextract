import os
import fitz  # PyMuPDF


def highlight_bbox_in_pdf(input_path, output_path, page_bboxes):  
    """  
    在PDF中根据指定页面和bbox坐标添加高亮标注  
    :param input_path: 输入PDF路径  
    :param output_path: 输出PDF路径  
    :param page_bboxes: 字典，键为页码（从0开始），值为该页的bbox列表  
    """  
    # 检查输入文件是否存在  
    if not os.path.exists(input_path):  
        raise FileNotFoundError(f"输入文件 {input_path} 不存在，请检查路径")  
      
    doc = fitz.open(input_path)  
    total_pages = len(doc)  
      
    # 遍历字典中的每个页面  
    for page_num, bbox_list in page_bboxes.items():  
        # 检查页码是否有效  
        if page_num < 0 or page_num >= total_pages:  
            print(f"警告：页码 {page_num} 超出文档范围（文档共 {total_pages} 页），已跳过")  
            continue  
          
        page = doc[page_num]  
          
        # 处理该页的每个bbox  
        for bbox in bbox_list:  
            rect = fitz.Rect(bbox)  
            # 检查坐标是否在页面范围内  
            if (rect.x0 >= 0 and rect.y0 >= 0 and   
                rect.x1 <= page.rect.x1 and rect.y1 <= page.rect.y1):  
                highlight = page.add_highlight_annot(rect)  
                highlight.set_colors(stroke=[1, 1, 0], fill=[1, 1, 0])  # 黄色高亮  
                highlight.set_opacity(0.8)
                highlight.update()
            else:  
                print(f"警告：页码 {page_num} 的bbox {bbox} 超出页面范围，已跳过")  
      
    doc.save(output_path)  
    print(f"高亮完成，保存至：{output_path}")
