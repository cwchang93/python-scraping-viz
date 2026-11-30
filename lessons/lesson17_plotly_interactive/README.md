# Lesson 17｜Plotly Express 互動圖

## 學習成果

- 能用 line、bar、hover_data 呈現可互動的資料。
- 能畫出正確的 OHLC K 線，理解 OHLC 四個欄位。
- 能匯出可離線開啟的 HTML 檔供展示。

## 課前準備

- 安裝根目錄 `requirements.txt` 列出的套件，在 VS Code 選好 Notebook 核心。
- ohlc.csv 裡的日期、代號與行情皆為教學用合成資料。
- [更新後的實際課表](../../SCHEDULE.md)標示這個單元所在的時段。合併授課時可依下表控制節奏。

## 教學流程

| 單元經過時間 | 活動 |
|---|---|
| 0–15 分 | 互動與資料檢核 |
| 15–45 分 | 折線、hover 與輸出 |
| 45–65 分 | K 線示範 |
| 65–90 分 | 學生練習並用瀏覽器開啟 |

## 教材

- [教學與示範 Notebook](lesson17_learning.ipynb)
- [學生練習 Notebook](lesson17_exercises.ipynb)（⭐為必做，⭐⭐為進階）
- [課後作業 Notebook](lesson17_homework.ipynb)
- [簡報原始碼](../../slides/lesson17.py)
- 教師解答在同資料夾的 `lesson17_solutions.ipynb`，留在講師本機。

## 常見卡點

- 圖線會依資料的行順序連接；各代號先按日期排序。
- include_plotlyjs=True 能獨立開啟 HTML；輸出檔會較大。

## 離堂檢查

我能用 Plotly 產生一張有交互資料提示的圖，並在瀏覽器離線開啟。
