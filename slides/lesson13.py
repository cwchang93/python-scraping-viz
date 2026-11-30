"""Lesson 13 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "13"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('PTT 實務：分頁與推文', '用列表與內頁練習 HTML 資料整理', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('列表', '標題、日期、連結'), ('分頁', '保留第一筆、按網址去重'), ('內頁', '統計推文標記')]),
    code('先確認連結存在', 'PYTHON', 'for row in soup.select(".r-ent"):\n    title = row.select_one(".title a[href]")\n    if title is None:\n        continue\n    print(title.get_text(strip=True))', "看這三點",
         '刪文\n日期\n熱度', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('刪文', '可能缺少連結'), ('日期', '月日可能缺年份'), ('熱度', '保留原始字串')]),
    statement("課堂實作", '先合併兩頁，\n再按文章網址去重。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能用兩頁快照建立文章列表，並解釋列表熱度與推文計數的差別。', "保存今天的輸出，寫下下一步。"),
]
