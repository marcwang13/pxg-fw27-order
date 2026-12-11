# 把 DSTC 範本 index.html（dst-27fw-main-order，先複製成 index.html.dstc_base）改成 PXG FW27 版 index.html。
# 照 2XU 的 adapt_from_dstc.py 做法：每條取代都檢查次數，對不上就停，方便範本更新後重跑、逐條核對。
import sys as _sys
if '--force' not in _sys.argv:
    _sys.exit('停用：index.html 之後有直接修改（Grok 手機版、放大工具、價格區塊、12/11 同步 DSTC），重跑會蓋掉。要改 index.html 請直接改檔。真的要從 DSTC 重產才加 --force。')
import re, sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
s = open(R + 'index.html.dstc_base').read()
def rep(a, b, cnt=None, regex=False):
    global s
    n = len(re.findall(a, s)) if regex else s.count(a)
    if n == 0 or (cnt is not None and n != cnt):
        print('!! count', n, 'for', a[:100]); sys.exit(1)
    s = re.sub(a, b, s) if regex else s.replace(a, b)
def cut(start, end, new=''):
    global s
    i = s.index(start); j = s.index(end, i) + len(end); s = s[:i] + new + s[j:]

# --- 標題、品牌、色系（PXG：黑白） ---
rep('<title>DESCENTE 27FW 正式訂貨（27Q3Q4）</title>', '<title>PXG FW27 經銷訂貨</title>', 1)
rep('/* DSTC filter: four levels, four shapes */', '/* PXG：沿用 DSTC 篩選版面 */', 1)
rep('--acc:#0b57c2; --acc-ink:#ffffff; --acc-soft:#e1ecfb;', '--acc:#1a1a1a; --acc-ink:#ffffff; --acc-soft:#ececec;', 1)
rep('--brand:#0a3f94; --brand-ink:#ffffff; --brand-2:#072d6c;', '--brand:#000000; --brand-ink:#ffffff; --brand-2:#000000;', 1)
rep('--acc:#6aa5f5; --acc-ink:#0b1019; --acc-soft:#16294a;', '--acc:#e8e8e8; --acc-ink:#111111; --acc-soft:#2a2a2a;', 2)
rep('--brand:#14408c; --brand-ink:#ffffff; --brand-2:#0c2b61;', '--brand:#000000; --brand-ink:#ffffff; --brand-2:#000000;', 2)
rep(':root{--heat:#0b57c2;--btn-pri:#0b57c2;--btn-sec-bg:#eef4fd;--btn-sec-bd:#0b57c2;--btn-sec-fg:#0b57c2}', ':root{--heat:#333333;--btn-pri:#111111;--btn-sec-bg:#f2f2f2;--btn-sec-bd:#111111;--btn-sec-fg:#111111}', 1)
rep('--heat:#3f7fd9;--btn-pri:#1f5bb5;--btn-sec-bg:#16294a;--btn-sec-bd:#3f7fd9;--btn-sec-fg:#cfe0fb', '--heat:#9a9a9a;--btn-pri:#3a3a3a;--btn-sec-bg:#2a2a2a;--btn-sec-bd:#9a9a9a;--btn-sec-fg:#eeeeee', 2)
rep('--bg:#f2f4f8; --surface:#ffffff; --sunk:#e6ebf2; --line:#d2dae6; --fg:#121a26; --muted:#5d6979;', '--bg:#f4f4f4; --surface:#ffffff; --sunk:#ebebeb; --line:#d6d6d6; --fg:#141414; --muted:#636363;', 1)
rep('--bg:#0b1019; --surface:#131a26; --sunk:#1b2433; --line:#2b384d; --fg:#e8eef7; --muted:#97a5ba;', '--bg:#0c0c0c; --surface:#161616; --sunk:#202020; --line:#333333; --fg:#ededed; --muted:#a3a3a3;', 2)
rep("const OV_COL=['#0a3f94','#3f7fd9','#8fb8ee','#c9dcf6',", "const OV_COL=['#111111','#555555','#8a8a8a','#c4c4c4',", 1)
rep('#0a3f94', '#111111'); rep('FF0A3F94', 'FF111111')
rep('<b>DESCENTE</b><span>27FW 正式訂貨</span>', '<b>PXG</b><span>FW27 經銷訂貨</span>', 1)
rep('DESCENTE 業務', 'PXG 業務')

