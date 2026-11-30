"""Lesson 16 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "16"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('視覺化觀念與 Seaborn', '讓圖表回答指定問題', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('類別', '比較群組的統計量'), ('分布', '看價格落在哪些區間'), ('熱力', '看兩個類別欄位的計數')]),
    code('先彙整再畫圖', 'PYTHON', 'median = books.groupby("category", as_index=False)["price"].median()\nax = sns.barplot(data=median, x="category", y="price", errorbar=None)\nax.set(ylabel="Median price (GBP)")', "看這三點",
         '樣本數\n單位\n圖表結論', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('樣本數', '小樣本要說明'), ('單位', '寫在座標軸上'), ('圖表結論', '說清楚觀察範圍')]),
    statement("課堂實作", '用自己專題的資料，\n做出一張有問題也有答案的圖。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能依問題選圖，並用我的資料做出一張能解讀的圖。', "保存今天的輸出，寫下下一步。"),
]
