import { uploadFile } from "../api/client";
import { useStore } from "../store/useStore";


export default function UploadPanel() {
  const { setPdfUrl, setDocData } = useStore();

  const handleUpload = async (e) => {
    const file = e.target.files[0];
    const res = await uploadFile(file);

    setPdfUrl(res.data.pdf_url);

    // 🔥 关键：缓存文档上下文（给extract用）
    setDocData(res.data);
  };

  return (
    <div style={{ padding: 10 }}>
      <input type="file" accept="application/pdf" onChange={handleUpload} />
    </div>
  );
}