# --- 移除過往參考 UI（PXG 沒有前季銷售對照） ---
cut('    <div class="dnote" id="refnote">', '</details></div>\n')
cut('      <div class="lv lv-rg">', '</div></div>\n')
cut('        <label class="toggle"><input type="checkbox" id="hotsort">', '</label>\n')
rep("$('#hotsort').addEventListener('change',e=>{ S.hot=e.target.checked; renderList(); toListTop(); });\n", '', 1)
rep("document.getElementById('rgs').addEventListener('click',e=>{ const b=e.target.closest('[data-rg]'); if(b) setRefReg(b.dataset.rg); });\n", '', 1)

# --- 字串、key、前綴 ---
rep('dstc-27fw-', 'pxg-fw27-')
rep("'dstc-admin',", "'dstc-admin','pxg-admin',", 1)
rep("'dstc-", "'pxg-")
rep('DSTC27-', 'PXG27-')
rep('DESCENTE 27FW 27Q3Q4', 'PXG FW27'); rep('DESCENTE_27Q3Q4', 'PXG_FW27'); rep('DESCENTE 27Q3Q4', 'PXG FW27')
rep('韓幣 MSRP(₩)', '建議售價(NT$)'); rep('韓幣金額(₩)', '零售金額(NT$)')
rep('<div class="stat" hidden><small>韓幣金額</small>', '<div class="stat" hidden><small>零售金額</small>', 1)
rep('金額暫以韓幣 MSRP（₩）計，台灣定價待定', '台灣定價待定，金額欄先空白', 1)
rep('｜台灣定價待定、尺寸參考前季等「資料待更新說明」見「總表」G 欄。', '｜台灣定價待定、實體圖待更新等「資料待更新說明」見「總表」G 欄。', 1)
rep('const SKIP=/MSRP|韓幣|₩|價|', 'const SKIP=/MSRP|NT\\$|韓幣|₩|價|', 1)
rep('。web=true 時不出現任何韓幣字樣', '', 1)

# --- 資料檔 ---
rep('<script src="ref.js?v=20261119u"></script>\n', '', 1)
rep(re.escape('config.js?v=') + r'\w+', 'config.js?v=20261208e', 1, regex=True)
rep(re.escape('data.js?v=') + r'\w+', 'data.js?v=20261208d', 1, regex=True)
rep(re.escape('imgs.js?v=') + r'\w+', 'imgs.js?v=20261208d', 1, regex=True)
rep(re.escape('pc.js?v=') + r'\w+', 'pc.js?v=20261208d', 1, regex=True)
rep(re.escape('rp.js?v=') + r'\w+', 'rp.js?v=20261211a', 1, regex=True)
rep(re.escape('story.js?v=') + r'\w+', 'story.js?v=20261208d', 1, regex=True)
rep('window.DSTC_', 'window.PXG_'); rep('DSTC_REF.s', 'PXG_REF.s'); rep('window.DST_STORY', 'window.PXG_STORY')
rep('// 實體圖（rp.js）：DSTC_RPI', '// 實體圖（rp.js）：PXG_RPI', 1)
rep('// 同款借圖（rp.js DSTC_RPB）', '// 同款借圖（rp.js PXG_RPB）', 1)
rep('// 不一定正確的自己實拍（rp.js DSTC_RPN）', '// 不一定正確的自己實拍（rp.js PXG_RPN）', 1)

