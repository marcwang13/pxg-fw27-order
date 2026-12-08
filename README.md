# PXG FW27 經銷線上訂貨

照 DESCENTE 27FW 正式訂貨（DSTC，`dst-27fw-main-order`）架構複製：一張卡片＝一款（同款多色列在一起），性別／大類／系列（Drop）篩選，尺寸格填數量，下單總覽、下單分析，Excel 訂單本（含款式圖）匯出／匯入，Apps Script 收單，管理頁一鍵統整交單（含分析）。交接規則看 DSTC repo 的 `ORDER_SYSTEMS_HANDOFF.md`（唯一正本）。

368 款色／175 款（原廠表 369 列，`PLFPW5602-21` 在 Drop 1、Drop 2 重複列，網站只列 Drop 1）。來源：原廠 `FW27_Partner_order_management_list_template_V10_PXG_EMERS_TW_no_Price.xlsx`。

## 價格
台灣定價待定，`data.js` 的 `price` 全是 0。網頁不顯示價格（卡片「台灣定價待定」），Excel「建議售價(NT$)」「零售金額(NT$)」欄空白。定價出來後：把 `price` 換成台幣，卡片 `.price` 改回顯示價格、打開 `#t-amt`，`dataNotes()` 拿掉第一條，`apps-script/Code.gs` 通知信合計補回金額。

## 分頁與篩選
- 分頁＝原廠 Drop：D1 PRE-FALL、D2 BLACK DENIM、D3 BLACK DENIM LAYERED、D5 FALL ACTIVE、D6 EARLY WINTER、D7 WINTER CORE（原廠沒有 Drop 4）。
- 性別 → 大類（上身／下身／配件，`cgOf()`）→ 分頁。
- 卡片標「Drop N・上市日」，上市日是原廠 Global Retail intro date。

## 尺寸
原廠 Size index（灰格＝不開，跟 index 一致）：
| run | 尺寸 | 格子小字 |
|---|---|---|
| MT 男上衣 | M L XL 2XL | 胸圍 95–110 |
| MB 男褲 | S M L XL 2XL 3XL 4XL | 腰圍 29–38 吋 |
| WT 女上衣 | W-XS W-S W-M W-L | 胸圍 85–100 |
| WB 女褲／裙 | W-XXS W-XS W-S W-M W-L | 腰圍 61–73 cm |
| F 配件 | F | |

## 圖片
- 款式圖：原廠表內嵌 2D 圖（同列多張時取最後一張，前面是原表殘留的錯置圖），`big/<md5前12>.jpg`（長邊 ≤1400），縮圖在 `imgs.js`。
- 多色並排圖：`pc.js`（`window.PXG_PC`）裁成單色，339 款色。`tools/percolor.py` 自動切＋配色，人工修正在 `tools/pc_override.json`（2026-12-08 目視全檢）。
- 實體圖：還沒有（Marc 之後給連結）。`rp.js` 目前是空的，結構同 DSTC（`PXG_RP`／`PXG_RPI`／`PXG_RPB`…）。
- `series/z1–z5.jpg`：原廠展示間 ZONE 1–5 說明頁照片（手機翻拍裁切），對應 Drop 1、2、5、6、7，用在系列介紹與季節商品資訊。

## 季節商品資訊
`story.js`（`window.PXG_STORY`），文字整理自展示間 ZONE 說明頁。Drop 3 沒有 ZONE 頁，從商品資料整理。

## 檔案
| 檔案 | 說明 |
|---|---|
| `index.html` | 前台。由 DSTC `index.html` 經 `tools/adapt_from_dstc.py` 改成 PXG 版（DSTC 有新功能時：複製成 `index.html.dstc_base` 再跑一次） |
| `config.js` | `SUBMIT_URL`。留空＝傳單模式 |
| `data.js` | `window.SDR_ITEMS`，一筆＝一個款色 |
| `apps-script/Code.gs` | 收單程式（由 2XU 版改品牌字串、尺寸順序、拿掉金額） |
| `tools/build_data.py` | 從原廠表重產 `data.js`、`imgs.js`、`big/`；中文品名、品類、特色、材質對照都在裡面 |
| `tools/match/issues.txt` | 重產時的資料問題清單 |

原始檔放 `sources/`（不進 git）。

## 重產
```
python3 -I tools/build_data.py
python3 -I tools/percolor.py
python3 -I tools/adapt_from_dstc.py     # 只有改 index.html 時
python3 -m http.server 8813             # 本機預覽
```

訂單編號前綴 `PXG27-`，localStorage 前綴 `pxg-`，交單檔 `PXG_FW27_交單彙整_YYYYMMDD.xlsx`（折數暫沿用 5 折）。
