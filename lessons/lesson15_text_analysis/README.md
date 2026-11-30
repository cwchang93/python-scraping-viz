# Lesson 15｜文字資料入門：斷詞與詞頻

## 學習成果

- 能用 jieba 對中文標題斷詞，用停用詞刪除分析不需要的詞。
- 能用 Counter 統計 Top 20、匯出詞頻表，並解釋詞頻的限制。
- 能辨認中文字型不足的現象，保留不用字型即可查閱的 CSV。

## 課前準備

- 安裝根目錄 `requirements.txt` 列出的套件，在 VS Code 選好 Notebook 核心。
- headlines.csv 是自製新聞標題，stopwords.txt 是本堂示範用的短停用詞清單。
- [更新後的實際課表](../../SCHEDULE.md)標示這個單元所在的時段。合併授課時可依下表控制節奏。

## 教學流程

| 單元經過時間 | 活動 |
|---|---|
| 0–15 分 | 斷詞比較、自訂詞與停用詞 |
| 15–45 分 | 總次數、出現篇數與練習 |
| 45–60 分 | 文字雲、字型與限制 |

## 教材

- [教學與示範 Notebook](lesson15_learning.ipynb)
- [學生練習 Notebook](lesson15_exercises.ipynb)（⭐為必做，⭐⭐為進階）
- [課後作業 Notebook](lesson15_homework.ipynb)
- [簡報原始碼](../../slides/lesson15.py)
- 教師解答在同資料夾的 `lesson15_solutions.ipynb`，留在講師本機。

## 常見卡點

- 保留原始標題。改停用詞或詞界後，應能從原始標題重算。
- 中文畫成方框時先確認字型路徑，詞頻 CSV 仍可拿來驗證結果。

## 離堂檢查

我能說出最常見的詞，以及它是出現幾次或出現於幾篇。
