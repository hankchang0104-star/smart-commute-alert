# 智慧通勤風險通知系統
使用 Open-Meteo 天氣及空氣品質 API，取得台北市每日最高溫、最高降雨機率及目前美國 AQI。三項條件獨立判斷，可同時產生多項提醒。

## 設定
1. 建立 smart-commute-alert GitHub Repository，上傳本專案所有檔案（包含 .github 資料夾）。
2. Settings → Secrets and variables → Actions → New repository secret，新增 TELEGRAM_BOT_TOKEN 和 TELEGRAM_CHAT_ID。請勿公開金鑰。
3. 先在 Telegram 向自己的機器人傳送訊息。
4. Actions → Smart Commute Alert → Run workflow，確認執行成功並收到通知。

排程使用 UTC 週日至週四 23:00，即台灣週一至週五 07:00。GitHub 排程可能延遲。

## 判斷條件
- 降雨機率 >= 60%：攜帶雨傘
- 最高溫 >= 33°C：防曬與補充水分
- AQI >= 100：配戴口罩
- 全部正常：適合外出通勤
