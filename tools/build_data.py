# PXG FW27：從原廠 Partner order management list（sources/PXG_FW27_order_list.xlsx）產生 data.js、imgs.js、big/
# 用法：python3 -I tools/build_data.py
import openpyxl, json, hashlib, io, os, re, base64, sys, collections
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SRC = R + 'sources/PXG_FW27_order_list.xlsx'
_SRP = json.load(open(R + 'tools/srp_ntd.json', encoding='utf-8'))
SRP = _SRP['price']  # 台灣建議售價（SRP NT$ 版訂單本）
TWN = _SRP.get('twnote', {})
_RPS = json.load(open(R + 'tools/rp_src.json', encoding='utf-8'))['s2sku']
NO = {sk: k for k, v in _RPS.items() for sk in v}  # 序號＝原廠訂單本（ORDER BOOK）上的樣品號，同 T 欄 Sample number  # 台灣端備註 → 放進商品說明（ov）最前面
def with_twnote(sku, ov):
    n = TWN.get(sku, '')
    if not n: return ov
    if re.search(r'PL[FW]P', n):  # 備註已寫搭配哪款，拿掉原本籠統的「可與○○成套」
        ov = re.sub(r'，?可與[^，。]{1,8}成套', '', ov or '').strip('，')
    return n + ('。' + ov if ov and ov not in n else '')

