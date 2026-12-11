// 收單設定：把 Google Apps Script 部署後的網址貼在 SUBMIT_URL。
// 留空時，網站會進入「傳單模式」：經銷商下載 Excel 訂單本後用 LINE / Email 傳給業務。
window.SDR_CONFIG = {
  SUBMIT_URL: 'https://script.google.com/macros/s/AKfycbyLtP7kkiT4Dj8XbNzTJmhoOAPlBbp8ki1TBENttrm_QHcsqL4lsePLz8VnE9bc8uEjWw/exec',
  // 交單截止日：有填就在頁首顯示「交單截止 …」標籤（同 DSTC），留空不顯示
  DEADLINE: ''
};
