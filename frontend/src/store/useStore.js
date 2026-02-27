import { create } from "zustand";


export const useStore = create((set) => ({
  pdfUrl: null,
  mdContent: null,

  fields: {},
  fieldPositions: {},   // ⭐ 必须有
  highlights: {},

  activeHighlight: [], // { page: number, bbox: [x0,y0,x1,y1] } | null, 当前定位的高亮

  setExtractResult: (res) =>
    set({
      fields: res.fields,
      fieldPositions: res.field_positions,
      highlights: res.page_bboxes,
    }),

  setHighlights: (h) => set({ highlights: h }),

  setActiveHighlight: (positions) =>
  set({
    activeHighlight: positions || [],
  }),
}));