# PXG FW27 經銷線上訂貨

照 DESCENTE 27FW 正式訂貨（DSTC，`dst-27fw-main-order`）架構複製：一張卡片＝一款（同款多色列在一起），性別／大類／系列（Drop）篩選，尺寸格填數量，下單總覽、下單分析，Excel 訂單本（含款式圖）匯出／匯入，Apps Script 收單，管理頁一鍵統整交單（含分析）。交接規則看 DSTC repo 的 `ORDER_SYSTEMS_HANDOFF.md`（唯一正本）。

368 款色／175 款（原廠表 369 列，`PLFPW5602-21` 在 Drop 1、Drop 2 重複列，網站只列 Drop 1）。來源：原廠 `FW27_Partner_order_management_list_template_V10_PXG_EMERS_TW_no_Price.xlsx`（12/08 Marc 再給的 `PXG_FW27_from_marc_1208.xlsx` 重跑 build_data 結果完全相同：沒有價格、圖也是同一批）。補充來源：原廠 `FW27 PXG CONVENTION / GTM UPDATE` 簡報（12/08），由 `tools/apply_deck.py` 套進 data.js。

## 價格
台灣定價待定，`data.js` 的 `price` 全是 0。網頁不顯示價格（卡片「台灣定價待定」），Excel「建議售價(NT$)」「零售金額(NT$)」欄空白。定價出來後：把 `price` 換成台幣，卡片 `.price` 改回顯示價格、打開 `#t-amt`，`dataNotes()` 拿掉第一條，`apps-script/Code.gs` 通知信合計補回金額。

## 分頁與篩選
- 分頁＝原廠 Drop：2027.8.2 PRE-FALL、2027.8.16 BLACK DENIM、2027.9.13 DENIM LAYERED、2027.10.11 FALL ACTIVE、2027.11.15 EARLY WINTER、2027.12.13 WINTER CORE（原廠沒有 Drop 4）。
- 性別 → 大類（上身／下身／配件，`cgOf()`）→ 分頁。
- 卡片只標 Drop，不放上市日期（Marc 12/08）。`mon`＝ETA 到台月份（原廠 Global Retail intro date＋1 個月：D1/D2 ETA 9月、D3 10月、D5 11月、D6 12月、D7 1月），只出現在下單分析「依月份／交期」和資料待更新說明，不放原廠日期。
- `theme`＝簡報的命名系列／重點：ZERO-G、ZEN-O（GENO MA-1）、RICON（RECON 袖線款）、喀什米爾（Drop 5–7 服裝、喀什米爾成分的款）、無壓條拉鍊（YKK AiryString®）。系列介紹會出主題卡（同 DSTC），說明在 `index.html` 的 `THEME_BODY`、主打在 `THEME_KEY`。
- Drop 4＝DARKNESS 新副線，原廠另開 spot 訂單，不在本訂貨。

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
- 實體圖（2026-12-11）：來源 Drive「PXG FW27 images / PXG Sample Photos」（Greta 上傳的韓國展示會樣品照）。檔名＝原廠訂單本 T 欄 Sample number，對照存在 `tools/rp_src.json`；圖檔 `big/rp_<樣品號>[_n].jpg`（長邊 1600px）；`python3 -I tools/build_rp.py` 產生 `rp.js`（結構同 DSTC）。
  - 338 款色有自己的實拍（每個樣品號依檔名排序：第一張正面、第二張背面；配件寫實體照 1／2）；27 款色借同款別色（PXG_RPB）；3 款色沒有圖（PLWPF9633-01／-21、PLWPM8803-21）。
  - 目視存疑 7 款（照片顏色和色號對不上）寫在 `build_rp.py` 的 NOTE，網站顯示黃字「不一定正確」。266-2.jpg 檔名少一碼，是 2667（PLWPM4129-41）的背面；4308（暖手套）訂單本沒有，未使用。
  - 重建資料順序：build_data → apply_deck → percolor → build_rp（只產 data.js／imgs.js／pc.js／rp.js）。