# --- 資料待更新說明 ---
i = s.index('function dataNotes(web){'); j = s.index('\n}\n', i) + 3
s = s[:i] + r'''function dataNotes(web){
  const nRP=ITEMS.filter(i=>i.hasRP).length, nPC=ITEMS.filter(i=>PC[i.id]).length, nDup=ITEMS.filter(i=>/也列了這個品號/.test(i.note||'')).length;
  const L=['台灣定價待定（網頁不顯示價格，Excel 售價、金額欄先空白）',
    '最終可下單款式、台灣主打款，待確認',
    '尺寸依原廠訂單表各款開放尺寸：男上衣 M–2XL（胸圍 95–110）、男褲 S–4XL（腰圍 29–38 吋）、女上衣 XS–L（85–100）、女褲 XXS–L（腰圍 61–73 cm）、配件 F',
    nRP?`商品實體圖：${nRP} 款色已有實體圖，其餘款色以款式圖為主`:'商品實體圖待更新：目前以原廠款式圖為主',
    `款式圖：原廠訂單表附圖；同款多色並排的圖已依顏色裁成單色（${nPC} 款色），原表沒附這個顏色的就顯示同款圖`,
    '中文品名、商品特色、材質由艾盟仕依原廠英文資料整理',
    '上市日期為原廠全球上市日（Global Retail intro date），本季分六波：2027/8/2、8/16、9/13、10/11、11/15、12/13',
    '到貨月份（ETA）約在上市日期後一個月：8/2、8/16 上市 ETA 9月，9/13 上市 ETA 10月，10/11 上市 ETA 11月，11/15 上市 ETA 12月，12/13 上市 ETA 1月，實際以出貨通知為準'];
  if(nDup) L.push(`原廠訂單表有 ${nDup} 個品號在兩個上市波段重複列，網站只列一次（見該款備註）`);
  return L;
}
''' + s[j:]

# --- 分頁、大類 ---
rep("const SHEETS = ['NEO-ARCHIVE','TRAINING','RUNNING','INSPIRED','SNOW','WOMENS SNOW','PREMIUM TECH ESSENTIAL','WOMENS','ACC 配件','FTW RUNNING','FTW MOVEWEAR'];",
    "const SHEETS = ['2027.8.2 PRE-FALL','2027.8.16 BLACK DENIM','2027.9.13 DENIM LAYERED','2027.10.11 FALL ACTIVE','2027.11.15 EARLY WINTER','2027.12.13 WINTER CORE'];", 1)
rep("const TAB_ORDER = ['RUNNING','INSPIRED','TRAINING','SNOW','WOMENS SNOW','PREMIUM TECH ESSENTIAL','WOMENS','ACC 配件','NEO-ARCHIVE','FTW RUNNING','FTW MOVEWEAR'];", "const TAB_ORDER = SHEETS.slice();", 1)
rep("const MONTH_ORDER = ['5月','6月','7月','8月','9月','10月','11月','12月'];", "const MONTH_ORDER = ['ETA 9月','ETA 10月','ETA 11月','ETA 12月','ETA 1月'];", 1)
rep("const CG_ORDER=['上身','下身','配件','鞋類'];", "const CG_ORDER=['上身','下身','配件'];", 1)
rep("let S = {sheet:'TRAINING',", "let S = {sheet:'2027.8.2 PRE-FALL',", 1)

# --- 卡片：台灣定價待定照 DSTC；尺寸是原廠實際開放尺寸，拿掉「尺寸待更新」；上市日期標籤（不寫 Drop 幾） ---
rep("const big = h=>`big/${h}.jpg`;", "const big = h=>`big/${h}.jpg`;\nconst whenOf=it=>it.launch?`上市 ${it.launch}`:'';  // 只寫上市日期，不寫 Drop 幾（Marc 12/08）", 1)
rep("${it.icon?`<span class=\"tag\">${esc(it.icon)}</span>`:''}${it.eb?`<span class=\"tag eb\">${esc(ebLabel(it.eb))}</span>`:''}${refBadge(it)}${refColorHTML(it)}</div>",
    "${it.icon?`<span class=\"tag\">${esc(it.icon)}</span>`:''}${it.key?'<span class=\"tag eb\">形象穿搭</span>':''}</div>", 1)
