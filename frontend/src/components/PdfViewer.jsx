import { useEffect, useRef } from "react";
// import * as pdfjsLib from "pdfjs-dist/legacy/build/pdf";
import { useStore } from "../store/useStore";

// ⭐ 使用本地 worker（适配 Vite + 代理环境）
// pdfjsLib.GlobalWorkerOptions.workerSrc = new URL(
//   "pdfjs-dist/legacy/build/pdf.worker.min.js",
//   import.meta.url
// ).toString();
import * as pdfjsLib from "pdfjs-dist";
import { build } from 'pdfjs-dist/build/pdf.worker.min.mjs'; s

// 配置 Worker 路径（使用本地文件，稳定可靠）
pdfjsLib.GlobalWorkerOptions.workerSrc = new URL(
  'pdfjs-dist/build/pdf.worker.min.mjs',
  import.meta.url
).toString();

export default function PdfViewer() {
  const { pdfUrl, highlights, activeHighlight } = useStore();
  const containerRef = useRef(null);

  useEffect(() => {
    if (!pdfUrl) return;

    const renderPDF = async () => {
      const pdf = await pdfjsLib.getDocument(pdfUrl).promise;
      const container = containerRef.current;
      container.innerHTML = "";

      for (let pageNum = 1; pageNum <= pdf.numPages; pageNum++) {
        const page = await pdf.getPage(pageNum);
        const viewport = page.getViewport({ scale: 1.0 });

        const pageDiv = document.createElement("div");
        pageDiv.className = "pdf-page"; // 样式
        pageDiv.style.position = "relative";
        pageDiv.style.marginBottom = "16px";
        pageDiv.dataset.page = pageNum;

        const canvas = document.createElement("canvas");
        const context = canvas.getContext("2d");
        canvas.height = viewport.height;
        canvas.width = viewport.width;

        await page.render({
          canvasContext: context,
          viewport: viewport,
        }).promise;

        // 高亮层
        // const highlightLayer = document.createElement("div");
        // highlightLayer.style.position = "absolute";
        const highlightLayer = document.createElement("div");
        highlightLayer.className = "highlight-layer"; // 样式
        highlightLayer.style.left = "0px";
        highlightLayer.style.top = "0px";
        highlightLayer.style.width = `${viewport.width}px`;
        highlightLayer.style.height = `${viewport.height}px`;
        highlightLayer.style.pointerEvents = "none";

        const pageBoxes = highlights[pageNum] || [];

        // 当前字段在这一页的所有bbox
        const activeBoxesOnPage = (activeHighlight || [])
        .filter((item) => item.page === pageNum)
        .map((item) => item.bbox);

        pageBoxes.forEach((bbox, index) => {
        const [x0, y0, x1, y1] = bbox;

        const rect = document.createElement("div");
        rect.className = "highlight-box"; // 样式
        rect.style.position = "absolute";
        rect.style.left = `${x0}px`;
        rect.style.top = `${y0}px`;
        rect.style.width = `${x1 - x0}px`;
        rect.style.height = `${y1 - y0}px`;

        // ⭐ 判断这个bbox是否属于当前选中字段
        const isActive = activeBoxesOnPage.some(
        (ab) => JSON.stringify(ab) === JSON.stringify(bbox)
        );

        if (isActive) {
            rect.classList.add("active");
        }

        rect.style.background = isActive
        ? "rgba(255, 165, 0, 0.45)"
        : "rgba(255, 255, 0, 0.35)";

        rect.style.border = isActive
        ? "3px solid #ff5722"
        : "2px solid #ff9800";

        rect.style.borderRadius = "4px";

        // 给每个高亮加ID用于滚动定位
        rect.id = `highlight-${pageNum}-${index}`;

        highlightLayer.appendChild(rect);
        });

        pageDiv.appendChild(canvas);
        pageDiv.appendChild(highlightLayer);
        container.appendChild(pageDiv);
      }

      // ⭐ 渲染完成后自动滚动到选中高亮
      if (activeHighlight) {
        const { page, bbox } = activeHighlight;
        const pageBoxes = highlights[page] || [];
        const index = pageBoxes.findIndex(
          (b) => JSON.stringify(b) === JSON.stringify(bbox)
        );

        if (index !== -1) {
          const el = document.getElementById(
            `highlight-${page}-${index}`
          );
          el?.scrollIntoView({
            behavior: "smooth",
            block: "center",
          });
        }
      }
    };

    renderPDF();
  }, [pdfUrl, highlights, activeHighlight]);

  return (
    <div
      ref={containerRef}
      style={{
        height: "100%",
        overflow: "auto",
        background: "#f5f5f5",
        padding: "10px",
      }}
    />
  );
}