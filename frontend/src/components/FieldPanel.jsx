import { useStore } from "../store/useStore";
import { extractFields } from "../api/client";


// 固定字段（与你后端一致）
const FIXED_FIELDS = ["合同编号", "甲方", "乙方"];

export default function FieldPanel() {
  const {
    fields,
    fieldPositions,
    setFields,
    setFieldPositions,
    setHighlights,
  } = useStore();

  // ⭐ 核心：调用 /extract 并更新 store
  const handleExtract = async () => {
    try {
      const res = await extractFields({
        // 传给后端的字段列表
        fields: FIXED_FIELDS,
      });

      const data = res.data;

      // 1️⃣ 更新字段值（右侧显示用）
      setFields(data.fields || {});
      // 2️⃣ 更新字段定位（点击跳转用）
      setFieldPositions(data.field_positions || {});
      // 3️⃣ 更新PDF高亮（左侧高亮框）
      setHighlights(data.page_bboxes || {});
    } catch (err) {
      console.error("extract failed:", err);
      alert("字段匹配失败，请检查后端服务");
    }
  };

  // ⭐ 点击字段：高亮该字段所有bbox + 滚动到第一个
  const jumpTo = (key) => {
    const positions = fieldPositions?.[key];

    if (!positions || positions.length === 0) {
      setActiveHighlight([]); // 没匹配时清空激活高亮
      return;
    }

    // 1️⃣ 设置当前字段的“全部高亮框”
    setActiveHighlight(positions);

    // 2️⃣ 滚动到第一个bbox所在页
    const firstPage = positions[0].page;
    const el = document.querySelector(`[data-page="${firstPage}"]`);

    if (el) {
      el.scrollIntoView({
        behavior: "smooth",
        block: "center",
      });
    }
  };

  return (
    <div
      style={{
        width: "100%",
        height: "100%",
        overflowY: "auto",
        borderLeft: "1px solid #e5e7eb",
        background: "#fff",
      }}
    >
      {/* 顶部操作栏 */}
      <div
        style={{
          padding: 16,
          borderBottom: "1px solid #eee",
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <div style={{ fontSize: 16, fontWeight: 600 }}>字段解析</div>

        {/* ⭐ 关键按钮 */}
        <button
          onClick={handleExtract}
          style={{
            padding: "6px 12px",
            background: "#2563eb",
            color: "#fff",
            border: "none",
            borderRadius: 6,
            cursor: "pointer",
          }}
        >
          匹配字段
        </button>
      </div>

      {/* 表头 */}
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "1fr 2fr",
          padding: "12px 16px",
          fontWeight: 600,
          borderBottom: "2px solid #f0f0f0",
          background: "#fafafa",
        }}
      >
        <div>字段名</div>
        <div>识别值</div>
      </div>

      {/* 固定字段三行 */}
      {FIXED_FIELDS.map((key) => {
        const value = fields?.[key]?.value || "";

        return (
          <div
            key={key}
            onClick={() => jumpTo(key)}
            style={{
              display: "grid",
              gridTemplateColumns: "1fr 2fr",
              padding: "14px 16px",
              borderBottom: "1px solid #f5f5f5",
              cursor: "pointer",
            }}
            onMouseEnter={(e) => {
              e.currentTarget.style.background = "#f7faff";
            }}
            onMouseLeave={(e) => {
              e.currentTarget.style.background = "#ffffff";
            }}
          >
            {/* 左列：字段名 */}
            <div style={{ fontWeight: 500 }}>{key}</div>

            {/* 右列：extract返回的 value */}
            <div
              style={{
                color: value ? "#111" : "#999",
                wordBreak: "break-all",
              }}
            >
              {value || "（未匹配）"}
            </div>
          </div>
        );
      })}
    </div>
  );
}