rep("<div class=\"code\">${esc(it.style||'')}${it.sku?' ／ '+esc(it.sku):''}${it.theme&&it.theme!=='CORE'?' ／ '+esc(it.theme)+(it.drop?' '+esc(it.drop):''):''}</div>",
    "<div class=\"code\">${esc(it.style||'')}${it.sku?' ／ '+esc(it.sku):''}${whenOf(it)?' ／ '+esc(whenOf(it)):''}</div>", 1)
rep("<div class=\"share\">尺寸待更新（目前參考前季）${(it.photos||[]).length?'':'・實體圖待更新'}</div>", "${(it.photos||[]).length?'':'<div class=\"share\">實體圖待更新</div>'}", 1)
rep("${sh?(sh.ref?`<div class=\"share\">格子下方 %＝${esc(sh.k)}尺寸銷售佔比</div>`:`<div class=\"share\">上季 尺寸銷售佔比參考・<b>${esc(sh.k)}</b>${it.cat===\"短褲\"?\"（依長褲腰圍）\":\"\"}</div>`):\"\"}", "", 1)
rep("${it.theme&&it.theme!=='CORE'?' ／ '+esc(it.theme)+(it.drop?' '+esc(it.drop):''):''}・台灣定價待定・尺寸待更新（目前參考前季）${its.some(x=>!(x.photos||[]).length)?'・實體圖待更新':''}${refShare(it)?`・尺寸格下方 %＝${esc(refShare(it).k)}尺寸銷售佔比`:''}",
    "${whenOf(it)?' ／ '+esc(whenOf(it)):''}・台灣定價待定${its.some(x=>!(x.photos||[]).length)?'・實體圖待更新':''}", 1)
rep("${it.icon?`<span class=\"tag\">${esc(it.icon)}</span>`:''}${refBadge(it)}</div>", "${it.icon?`<span class=\"tag\">${esc(it.icon)}</span>`:''}${it.key?'<span class=\"tag eb\">形象穿搭</span>':''}</div>", 1)
rep("<div class=\"meta\"><span class=\"tag c\">${esc(it.cc||'')}</span>${refColorHTML(it)}${it.eb?`<span class=\"tag eb\">${esc(ebLabel(it.eb))}</span>`:''}</div>",
    "<div class=\"meta\"><span class=\"tag c\">${esc(it.cc||'')}</span></div>", 1)
rep("${refBtnHTML(it)}", "", 2)
rep("${refHTML(it)}\n", "", 2)
rep("const hay=[i.zh,i.en,i.ko,i.style,i.sku,i.color,i.cc,i.cat,i.theme]", "const hay=[i.zh,i.en,i.style,i.sku,i.color,i.cc,i.cat,i.drop,i.series]", 1)
rep(".replace((it.run==='U'?/(<label class=\"sz[^\"]*\"><span>M<small)/:/(?!)/),'<span class=\"szbr\"></span>$1')", "", 2)