# ---- 對照表 ----
DROP = {  # 原表 Concept → (分頁, 系列, Drop)
 'FW27 1st drop: Pre-Fall (Mesh Mix)': ('2027.8.2 PRE-FALL', 'Pre-Fall（Mesh Mix）', 'Drop 1'),
 'FW27 2st drop: Black Denim (Denim Texture)': ('2027.8.16 BLACK DENIM', 'Black Denim（Denim Texture）', 'Drop 2'),
 'FW27 3st drop: Black Denim (Layered)': ('2027.9.13 DENIM LAYERED', 'Black Denim（Layered）', 'Drop 3'),
 'FW27 5st drop: Cymatics Precision (Fall Active)': ('2027.10.11 FALL ACTIVE', 'Cymatics Precision（Fall Active）', 'Drop 5'),
 'FW27 6st drop: Cymatics Precision (Early Winter)': ('2027.11.15 EARLY WINTER', 'Cymatics Precision（Early Winter）', 'Drop 6'),
 'FW27 7st drop: Cymatics Precision (Winter Core)': ('2027.12.13 WINTER CORE', 'Cymatics Precision（Winter Core）', 'Drop 7'),
}
ZH = {
 'SEERSUCKER WINDBREAKER JK':'泡泡紗防風外套','PRINT CRINKLE ANORAK JK':'印花皺褶套頭外套','GENO MA-1 JK':'GENO MA-1 飛行外套',
 'NO-TAPE CRINKLE WINDBREAKER JK':'無壓條皺褶防風外套','ZEROG LIGHT DOWN VT':'ZEROG 輕量羽絨背心','HYBRID MIDDLE DOWN JK':'混材中量羽絨外套',
 'D.O. HEAVY DOWN VT':'D.O. 厚磅羽絨背心','D.O. MIDDLE DOWN JK':'D.O. 中量羽絨外套','MIXED MELANGE SS COLLAR SWEATER':'混色麻花短袖翻領針織衫',
 'DENIM-LIKE SS COLLAR SWEATER':'丹寧感短袖翻領針織衫','ESSENTIAL ROUND NECK SWEATER':'經典圓領毛衣','FAKE LAYERED COLLAR SWEATER':'假兩件翻領毛衣',
 'NEW OVERDYED PULLOVER SWEATER':'套染套頭毛衣','DYED RECON WINDPROOF SWEATER':'染色拼接防風毛衣','CASHMERE ROUND NECK SWEATER':'喀什米爾圓領毛衣',
 'CASH BLEND DOUBLE-COLLAR SWEATER':'喀什米爾混紡雙層領毛衣','HYBRID DETACHABLE HOOD SWEATER':'混材可拆帽毛衣','WINDPROOF HALF-ZIP PULLOVER':'防風半拉鍊套頭毛衣',
 'WINDPROOF DOWN CARDIGAN':'防風羽絨針織外套','WINDPROOF CARDIGAN':'防風針織外套','TONE-ON-TONE PULLOVER':'同色系套頭毛衣','HYBRID ZEROG JK':'ZEROG 混材針織外套',
 'KNIT DOWN VEST':'針織羽絨背心','HERRINGBONE COLLAR SS':'人字紋短袖 POLO 衫','PATTERN COLLAR SS':'圖紋短袖 POLO 衫','BUTTON DOWN COLLAR LS':'釦領長袖 POLO 衫',
 'DENIM POINT COLLAR SS':'丹寧點綴短袖 POLO 衫','ESSENTIAL COLLAR LS':'經典長袖 POLO 衫','WOVEN PRINT COLLAR LS':'梭織印花長袖 POLO 衫','ESSENTIAL BASELAYER LS':'經典長袖底層衣',
 'KNIT HYBRID LS':'針織混材長袖上衣','ESSENTIAL BRUSHED COLLAR LS':'經典刷毛長袖 POLO 衫','FAKE LAYERD COLLAR LS':'假兩件長袖 POLO 衫','PRINT HALF-ZIP LS':'印花半拉鍊長袖上衣',
 'HOOD LS':'長袖連帽上衣','BRUSHED BASELAYER LS':'刷毛長袖底層衣','RECON KNIT HYBRID COLLAR LS':'拼接針織混材長袖 POLO 衫','FLEECE TURTLE NECK':'刷毛高領上衣',
 'NECK WARMER BASELAYER LS':'附脖圍長袖底層衣','SEERSUCKER SET-UP SHORT PANTS':'泡泡紗套裝短褲','MELANGE STANDARD FIT PANTS':'麻花紗標準版長褲',
 'DYEING STANDARD FIT PANTS':'染色標準版長褲','TWO-TONE MELANGE TAPERD FIT PANTS':'雙色麻花紗錐形長褲','ESSENTIAL SLIM FIT PANTS':'經典修身長褲',
 'WOOL T/R STANDARD FIT PANTS':'羊毛混紡標準版長褲','STRIPE PATTERN WIDE FIT PANTS':'條紋寬版長褲','TWO-TONE HEAT STANDARD FIT PANTS':'雙色發熱標準版長褲',
 'PONTE STANDARD FIT PANTS':'羅馬布標準版長褲','DYEING SEMI-TAPPERED FIT PANTS':'染色微錐形長褲','INSULATED SEMI-TAPERED FIT PANTS':'保暖鋪棉微錐形長褲',
 'FLEECE WIDE PANTS':'刷毛寬版長褲','TEXTURED BONDING SLIM FIT PANTS':'紋理貼合修身長褲','T/R BONDING SLIM FIT PANTS':'T/R 貼合修身長褲','WOOL STANDARD FIT PANTS':'羊毛標準版長褲',
 'PADDING SEMI-TAPERED FIT PANTS':'鋪棉微錐形長褲','DENIM-LIKE JUMPSUIT':'丹寧感連身褲','ESSENTIAL WINDBREAKER JK':'經典防風外套','TEXTURED TR VT':'紋理 T/R 背心',
 'ESSENTIAL VT':'經典背心','MID-LENGTH JK':'中長版外套','RE-WOOL PUFF JK':'再生羊毛鋪棉外套','SOFT VOLUME DOWN JUMPER':'蓬鬆羽絨外套','KNIT COLLAR DOWN VEST':'針織領羽絨背心',
 'FUR-COLLAR KNIT HYBRID DOWN JK':'毛領針織混材羽絨外套','SMOCKING HEAVY DOWN JK':'縮褶厚磅羽絨外套','SHORT SLEEVE COLLAR SWEATER':'短袖翻領針織衫',
 'SHORT SLEEVE ROUND SWEATER':'短袖圓領針織衫','TWO-TONE PULLOVER SWEATER':'雙色套頭毛衣','FULL-ZIP VEST SWEATER':'全拉鍊針織背心','TEXTURED VEST SWEATER':'紋理針織背心',
 'CASHMERE CARDIGAN':'喀什米爾針織外套','CASHMERE PULLOVER':'喀什米爾套頭毛衣','CASHMERE LAYERED-COLLAR SWEATER':'喀什米爾疊領毛衣','SLIM-FIT COLLAR SWEATER':'修身翻領毛衣',
 'SUEDE-MIX KNIT VEST':'麂皮拼接針織背心','ARGYLE LAYERED SWEATER':'菱格紋假兩件毛衣','SLIM HIGH-NECK PULLOVER':'修身高領套頭毛衣','DYED CREW NECK SWEATER':'染色圓領毛衣',
 'ALPACA OPEN-COLLAR SWEATER':'羊駝毛開領毛衣','DOWN HYBRID HOOD PULLOVER':'羽絨混材連帽套頭衫','DOWN HYBRID FULL-ZIP SWEATER':'羽絨混材全拉鍊針織外套',
 'HOODED DOWN HYBRID JK':'羽絨混材連帽外套','MESH ZIP-UP VEST':'網眼拉鍊背心','MESH ROUND SS':'網眼短袖圓領衫','T/R SUCKER COLLAR SS':'T/R 泡泡紗短袖 POLO 衫',
 'TEXTURED COLLAR SS':'紋理短袖 POLO 衫','BASIC COLLAR LS':'基本款長袖 POLO 衫','SOFT BASELAYER':'柔軟底層衣','SUEDE MIDLAYER':'麂皮觸感中層衫','SUEDE TOUCH COLLAR LS':'麂皮觸感長袖 POLO 衫',
 'LAYERED COLLAR LS':'疊領長袖 POLO 衫','KNIT NECK LS':'針織領長袖上衣','SOFT ANORAK JK':'柔軟套頭外套','A/R COLLAR LS':'保暖混紡長袖 POLO 衫','SOFT A/R BASELAYER':'柔軟保暖混紡底層衣',
 'STRIPE A/R COLLAR LS':'條紋保暖混紡長袖 POLO 衫','LAYERED HIGH NECK LS':'假兩件高領長袖上衣','KNIT HYBRID COLLAR LS':'針織混材長袖 POLO 衫','MID SHORT PT':'中長版短褲',
 'HIP-UP SLIM BOOTS PT':'提臀修身靴型褲','WIDE FIT PT':'寬版長褲','KNIT SHORT PT':'針織短褲','BERMUDA SHORT PT':'百慕達短褲','BOOTS FIT PT':'靴型長褲','T/R WIDE FIT PT':'T/R 寬版長褲',
 'CORDUROY STRAIGHT PT':'燈芯絨直筒褲','BONDING BOOTS FIT PT':'貼合靴型長褲','PADDED BOOTS FIT PT':'鋪棉靴型長褲','BONDING WIDE FIT PT':'貼合寬版長褲','MESH FLARED SK':'網眼傘襬裙',
 'T/R SUCKER PLEATED SK':'T/R 泡泡紗百褶裙','T/R A-LINE SK':'T/R A 字裙','WRAP PLEATED SK':'裹身百褶裙','T/R PLEATED SK':'T/R 百褶裙','WOVEN SETUP SK':'梭織套裝裙','SUEDE A-LINE SK':'麂皮觸感 A 字裙',
 'WARM T/R WRAP SK':'保暖 T/R 裹身裙','PADDED A-LINE SK':'鋪棉 A 字裙','8.5" HYBRID STAND BAG':'8.5 吋 HYBRID 腳架球袋','8.0" LITE STAND BAG':'8.0 吋 LITE 輕量腳架球袋',
 '8.0" LIGHTWEIGHT STAND BAG':'8.0 吋輕量腳架球袋','DUAL TEXTURE BOSTON BAG':'雙材質波士頓衣物袋','URBAN UTILITY BOSTON BAG':'都會機能波士頓衣物袋','COMFY BAG':'COMFY 托特包',
 'GIANT COMFY BAG':'GIANT COMFY 大托特包','2-RAIL CARGO BIG POUCH':'雙拉鍊工裝大收納包','CRACKLE POUCH BAG':'裂紋收納包','BELT BAG':'腰包','NEST BUCKET BAG':'水桶包',
 'BASIC CORE FIT TRIM CAP':'基本款 Core Fit 滾邊球帽','BASIC CORE FIT CRACK LOGO CAP':'基本款 Core Fit 裂紋 LOGO 球帽','ESSENTIAL TRIM LINE CAP':'經典滾邊線條球帽',
 'ESSENTIAL CONTRAST BRIM CAP':'經典撞色帽簷球帽','RELAXED UNSTRUCTURED CAP':'休閒軟頂球帽','VINTAGE UNSTRUCTURED CAP':'復古軟頂球帽','CLASSIC CORDUROY CAP':'經典燈芯絨球帽',
 'SMALL LOGO FITTED CAP':'小 LOGO 合頭球帽','DUSTED SIDE LOGO CAP':'刷舊側邊 LOGO 球帽','KNIT WARMER BEANIE CAP':'針織保暖毛帽','HYDRO SHIELD BUCKET HAT':'防潑水漁夫帽',
 'ESSENTIAL BUCKET HAT':'經典漁夫帽','BASIC CORE VISOR':'基本款遮陽帽','PADDED BUCKET HAT':'鋪棉漁夫帽','KNIT BEANIE':'針織毛帽','BASIC RIBBON CAP':'緞帶球帽',
 'BALLMARKER CORD CAP':'燈芯絨球標球帽','VINTAGE MILITARY HAT':'復古軍帽','POM POM EARFLAP CAP':'毛球護耳帽','POM POM BEANIE':'毛球毛帽','TWO TONE WIDE VISOR':'雙色寬簷遮陽帽',
 'WINTER EARFLAP VISOR':'冬季護耳遮陽帽','AXIS VISOR':'AXIS 遮陽帽','LINE POINT VISOR':'線條點綴遮陽帽','FLOWING SILHOUETTE HAT':'垂墜造型帽','EARMUFF BUCKET HAT':'護耳漁夫帽',
 'SUDED VISOR':'麂皮觸感遮陽帽','LOW SOCKS':'短襪','MID SOCKS':'中筒襪','HIGH SOCKS':'高筒襪','STRIPE KNEE SOCKS':'條紋及膝襪','COLOR BLOCK HIGH SOCKS':'撞色高筒襪',
 'WINTER KNEE SOCKS':'冬季及膝襪','RIBBON KNEE SOCKS':'緞帶及膝襪','KNEE HIGH SOCKS':'及膝長襪','SHIELD NECK WARMER':'防風脖圍','COMPACT EARMUFFS':'輕巧耳罩',
}
CAT = {'Jacket':'外套','Down (Padding) Jacket':'羽絨外套','Sweater (Pullover)':'毛衣','Sweater (Zip-up)':'針織外套','Sweater (Vest)':'針織背心','Collared Short TS':'短袖POLO衫',
 'Collared Long TS':'長袖POLO衫','Round Long TS':'長袖上衣','Round Short TS':'短袖上衣','Half Zip Long TS':'長袖上衣','Sweat Shirts(MTM, HOODY)':'長袖上衣','Mid-Layer':'長袖上衣',
 'Vest':'背心','Down (Padding) Vest':'羽絨背心','Half Zip Sleeveless':'背心','Long Pants':'長褲','Short Pants':'短褲','A-line Skirt':'裙子','H-line Skirt':'裙子','One Piece, Jump Suit':'連身褲',
 'Standbag':'球袋','Bostonbag':'衣物袋','Small Bag (Pouch, Clutch, Tote)':'包款','Small ACC (골프 용품)':'配件','CAP':'球帽','Hat / Beanie / Hunting':'帽款','Visor':'遮陽帽','Socks':'襪子'}