- **index.html 直接改**，不要再跑 `tools/adapt_from_dstc.py`（已加保護，要 --force 才會跑）：12/08 之後 Grok 與 Claude 都直接改過 index.html，重產會蓋掉。
- 台灣建議售價（2026-12-11）：Drive「PXG FW27 images」的 `…_TW_SRP NTD.xlsx` CI 欄「SRP NT$」，存成 `tools/srp_ntd.json`，build_data 讀進 price。368 款色都有價。PLFPW9527 遮陽帽兩色不同價（中灰 4,700／黑 3,800），照原表。
- 商品說明（ov）最前面加台灣端備註（SRP 訂單本 S 欄，`tools/srp_ntd.json` 的 twnote；只寫在一個顏色的同款共用，樣品號換成款號＋品名），157 款色。
- 序號（2026-12-14）：`no` 欄＝原廠 ORDER BOOK（FW27_PXG_Order_BOOK261202.pdf）每個顏色上方的號碼，同訂單本 T 欄 Sample number（`tools/rp_src.json`）。商品卡顯示黃底黑字序號標（多色款標在款名上方＋各色列前），可搜尋；篩選區「依序號排序」只在同一分頁、同一大類裡重排（每個分頁就是一個系列，不會打散系列），設定存在 localStorage `pxg-byno`；Excel 訂單本原「No.」欄改為「序號」。
- 下單教學影片（guide/）：沿用 DSTC 影片，只把開頭 1.0–3.9 秒的標題卡換成「PXG FW27 經銷預訂單 下單教學」（guide/cover.jpg 同時當影片封面）；其餘畫面與旁白不變。
- 12/11 同步 DSTC：資料待更新說明拿掉（網頁與 Excel 總表 G 欄）、沒有實體圖寫「沒有實體圖」、頁首按鈕改「本次下單-季節商品資訊／系列樹狀圖」、config.js 加 DEADLINE（有填才顯示交單截止標籤）。沒做的：銷售數據相關（過往參考、熱賣排序、銷售佔比）、原廠變更（PXG 沒資料）。手機版頁首按鈕改成可左右滑（DSTC 同樣會超出畫面，未改）。
- `series/l1、l2、l5、l6、l7.jpg`：原廠 GTM 簡報「FW2027 MONTHLY PRODUCT STRATEGY」的 Pinnacle 形象穿搭娃娃圖（PDF 內嵌原檔＋透明遮罩合成白底，不放大），對應 FALL0＝Drop 1、FALL1＝Drop 2／3、FALL2＝Drop 5、WINTER1＝Drop 6、WINTER2＝Drop 7。`series/ykk.jpg`：YKK AiryString® 無壓條拉鍊說明。原本的 z1–z5（展示間手機翻拍）已移除，手機翻拍只取文字，不當圖用（Marc 12/08）。
- 款式圖解析度：原廠表內嵌圖本身就小，96 款（209 款色）單色裁切後高度不到 250px，清單在 `tools/match/lowres_images.tsv`，要原廠提供高解析 2D 圖才能換。簡報裡的 FRANCHISE／喀什米爾款式圖跟訂單表款式、配色不一樣，不能拿來替換。

## 季節商品資訊
`story.js`（`window.PXG_STORY`），文字整理自展示間 ZONE 說明頁與 GTM 簡報（本季設計方向、配色、FRANCHISE 命名系列、喀什米爾擴充、無壓條拉鍊、DARKNESS 新副線）。Drop 3 沒有 ZONE 頁，從商品資料整理。

## 檔案
| 檔案 | 說明 |
|---|---|
| `index.html` | 前台。由 DSTC `index.html` 經 `tools/adapt_from_dstc.py` 改成 PXG 版（DSTC 有新功能時：複製成 `index.html.dstc_base` 再跑一次） |
| `config.js` | `SUBMIT_URL`。留空＝傳單模式 |
| `data.js` | `window.SDR_ITEMS`，一筆＝一個款色 |
| `apps-script/Code.gs` | 收單程式（由 2XU 版改品牌字串、尺寸順序、拿掉金額） |
| `tools/apply_deck.py` | 把 GTM 簡報的 ETA、主題、商品說明套進 data.js（可重複跑） |
| `tools/build_data.py` | 從原廠表重產 `data.js`、`imgs.js`、`big/`；中文品名、品類、特色、材質對照都在裡面 |
| `tools/match/issues.txt` | 重產時的資料問題清單 |

原始檔放 `sources/`（不進 git）。

## 重產
```
python3 -I tools/build_data.py
python3 -I tools/apply_deck.py     # 一定要接在 build_data 後面（ETA、主題、簡報說明）
python3 -I tools/percolor.py
python3 -I tools/adapt_from_dstc.py     # 只有改 index.html 時
python3 -m http.server 8813             # 本機預覽
```

訂單編號前綴 `PXG27-`，localStorage 前綴 `pxg-`，交單檔 `PXG_FW27_交單彙整_YYYYMMDD.xlsx`（折數暫沿用 5 折）。

## 收單後台（2026-12-08 開通）
試算表「PXG FW27 經銷訂貨 線上訂單」`1MrtbfjUgOUmvJLuJj4qagmefDwbH65jxLk-qLVRmVL4`，Apps Script「PXG FW27 收單」（marc_wang@emers.com 名下，網頁應用程式：執行身分我、存取任何人），網址在 `config.js`。內部通知寄固定 8 人名單（`apps-script/Code.gs` 的 NOTIFY_TO）。改 Code.gs 後要「管理部署 → 鉛筆 → 新版本 → 部署」，網址不變。
