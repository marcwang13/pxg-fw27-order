REPO='/home/claude/pxg-fw27-order'; KEY='pxg-fw27'
TITLE='PXG FW27 系列樹狀圖'; WM='PXG'; H1='FW27 系列樹狀圖'
LINK='https://marcwang13.github.io/pxg-fw27-order/'; PDF='PXG_FW27_系列樹狀圖.pdf'
ROOT='PXG FW27'; ROOTSUB='經銷訂貨'; COLS=2
SALES_BRAND='PXG'
FOOT='資料來源：PXG FW27 經銷訂貨系統，2026/12 版。品類銷售佔比＝WHL 系統直營門市 2025/12–2026/11。台灣建議售價尚未定價。角色標籤依原廠主打／強化／基本分級與去年直營品類銷售判斷，為艾盟仕內部整理，供選貨參考。'
SPEC={'喀什米爾':'喀什米爾','ZEN-O':'ZEN-O','RICON':'RICON','ZERO-G':'ZERO-G','無壓條拉鍊':'無壓條拉鍊外套'}
DROP={'Pre-Fall（Mesh Mix）':'PRE-FALL Mesh Mix（8/2）','Black Denim（Denim Texture）':'BLACK DENIM Texture（8/16）','Black Denim（Layered）':'BLACK DENIM Layered（9/13）','Cymatics Precision（Fall Active）':'CYMATICS Fall Active（10/11）','Cymatics Precision（Early Winter）':'CYMATICS Early Winter（11/15）','Cymatics Precision（Winter Core）':'CYMATICS Winter Core（12/13）'}
def series(x):
    if x['div']=='ACC':
        c=x['cat']
        return '帽款' if '帽' in c else '襪子' if '襪' in c else '包袋' if c in ('包款','球袋','衣物袋') else '其他配件'
    if x.get('theme') in SPEC: return SPEC[x['theme']]
    return DROP[x['series'].split('｜',1)[1]]
def intro(name,v): return ''
def grp(x): return x['series'].split('｜',1)[1].split('（')[0]
BOOKS=[dict(k='app',t='服裝',sub='Apparel',season='FW27',col='#1d1d1b',mc='APP',lines=[
   dict(name='PRE-FALL',match=lambda x:x['div']=='APP' and grp(x)=='Pre-Fall' and x.get('theme') not in SPEC,t='8 月初秋換季，Mesh Mix 網眼拼接。'),
   dict(name='BLACK DENIM',match=lambda x:x['div']=='APP' and grp(x)=='Black Denim' and x.get('theme') not in SPEC,t='8–9 月黑色丹寧主題：Denim Texture 與 Layered 疊穿。'),
   dict(name='CYMATICS PRECISION',match=lambda x:x['div']=='APP' and grp(x)=='Cymatics Precision' and x.get('theme') not in SPEC,t='10–12 月秋冬主題：Fall Active、Early Winter 到 Winter Core 羽絨。'),
   dict(name='特殊材質',match=lambda x:x['div']=='APP' and x.get('theme') in SPEC,t='喀什米爾、ZEN-O、ZERO-G、RICON 等機能與高級材質款。'),
 ]),
 dict(k='acc',t='配件',sub='Accessories',season='FW27',col='#7a6a4f',mc='ACC',lines=[
   dict(name='配件',match=lambda x:x['div']=='ACC',t='帽款、襪子、包袋與球場配件，跟著各檔期配色。'),
 ])]
P={
'PRE-FALL Mesh Mix（8/2）':dict(role='補充款',pos='初秋換季款，沒有主打款，POLO、毛衣、短褲裙少量補。',intro='8/2 上市，網眼拼接的短袖 POLO、毛衣、短褲與裙子。'),
'BLACK DENIM Texture（8/16）':dict(role='主力',pos='POLO 佔去年直營服裝 3 成，這檔短袖 POLO 最多、有主打款。',intro='8/16 上市，丹寧紋理短袖 POLO、長褲與毛衣。'),
'BLACK DENIM Layered（9/13）':dict(role='長銷基本',pos='基本款比例最高，長袖 POLO、毛衣與裙子，換季疊穿。',intro='9/13 上市，疊穿主題的毛衣、長袖 POLO、長袖上衣與裙子。'),
'CYMATICS Fall Active（10/11）':dict(role='主力',pos='款數最多、主打款最多的一檔，秋季毛衣、長褲、長袖 POLO 都齊。',intro='10/11 上市，秋季機能毛衣、長褲、長袖上衣與外套。'),
'CYMATICS Early Winter（11/15）':dict(role='長銷基本',pos='入冬毛衣、長褲與長袖 POLO，延續 Fall Active 配色。',intro='11/15 上市，毛衣、長褲、長袖 POLO 與針織外套。'),
'CYMATICS Winter Core（12/13）':dict(role='主力',pos='外套佔去年直營服裝 14%，這檔羽絨外套、長褲是冬季主力。',intro='12/13 上市，羽絨外套與背心、長褲、針織外套。'),
'喀什米爾':dict(role='高單形象',pos='喀什米爾毛衣與針織外套，高單形象款。',intro='喀什米爾毛衣、針織外套與背心，分三檔上市。'),
'ZEN-O':dict(role='新品',pos='主打機能外套，建議中等深度。',intro='ZEN-O 機能外套。'),
'ZERO-G':dict(role='高單形象',pos='主打輕量保暖，羽絨背心與針織外套。',intro='ZERO-G 羽絨背心與針織外套。'),
'RICON':dict(role='補充款',pos='RICON 材質毛衣與長袖 POLO。',intro='RICON 材質毛衣與長袖 POLO。'),
'無壓條拉鍊外套':dict(role='新品',pos='主打外套款，少量。',intro='無壓條拉鍊設計外套。'),
'帽款':dict(role='主力',pos='帽子佔去年直營配件 33%，球帽、遮陽帽、漁夫帽、毛帽各檔都有。',intro='球帽、遮陽帽、漁夫帽與秋冬毛帽，跟著各檔期配色。'),
'包袋':dict(role='主力',pos='包款、衣物袋、球袋合計佔去年直營配件約 4 成。',intro='包款、球袋與衣物袋。'),
'襪子':dict(role='加購小物',pos='襪子佔去年直營配件 9%，加購款。',intro='各檔期配色的高爾夫襪。'),
'其他配件':dict(role='加購小物',pos='球場小配件，加購款。',intro='球場小配件。'),
}