FEAT = {'100% CASHMERE':'100% 喀什米爾','30% CASHMERE':'含 30% 喀什米爾','BAG WITH A NEW SILHOUETTE':'全新包型','Brushed Bonded Fabric':'刷毛貼合布料','CONTRAST COLOR DETAILS':'撞色細節',
 'CORE BAG LONGTIME BESTSELLER':'長銷經典包款','DENIM LIKE':'丹寧質感布料','DETACHABLE KNIT DETAIL':'可拆式針織細節','DETACHABLE WINDPROOF INNER':'可拆式防風內層','DOWN FILLING -50%':'羽絨填充量減半，較輕薄',
 'ENHANCED BACK PADDING':'背部加強襯墊','FEMININE TEXTURE AND COLORS':'女性化的布料紋理與配色','Denim-like Point':'丹寧感點綴','Fake-Layered':'假兩件設計','HERRINGBONE PATTERN':'人字紋',
 'HYBRID INSULATED PANTS':'混材保暖長褲','Heat-generating Fabric':'發熱布料','Knit Hybrid':'針織混材','LIGHTWEIGHT & SOFT SUMMER KNIT':'輕薄柔軟的夏季針織','LIGHTWEIGHT WINDPROOF SWEATER':'輕量防風毛衣',
 "MEN'S CAP WITH EAR FLAPS":'附護耳','MILITARY-INSPIRED DETAILS':'軍裝風細節','MILITARY-INSPIRED DETAILS; MATCHING CADDY BAG':'軍裝風細節，有同系列球袋可搭配','MIXED MATERIALS':'混搭材質','NECK WARMER':'附脖圍',
 'Outer SET-UP':'可與外套成套','PANTS SET':'可與長褲成套','PANTS SET-UP':'可與長褲成套','PATTERN POINT':'圖紋點綴','PRINT ON CRACKED FABRIC':'裂紋布料印花','Pattern Effects':'圖紋效果',
 'REFLECTIVE TAPE DETAIL':'反光條細節','REWOOL FILLING':'再生羊毛填充','SKIRT SET':'可與裙子成套','SKIRT SET-UP':'可與裙子成套','Sucker Fabric Pants':'泡泡紗布料','T-SHIRTS SET-UP':'可與上衣成套',
 'TAPELESS ZIPPER':'無壓條拉鍊','THIN DOWN':'薄羽絨','W100, SWEATER(VEST ZIP-UP) SET-UP':'100% 羊毛，可與拉鍊針織背心成套','WASHABLE SUEDE, SKIRT SET-UP':'可水洗麂皮，可與裙子成套',
 'WASHABLE SUEDE, T-SHIRTS(MIDLAYER) SET-UP':'可水洗麂皮，可與中層衫成套','WHOLE MESH, SKIRT SET-UP':'全網眼布，可與裙子成套','WHOLE MESH, VEST/T-SHIRTS SET-UP':'全網眼布，可與背心／上衣成套',
 'WINDPROOF LINING TO BE ADDED':'加防風內裡',"WOMEN'S CORDUROY CAP WITH BALL MARKER DETAIL":'燈芯絨帽身，附球標',"WOMEN'S HAT WITH A DISTINCTIVE SILHOUETTE":'帽型有辨識度',
 "WOMEN'S SUEDE VISOR MATCHING APPAREL FABRIC":'麂皮觸感，與服裝同布料',"WOMEN'S VISOR WITH DETACHABLE EAR FLAPS":'可拆式護耳',"WOMEN'S WINTER KNEE-HIGH SOCKS WITH WOOL YARN":'羊毛紗冬季及膝襪',
 'WOOL JERSEY LINING, T-SHIRTS(ANORAK) SET-UP':'羊毛針織內裡，可與套頭外套成套','WOOL JERSEY PARTIAL LINING, SKIRT SET-UP':'局部羊毛針織內裡，可與裙子成套'}
