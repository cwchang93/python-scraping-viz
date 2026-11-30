"""Lesson 17 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "17"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('Plotly Express 互動圖', '把可互動的價格圖帶到瀏覽器', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('折線', '先依代號和日期排序'), ('滑鼠提示', '保留跟問題有關的欄位'), ('HTML', '將圖與互動程式封裝')]),
    code('匯出可離線開啟的頁面', 'PYTHON', 'fig = px.line(prices, x="date", y="close",\n              color="symbol", hover_data=["volume"])\nfig.write_html("chart.html", include_plotlyjs=True)', "看這三點",
         '時間排序\nK 線\n離線', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('時間排序', '檢查每檔的日期'), ('K 線', '需要完整開高低收'), ('離線', '帶著 HTML 即可展示')]),
    statement("課堂實作", '存下你的互動圖，\n用瀏覽器確認能開。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能用 Plotly 產生一張有交互資料提示的圖，並在瀏覽器離線開啟。', "保存今天的輸出，寫下下一步。"),
]
