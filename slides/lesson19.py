"""Lesson 19 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "19"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('把圖發布成網頁', '交付有圖、有觀察和來源的單頁 HTML', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('入口', 'index.html 放進發布資料夾'), ('互動', '將 Plotly 圖嵌入頁面'), ('發布', '選 branch 和 /docs')]),
    code('頁面結構', 'HTML', '<main>\n  <h1>新聞分類觀察</h1>\n  <p>文化類在樣本中最多。</p>\n  <!-- 將 Plotly 圖嵌入這裡 -->\n  <p>來源：課堂合成資料</p>\n</main>', "看這三點",
         '路徑\n入口名\n可公開', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('路徑', '先測本機相對路徑'), ('入口名', '使用 index.html'), ('可公開', '只放允許分享的資料')]),
    statement("課堂實作", '匯出 index.html，\n用瀏覽器檢查圖、觀察和來源。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能交付有圖、有結論、有來源的 HTML，並從瀏覽器開啟它。', "保存今天的輸出，寫下下一步。"),
]
