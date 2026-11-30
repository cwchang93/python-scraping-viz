"""Lesson 20 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "20"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('期末專題工作坊：從來源到成果', '把前面學過的步驟串成一個可以交付的專題', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('問題', '一句話和一個來源'), ('流程', '取得、清理、彙整'), ('交付', '程式、CSV、圖和說明')]),
    code('核對輸出前的分組彙整', 'PYTHON', 'summary = stations.groupby("district", as_index=False).agg(\n    available=("available", "sum"),\n    stations=("station_id", "size"),\n)', "看這三點",
         '資料範圍\n能重跑\n圖表結論', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('資料範圍', '說明這筆樣本代表誰'), ('能重跑', '交給同學依說明操作'), ('圖表結論', '核對展示的每個數字')]),
    statement("課堂實作", '先交出完整可跑的一版，\n再補上圖表與講解細節。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能交給同學一份可以重跑、查到資料來源並解讀圖表的專題。', "保存今天的輸出，寫下下一步。"),
]