FEAT_SKIP = {'CHANGED TO VEST','HOOD REMOVED','None'}   # 原廠開發變更紀錄，不是商品說明
COLOR = {'Ash Grey':'灰色','BK Pattern':'黑色圖紋','BK/WH Combination':'黑白配色','BROWN':'棕色','Beige':'米色','Black':'黑色','D/Grey':'深灰','GY Pattern':'灰色圖紋','IVORY':'象牙白',
 'L/Beige':'淺米','L/Grey':'淺灰','M/Grey':'中灰','PINK':'粉紅','Red':'紅色','White':'白色'}
FIB = {'P':'聚酯纖維','PE':'聚酯纖維','PL':'聚酯纖維','T':'聚酯纖維','P9':'聚酯纖維','N':'尼龍','NY':'尼龍','PA':'尼龍','PU':'彈性纖維','SP':'彈性纖維','EA':'彈性纖維','EL':'彈性纖維','ELA':'彈性纖維',
 'C':'棉','W':'羊毛','WOOL':'羊毛','A':'壓克力纖維','AC':'壓克力纖維','ACR':'壓克力纖維','R':'嫘縈','RA':'嫘縈','V':'嫘縈','VI':'嫘縈','VIS':'嫘縈','CV':'嫘縈','CASH':'喀什米爾','CASHMERE':'喀什米爾',
 'S':'蠶絲','SILK':'蠶絲','ALP':'羊駝毛','ALPACA':'羊駝毛','M':'莫代爾','LYOCELL':'萊賽爾','TEN':'天絲','PBT':'PBT 彈性纖維','PTT':'PTT 彈性纖維','PPT':'PTT 彈性纖維','ACE':'醋酸纖維',
 'EI':'彈性纖維','PUP':'彈性纖維'}
