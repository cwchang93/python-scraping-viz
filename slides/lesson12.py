"""Lesson 12 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "12"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('財經資料實務', '用 JSON 練習收盤價與報酬率', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('資料一列', '一檔、一天、一個收盤價'), ('轉型排序', '日期與價格先能運算'), ('計算變化', '按代號算報酬')]),
    code('各代號的單日價格報酬', 'PYTHON', 'prices = prices.sort_values(["symbol", "date"])\ngrouped = prices.groupby("symbol")["close"]\nprices["daily_return"] = grouped.pct_change(fill_method=None)', "看這三點",
         '日期順序\n第一天\n報酬口徑', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('日期順序', '依日期排序'), ('第一天', '沒有前一期'), ('報酬口徑', '收盤價變動')]),
    statement("課堂實作", '完成收盤價表，\n比較兩檔的區間價格報酬。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能把同一段期間的多檔價格整理成 CSV，並說明報酬率的分母。', "保存今天的輸出，寫下下一步。"),
]
