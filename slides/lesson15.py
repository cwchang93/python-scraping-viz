"""Lesson 15 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "15"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('文字資料入門：斷詞與詞頻', '中文標題整理成可核對的詞頻', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('斷詞', '看看詞界是否符合問題'), ('過濾', '留下有分析價值的詞'), ('計數', '區分字詞次數與篇數')]),
    code('統計每個詞出現在幾篇', 'PYTHON', 'document_counts = Counter(\n    word for title in headlines["title"]\n    for word in set(tokenize(title))\n)', "看這三點",
         '重複標題\n停用詞\n出現篇數', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('重複標題', '先查供稿來源'), ('停用詞', '保留規則供重跑'), ('出現篇數', '一篇只記一次')]),
    statement("課堂實作", '找出樣本的熱門詞，\n寫清楚計數範圍。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能說出最常見的詞，以及它是出現幾次或出現於幾篇。', "保存今天的輸出，寫下下一步。"),
]