# --- Drop（系列）介紹：文字整理自原廠展示間 ZONE 說明頁；圖＝原廠 GTM 簡報形象穿搭娃娃圖 series/l1–l7（原檔，不用手機翻拍）---
i = s.index('const SHEET_INTRO={'); j = s.index('const SXV=', i)
s = s[:i] + r'''const SHEET_INTRO={
 '2027.8.2 PRE-FALL':{t:'夏末系列。白與灰為底，滾邊和 LOGO 用紅色點綴，男女裝一起看很一致。女裝主推網眼上衣配裙子的套裝，天熱也透氣；男裝是泡泡紗防風外套＋短褲套裝，泡泡紗的凹凸紋理讓白灰色更有層次。',k:'女網眼上衣／網眼傘襬裙／網眼拉鍊背心、男泡泡紗防風外套＋套裝短褲'},
 '2027.8.16 BLACK DENIM':{t:'黑白為主，在 PXG 招牌黑上用丹寧感布料，靠布面紋理讓黑色有新鮮感。男裝加入霧粉、女裝用淡粉，跟黑白放在一起不突兀。女裝有針織和梭織套裝，上下身布料與顏色接得起來。',k:'丹寧感短袖翻領針織衫、丹寧感連身褲、印花皺褶套頭外套、8.5 吋 HYBRID 腳架球袋'},
 '2027.9.13 DENIM LAYERED':{t:'延續 Black Denim 的黑白灰，重點是換季疊穿：長袖 POLO、底層衣、針織背心、假兩件毛衣，下身有錐形長褲、百褶裙、A 字裙和寬版長褲。',k:'男假兩件翻領毛衣、雙色麻花紗錐形長褲；女經典防風外套、拉鍊針織背心'},
 '2027.10.11 FALL ACTIVE':{t:'本季主題 Cymatics Precision：把看不見的振動，用布料質感、織紋、光澤和多種染色表現出來。男女都有喀什米爾單品，搭假兩件細節和寬褲。無壓條外套用 YKK AiryString® 無壓條拉鍊和特殊車縫取代壓條，輕、軟、好活動；深紅是本季重點色。',k:'無壓條皺褶防風外套、喀什米爾圓領毛衣／針織外套、條紋寬版長褲、GENO MA-1 飛行外套'},
 '2027.11.15 EARLY WINTER':{t:'給初冬下場用。以薄鋪棉混材和防風單品為主，天冷好疊穿；刷毛單品加強保暖，長褲用有紋理的布料，簡單搭也有層次。冬季帽款、耳罩、脖圍從這一波開始。',k:'防風羽絨針織外套、混材可拆帽毛衣、再生羊毛鋪棉外套、保暖鋪棉微錐形長褲'},
 '2027.12.13 WINTER CORE':{t:'深冬打球需要的保暖和活動性：多款針織混材和羽絨單品，冷天保住體溫、揮桿不卡。女裝主推冬季套裝，整套穿完整，分開單穿也好搭。',k:'D.O. 中量／厚磅羽絨、ZEROG 輕量羽絨背心、縮褶厚磅羽絨外套、貼合保暖長褲'}
};
const THEME_KEY={'2027.10.11 FALL ACTIVE|ZEN-O':'GENO MA-1 飛行外套（男／女）','2027.10.11 FALL ACTIVE|RICON':'染色拼接防風毛衣（男）','2027.10.11 FALL ACTIVE|無壓條拉鍊':'無壓條皺褶防風外套（男）','2027.10.11 FALL ACTIVE|喀什米爾':'喀什米爾圓領毛衣（男）、喀什米爾套頭毛衣／針織外套／疊領毛衣（女）','2027.11.15 EARLY WINTER|喀什米爾':'防風針織外套（男）','2027.12.13 WINTER CORE|ZERO-G':'ZEROG 輕量羽絨背心、ZEROG 混材針織外套（男）','2027.12.13 WINTER CORE|RICON':'拼接針織混材長袖 POLO 衫（男）','2027.12.13 WINTER CORE|喀什米爾':'針織羽絨背心、防風半拉鍊套頭毛衣（男）、羽絨混材全拉鍊針織外套（女）'};
// 主題卡說明（原廠 FW27 GTM 簡報：FRANCHISE 命名系列、Cashmere Expansion、YKK AiryString）
const THEME_BODY={'ZERO-G':'FRANCHISE 命名系列（男／女）：PXG 招牌輕量羽絨背心，每季升級的核心外套。','ZEN-O':'FRANCHISE 命名系列（男／女）：PXG 招牌 MA-1 飛行外套。','RICON':'FRANCHISE 命名系列（男）：招牌袖線設計（Sleeve line detail）。','喀什米爾':'本季喀什米爾擴充：招牌針織、細針距疊穿款、上下身成套，還有梭織前片＋針織後片的混材背心。','無壓條拉鍊':'YKK AiryString® 無壓條拉鍊（NO-TAPE）：拿掉拉鍊布帶，更輕、更柔軟好活動，外觀俐落。'};
const SERIES_HERO={'2027.8.2 PRE-FALL':'l1','2027.8.16 BLACK DENIM':'l2','2027.9.13 DENIM LAYERED':'l2','2027.10.11 FALL ACTIVE':'l5','2027.11.15 EARLY WINTER':'l6','2027.12.13 WINTER CORE':'l7'};  // 原廠 FW27 GTM 簡報 Pinnacle 形象穿搭（娃娃圖原檔）
const SERIES_IMG={};
''' + s[j:]
rep("const SXV='20261119a';", "const SXV='20261208b';", 1)
rep('<span>系列介紹（原廠 27Q3Q4 Convention Sheet）</span>', '<span>系列介紹（整理自原廠展示間說明）</span>', 1)
rep("${S.sheet+' 系列形象圖'}", "${S.sheet+' 展示間照片'}", None) if "${S.sheet+' 系列形象圖'}" in s else None
rep("tb(hero,S.sheet+' 系列形象圖',S.sheet+' 系列形象圖')", "tb(hero,S.sheet+' 原廠形象穿搭',S.sheet+' 原廠形象穿搭')", 1)
rep("let body=o.tech.replace(/^[^：]*：/,''), key=THEME_KEY[S.sheet+'|'+k]||'';", "let body=THEME_BODY[k]||o.tech.replace(/^[^：]*：/,''), key=THEME_KEY[S.sheet+'|'+k]||'';", 1)
# 季節商品資訊 pick：'分頁|' 或 '分頁|品類'
rep("if(it.sheet!==sh||it.theme!==th||seen.has(it.style)) continue;", "if(sh[0]==='#'?it.style!==sh.slice(1):(it.sheet!==sh||(th&&it.theme!==th&&it.cat!==th))) continue; if(seen.has(it.style)) continue;", 1)
rep("out.push({h,cap:th,nm:it.zh}); if(out.length>=2) break;", "out.push({h,cap:th||it.cat,nm:it.zh,id:it.id}); if(sh[0]==='#'||out.length>=(th?2:3)) break;", 1)