WORD = {'CORDUROY':'燈芯絨','SUEDE':'麂皮觸感布料','TACTEL':'TACTEL® 尼龍','CASHMERE':'喀什米爾','WOOL/CASHMERE':'羊毛／喀什米爾'}
def comp_zh(s):
    s = str(s or '').strip()
    if not s or s == 'None': return ''
    u = s.upper().replace('  ', ' ')
    if u in WORD: return WORD[u]
    m = re.match(r'^([A-Za-z]+)\s*(\d+)$', s.replace(' ', ''))
    if m and m.group(1).upper() in FIB: return f'{FIB[m.group(1).upper()]} {m.group(2)}%'
    m = re.match(r'^(.+?)\s+([\dW./]+(?:/[\dW.]+)*)$', s.strip())
    if not m: return s
    names = [x.strip() for x in m.group(1).split('/')]; nums = [x.strip() for x in m.group(2).split('/')]
    if len(names) != len(nums): return s
    out = []
    for a, b in zip(names, nums):
        b = b.lstrip('W')
        out.append(f'{FIB.get(a.upper(), a)} {b}%')
    return '／'.join(out)
def fit_of(en):
    u = en.upper()
    for k, v in [('SEMI-TAPERED','微錐形'),('SEMI-TAPPERED','微錐形'),('TAPERD','錐形'),('SLIM FIT','修身版'),('STANDARD FIT','標準版'),('WIDE FIT','寬版'),('WIDE PANTS','寬版'),
                 ('BOOTS FIT','靴型'),('BOOTS PT','靴型'),('STRAIGHT','直筒'),('SLIM-FIT','修身版'),('SLIM HIGH','修身版')]:
        if k in u: return v
    return ''

