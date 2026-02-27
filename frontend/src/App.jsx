import PdfViewer from "./components/PdfViewer";
import FieldPanel from "./components/FieldPanel";
import UploadPanel from "./components/UploadPanel";

export default function App() {
  return (
  <div style={{ display: "flex", height: "100vh", overflow: "hidden" }}>
  {/* 左侧PDF区域 */}
  <div
    style={{
      flex: 7,
      display: "flex",
      flexDirection: "column", // ⭐ 关键：纵向布局
      borderRight: "1px solid #e5e7eb",
      background: "#f5f5f5",
    }}
  >
    {/* 顶部上传栏（固定高度，不参与滚动） */}
    <div
      style={{
        flexShrink: 0, // ⭐ 不被压缩
        background: "#fff",
        borderBottom: "1px solid #eee",
        padding: "8px 12px",
      }}
    >
      <UploadPanel />
    </div>

    {/* PDF查看器（独立滚动区域） */}
    <div
      style={{
        flex: 1,              // ⭐ 占满剩余高度（最关键）
        overflow: "auto",     // ⭐ 只让PDF区域滚动
        padding: "16px",
      }}
    >
      <PdfViewer />
    </div>
  </div>

  {/* 右侧字段面板 */}
  <div
    style={{
      flex: 3,
      height: "100%",
      overflow: "auto", // ⭐ 字段多时独立滚动
      background: "#ffffff",
    }}
  >
    <FieldPanel />
  </div>
</div>
  );
}