# --- 尺寸：原廠 Size index（男上衣胸圍、男褲腰圍吋、女上衣胸圍、女褲腰圍 cm）---
i = s.index("const SHOE=[];"); j = s.index("const SIZE_COLS={};", i)
s = s[:i] + r'''// PXG 尺寸（原廠訂單表 Size index）：MT 男上衣、MB 男褲、WT 女上衣、WB 女褲、F 配件。格子上的小字＝胸圍（cm）／腰圍（男褲吋、女褲 cm）
const SZ_ORDER=['W-XXS','W-XS','W-S','W-M','W-L','S','M','L','XL','2XL','3XL','4XL','F'];
const RUNS={MT:['M','L','XL','2XL'],MB:['S','M','L','XL','2XL','3XL','4XL'],WT:['W-XS','W-S','W-M','W-L'],WB:['W-XXS','W-XS','W-S','W-M','W-L'],F:['F']};
const SZ_NUM={MT:{top:{M:95,L:100,XL:105,'2XL':110}},MB:{bottom:{S:29,M:30,L:32,XL:33,'2XL':34,'3XL':36,'4XL':38}},
  WT:{top:{'W-XS':85,'W-S':90,'W-M':95,'W-L':100}},WB:{bottom:{'W-XXS':61,'W-XS':64,'W-S':67,'W-M':70,'W-L':73}}};
''' + s[j:]

# --- 下單分析：大類跟網頁一樣 ---
rep("const AN_GROUPS=[['上衣',['短袖T恤','長袖T恤','短袖POLO衫','長袖POLO衫']],['外套',['羽絨外套','輕量羽絨外套','外套']],['背心',['羽絨背心','背心']],['長褲',['長褲']]];",
    "// PXG：大類跟網頁一樣（上身／下身／配件）\nconst AN_GROUPS=[['上身',[]],['下身',[]],['配件',[]]];", 1)