# 尺寸（原表 Size index；灰格＝不開，跟 size index 一致）
RUN = {'MTOP':('MT','top',['M','L','XL','2XL']), 'MBOTTOM':('MB','bottom',['S','M','L','XL','2XL','3XL','4XL']),
       'WTOP':('WT','top',['W-XS','W-S','W-M','W-L']), 'WBOTTOM':('WB','bottom',['W-XXS','W-XS','W-S','W-M','W-L']), 'Headwear/ACC':('F','top',['F'])}

def main():
    wb = openpyxl.load_workbook(SRC, data_only=True); ws = wb.worksheets[0]
    imgs = collections.defaultdict(list)
    for i, im in enumerate(ws._images): imgs[im.anchor._from.row + 1].append((i, im))
    os.makedirs(R + 'big', exist_ok=True)
    THUMB = {}; items = []; seen = {}; issues = []
    no = collections.Counter()
    for r in range(22, ws.max_row + 1):
        sku = ws[f'W{r}'].value
        if not sku: continue
        v = lambda c: ws[f'{c}{r}'].value
        enRaw = re.sub(r'\s+', ' ', str(v('AG')).strip())
        g = v('AF'); div = v('AE'); ct = v('CT')
        base = re.sub(r'^(MNS|WMNS) ', '', enRaw).upper().replace('PONTE', 'PONTE')
        zh = ZH.get(base) or ZH.get(base.title()) or ''
        if not zh: issues.append(f'缺中文品名：{enRaw}'); zh = enRaw
        gen = {'M':'男','W':'女','U':'中性'}[g]
        if 'WMNS' in enRaw.split(' ')[0]: gen = '女'
        if g == 'U' and enRaw.startswith('WMNS'): gen = '女'
        if div == 'APP' or enRaw.startswith(('MNS','WMNS')): zh = zh + ('（男）' if gen == '男' else '（女）' if gen == '女' else '')
        sheet, theme, drop = DROP[v('AO')]
        run, part, sizes = RUN[ct]
        if sku in seen:
            prev = seen[sku]; prev['note'] = (prev.get('note','') + f'\n原廠訂單表在 {v("AK").year}/{v("AK").month}/{v("AK").day} 上市那一波也列了這個品號（同款同色），只列一次').strip()
            issues.append(f'重複品號：{sku} 在 {prev["drop"]} 與 {drop} 各列一次，網站只列 {prev["drop"]}')
            continue
        avc = v('AV'); cat = CAT[avc]
        if cat == '羽絨外套' and re.search(r'\bVT\b|VEST', enRaw): cat = '羽絨背心'
        if avc == 'Sweater (Pullover)' and re.search(r'\bJK\b', enRaw): cat = '針織外套'
        if avc == 'Sweater (Pullover)' and 'VEST' in enRaw: cat = '針織背心'
        if avc.startswith('Hat') : cat = '毛帽' if 'BEANIE' in enRaw else '漁夫帽' if 'BUCKET' in enRaw else '帽款'
        if 'BEANIE' in enRaw: cat = '毛帽'
        if 'EARMUFF' in enRaw and 'HAT' not in enRaw: cat = '配件'
        if 'NECK WARMER' == base[-11:] or base == 'SHIELD NECK WARMER': cat = '配件'
        if 'BELT BAG' in enRaw: cat = '包款'
        feat = str(v('BA') or '').strip()
        ov = '' if feat in FEAT_SKIP or not feat else FEAT.get(feat, '')
        if feat and feat not in FEAT_SKIP and not ov: issues.append(f'缺特色翻譯：{feat}')
        comp = str(v('AY') or '').strip(); compZh = comp_zh(comp)
        kw = {'Knit':'針織','Woven':'梭織'}.get(v('AX'), '')
        fit = fit_of(enRaw)
        fab = '\n'.join(x for x in [f'布料：{kw}' if kw else '', f'材質：{compZh}' + (f'（{comp}）' if compZh != comp else '') if compZh else '', f'版型：{fit}' if fit else ''] if x)
        seg = v('AN'); key = v('AP') == 'Y'
        icon = {'TOP':'TOP 主打','CORE':'CORE 基本'}.get(seg, '')
        dt = []
        if ov: dt.append('・' + ov)
        if key: dt.append('・原廠形象穿搭款（Key outfit）')
        if len(dt) == 1 and ov: dt = []   # 只有一句特色時不重複放進細節
        seg_zh = {'TOP':'TOP（行銷主打）','ENHANCED':'ENHANCED（強化款）','CORE':'CORE（基本款）'}.get(seg, '')
        launch = v('AK'); etd = v('CQ')
        cc = str(v('AH') or '').strip(); color_en = str(v('AI') or '').strip()
        color = COLOR.get(color_en, color_en)
        # 圖：同列多張時取最後加入的（前面幾張是原表殘留的錯置圖）
        h = ''
        if imgs.get(r):
            im = max(imgs[r], key=lambda x: x[0])[1]
            data = im._data(); h = hashlib.md5(data).hexdigest()[:12]
            if h not in THUMB:
                pil = Image.open(io.BytesIO(data)).convert('RGBA')
                bg = Image.new('RGB', pil.size, 'white'); bg.paste(pil, mask=pil.split()[3]); pil = bg
                big = pil.copy()
                # 原廠表內嵌圖解析度低（中位數約 630px 寬、一張圖並排 2–3 色）：小圖用 Lanczos 放大到約 1600px 寬再稍微銳化，網頁放大與裁單色時線條比較清楚
                if big.width < 1600:
                    f = min(3.0, 1600 / big.width); big = big.resize((round(big.width * f), round(big.height * f)), Image.LANCZOS)
                    from PIL import ImageFilter; big = big.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
                big.thumbnail((2000, 2000)); big.save(R + f'big/{h}.jpg', quality=93)
                t = pil.copy(); t.thumbnail((360, 360)); b = io.BytesIO(); t.save(b, 'JPEG', quality=78)
                THUMB[h] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
        else: issues.append(f'沒有款式圖：{sku}')
        no[sheet] += 1
        it = {'id': sku, 'sheet': sheet, 'mon': drop, 'theme': '', 'series': f'{launch.year}/{launch.month}/{launch.day} 上市｜{theme}', 'drop': drop,
              'cat': cat, 'gen': gen, 'style': v('V'), 'zh': zh, 'en': enRaw, 'color': f'{color}（{color_en}）' if color != color_en else color_en, 'cc': cc, 'sku': sku,
              'fab': fab, 'tech': comp if comp != 'None' else '', 'ov': with_twnote(sku, ov),
            'no': NO.get(sku, ''), 'dt': '\n'.join(dt), 'icon': icon, 'seg': seg_zh,
              'launch': f'{launch.year}/{launch.month}/{launch.day}', 'price': SRP.get(sku, 0), 'sizes': sizes, 'doll': h, 'part': part, 'run': run, 'div': div}
        if key: it['key'] = 1
        seen[sku] = it; items.append(it)
    # 排序：分頁（Drop）→ 性別 → 大類 → 原表順序
    SH = [x[0] for x in DROP.values()]
    cgo = lambda i: 2 if i['div'] == 'ACC' else (1 if i['part'] == 'bottom' else 0)
    gno = {'男':0,'女':1,'中性':2}
    order = {i['id']: k for k, i in enumerate(items)}
    # 同款各色排一起：用款號第一次出現的位置排序
    first = {}
    for i in items: first.setdefault((i['sheet'], i['style']), order[i['id']])
    items.sort(key=lambda i: (SH.index(i['sheet']), cgo(i), gno[i['gen']], first[(i['sheet'], i['style'])], order[i['id']]))
    cnt = collections.Counter()
    with open(R + 'data.js', 'w') as f:
        f.write('/* PXG FW27 經銷訂貨商品資料：tools/build_data.py 由原廠 Partner order management list 產生。一筆＝一個款色。price＝台灣建議售價（tools/srp_ntd.json）。 */\n')
        f.write('window.SDR_ITEMS=' + json.dumps(items, ensure_ascii=False) + ';\n')
    with open(R + 'imgs.js', 'w') as f: f.write('window.SDR_IMG=' + json.dumps(THUMB) + ';\n')
    os.makedirs(R + 'tools/match', exist_ok=True)
    with open(R + 'tools/match/issues.txt', 'w') as f: f.write('\n'.join(issues) + '\n')
    print(len(items), 'items', len(set(i['style'] for i in items)), 'styles', len(THUMB), 'imgs'); print('\n'.join(issues))
    print(collections.Counter(i['sheet'] for i in items)); print(collections.Counter(i['cat'] for i in items))
main()
