# 實際課表與備課入口

2026/11/29 已完成三天、六堂課，共 19.5 小時。下表接續 Lesson 07，依更新後課表安排剩餘六天、十二堂，共 40.5 小時。全課 60 小時。Lesson 編號對應課綱單元，一個時段可安排兩個單元。

| 日期 | 時間 | 教材與重點 | 下課前檢查 |
|---|---|---|---|
| 2026/12/13 | 09:10–12:10 | [L07 資料清理](lessons/lesson07_cleaning_scraped_data/README.md) | 輸出乾淨的 CSV，解釋缺值與重複處理 |
| 2026/12/13 | 13:10–16:40 | [L08 JSON API 與 Session](lessons/lesson08_json_api_and_sessions/README.md)，原 180 分鐘流程後留 30 分鐘整理 YouBike 欄位與分組統計 | API → DataFrame → CSV，各區統計可核對 |
| 2026/12/20 | 09:10–12:10 | [L09 Selenium 基礎](lessons/lesson09_selenium_basics/README.md) | 本機練習站自動搜尋，等結果出現並截圖 |
| 2026/12/20 | 13:10–16:40 | [L10 動態載入](lessons/lesson10_scroll_and_load_more/README.md)，原 180 分鐘流程後留 30 分鐘選題 | 動態頁 CSV 與[專題提案卡](templates/project_proposal.md) |
| 2027/01/10 | 09:10–12:10 | [L11 圖片與檔案下載](lessons/lesson11_images_and_files/README.md) | 下載清單與 Pillow 縮圖 |
| 2027/01/10 | 13:10–16:40 | [L12 財經實務](lessons/lesson12_financial_data/README.md) 75 分鐘、休息 10 分鐘、[L13 PTT 實務](lessons/lesson13_ptt_practice/README.md) 65 分鐘、專題取樣 60 分鐘 | 各組取得一批自己的資料，保存可重跑的取樣程式與快照 |
| 2027/01/17 | 09:10–12:10 | [L14 RSS 與穩定更新](lessons/lesson14_rss_and_reliability/README.md) | 用同一批資料重跑，核對去重結果，備妥自己的 clean.csv |
| 2027/01/17 | 13:10–17:10 | [L15 文字分析](lessons/lesson15_text_analysis/README.md) 60 分鐘、休息 15 分鐘、[L16 Seaborn](lessons/lesson16_seaborn_visualization/README.md) 165 分鐘（含 80 分鐘專題作圖） | 各組一張專題圖和一句可核對的觀察 |
| 2027/01/24 | 09:10–12:10 | [L17 Plotly](lessons/lesson17_plotly_interactive/README.md) 90 分鐘、休息 10 分鐘、[L19 HTML 與發布](lessons/lesson19_publish_dashboard/README.md) 65 分鐘、專題預覽 15 分鐘。[L18 NetworkX](lessons/lesson18_networkx_relationships/README.md) 提供選修自學 | 在瀏覽器打開互動 HTML 或選定專題正式展示圖 |
| 2027/01/24 | 13:10–17:10 | [L20 專題工作坊](lessons/lesson20_project_workshop/README.md) 240 分鐘 | 一版能交給另一組照說明重跑的專題 |
| 2027/01/31 | 09:10–12:10 | [L21 完稿與彩排](lessons/lesson21_project_presentation/README.md) 180 分鐘 | 實作完成，圖表與備份有在本機開過，六分鐘彩排完成 |
| 2027/01/31 | 13:10–17:10 | [L21 專題發表](lessons/lesson21_project_presentation/presentation_guide.md) 240 分鐘 | 每組展示與問答；提交程式、資料、圖表與 README |

## 專題如何一路做下去

1. 12/20 用[提案卡](templates/project_proposal.md)定題。每組先寫一個能用資料回答的問題。
2. 1/10 檢查有沒有成功抓到樣本。若主要來源卡住，當堂換成備用來源。
3. 1/17 把樣本整理成可分析的 CSV，完成第一張圖，留下要解釋的數字。
4. 1/24 交換專題實際重跑，用[提交與互測表](templates/project_submission.md)修正缺漏。可以從[可執行專題模板](templates/project_starter/README.md)起步。
5. 1/31 上午彩排、下午發表。依[發表流程與評分表](lessons/lesson21_project_presentation/presentation_guide.md)進行。

## 講師準備

- L07–11 可沿用現成教材。12/20 上課前確認 Chrome WebDriver 能啟動；12/20 選題須備好提案卡。
- L12–21 Notebook 使用本機資料或合成快照，教室可離線操作。L15 文字雲如需現場演示，請先在講師機找一個可供使用的中文字型檔。
- 後半段可用[離線簡報](slides/README.md#後半段簡報原始碼)投影，從單元選單切到當天章節。
- 檢查課程環境已依新版 requirements.txt 安裝套件。備課說明、示範、練習和作業均由各 Lesson README 進入。
- 整理給學生的教材時附上 fixtures 和本頁連結的模板。教師解答存放於各 Lesson 資料夾，依 repo 約定保留在本機。