rep("  if(!it) return '找不到商品';\n  const cat=String(it.cat||'');", "  if(!it) return '找不到商品';\n  return cgOf(it);\n  const cat=String(it.cat||'');", 1)
for a in ["notes?'這季目錄都是服裝，沒有配件和鞋。上衣是 T 恤和 POLO；外套含羽絨外套、輕量羽絨和 GORE-TEX 外套；背心含羽絨背心。':''"]:
    if a in s: rep(a, "notes?'大類跟網頁一樣：上身、下身、配件（帽款、球袋、包款、襪子、耳罩、脖圍）。':''", 1)
a = "'這季目錄都是服裝，沒有配件和鞋。大類依品類：上衣是 T 恤和 POLO，外套含羽絨外套、輕量羽絨和 GORE-TEX 外套，背心含羽絨背心。款色是款號加顏色；"
if a in s: rep(a, "'大類跟網頁一樣：上身、下身、配件（帽款、球袋、包款、襪子、耳罩、脖圍）。款色是款號加顏色；", 1)
a = "系列取商品資料的系列欄，寫成「產品線｜主題」，例如 PREMIUM TECH ESSENTIAL｜TOUGH、SNOW｜CANON。訂貨窗口不另外拆開。沒有系列欄的款，改用主題。"
if a in s: rep(a, "系列寫成「上市日期｜主題」，例如 2027/10/11 上市｜Cymatics Precision（Fall Active）。")

# --- 下單分析：大類用 cgOf（分頁是 Drop，不能拿來判斷服裝／配件）、系列＝Drop｜主題、台灣定價待定 ---
rep("const anG=(typeof anGroup==='function')?anGroup:(sheet=>{", "const anG=it=>cgOf(it); const anG0=(sheet=>{", 1)
rep("anG(it.sheet)", "anG(it)", 2); rep("anG(r.it.sheet)", "anG(r.it)", 1); rep("anG(x.it.sheet)", "anG(x.it)", 5)
rep("金額都是台灣建議售價（零售）。", "台灣定價待定，金額欄先顯示 0。", 2)
# --- 送到後台的明細「Drop」欄放 Drop（不是月份）---
rep("out.push({k:it.id,sheet:it.sheet,mon:it.mon,", "out.push({k:it.id,sheet:it.sheet,mon:(it.launch||it.mon),", 1)
# --- Excel 訂單本：「Drop」欄改「上市日期」（Marc 12/08：訂單本跟系統都不寫 Drop 幾）---
rep("'主題','Drop','品類'", "'主題','上市日期','品類'", 1)
rep("'主題':16,'Drop':9,", "'主題':16,'上市日期':11,", 1)
rep("it.theme||'',it.drop||'',it.cat||''", "it.theme||'',it.launch||'',it.cat||''", 1)
rep("|主題|Drop|品類|", "|主題|Drop|上市日期|品類|", 1)
# --- 傳單模式（還沒設收單網址）不顯示經銷商 Email 驗證列 ---
rep("const box=$('#acct'); if(!AUTH||adminEditing()){ box.hidden=true; return; }", "const box=$('#acct'); if(!AUTH||adminEditing()||!String((window.SDR_CONFIG||{}).SUBMIT_URL||'').trim()){ box.hidden=true; return; }", 1)
# --- 交單折數 ---
rep("const HO_DISC=0.5;   // 折數統一 5 折，可在交單檔「總表」改", "const HO_DISC=0.5;   // PXG 交單折數未確認，暫沿用 5 折；可在交單檔「總表」B4 改", 1)
# --- 商品圖下載 ZIP 名稱 ---
rep("const IMG_ROOT='DST 27FW Main Order';", "const IMG_ROOT='PXG FW27';", 1)
rep("`DST 27FW ${fsName(sh)} 商品圖.zip`", "`PXG FW27 ${fsName(sh)} 商品圖.zip`", 1)
rep('全部：DST 27FW Main Order/', '全部：PXG FW27/', 1)
open(R + 'index.html', 'w').write(s)
print('ok')
