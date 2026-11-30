"""Lesson 21 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "21"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('期末專題完稿與發表', '讓同學看懂問題、做法和發現', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('題目', '我想回答什麼問題'), ('證據', '資料與圖表有什麼結果'), ('限制', '這個結果適用於哪裡')]),
    code('六分鐘的節奏', 'DEMO', '0:00  問題與動機\n0:45  來源、抓取與清理\n2:00  展示圖表與發現\n4:30  限制與下一步\n6:00  問答', "看這三點",
         '用數字\n要備份\n重跑', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('用數字', '至少一個可核對的結果'), ('要備份', '本機圖表與資料快照'), ('重跑', '依說明能拿到同一份輸出')]),
    statement("課堂實作", '打開本機圖表，\n準備展示你的資料與結論。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能在六分鐘內用圖表和數字說完專題，並回答一個資料方法問題。', "保存今天的輸出，寫下下一步。"),
]
