"""產生 rp.js（實體圖）。
來源：tools/rp_src.json（Sample number → 款色、Drive 檔案）；圖檔已在 big/rp_<sample>[_n].jpg（長邊 1600px）。
規則：同一個樣品號依檔名排序，第一張＝正面、第二張＝背面（服裝檔名是 -1/-2，配件是無後綴/-1）（配件寫實體照 1／2）；人工判斷存疑的寫在 NOTE；
沒有實拍的款色借同款有實拍的顏色（PXG_RPB）。重跑安全。
"""
import json, os, re
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(ROOT, 'tools/rp_src.json'), encoding='utf-8'))
s = open(os.path.join(ROOT, 'data.js'), encoding='utf-8').read()
items = json.loads(s[s.index('['):s.rindex(']') + 1])
by_sku = {}
for it in items:
    by_sku.setdefault(it['sku'], it)

# 檔案命名錯開的：266-2 是 PLWPM4129-41（樣品號 2667）的背面
EXTRA = {'2667': [('rp_266_2', 1)]}
SKIP = {'4308'}  # 暖手套，訂單本沒有這款

# 目視比對後存疑的款色（照片顏色和訂單本色號對不上，或拍到的樣品顏色不同）
NOTE = {
    'PLWPW8522-05': '此款照片不一定正確：樣品是黑色，訂單本只有米色(05)，款式供參考',
    'PLFPM6106-21': '此款照片不一定正確：照片是假人身上的銀灰色樣品，和黑色(21)看起來不同，款式供參考',
    'PLFPM5109-21': '此款照片不一定正確：照片是假人身上的灰色樣品，和黑色(21)看起來不同，款式供參考',
    'PLWPM9619-87': '此款照片不一定正確：樣品看起來是黑色，不是棕色(87)，款式供參考',
    'PLWPW9624-87': '此款照片不一定正確：樣品是黑色帽身配棕色毛球，款式圖是棕色帽身，顏色以訂單本為準',
    'PLWPW2117-02': '此款照片不一定正確：樣品是黑白條紋，款式圖是棕色條紋，顏色以訂單本為準',
    'PLWPW1116-01': '此款照片不一定正確：樣品偏米色，訂單本為白色(01)，顏色以訂單本為準',
}

def cname(it):
    return f"{re.sub(r'（.*', '', it['color'])}({it['cc']})"

RP, RPI, RPN, RPB = {}, {}, {}, {}
for samp, files in src['files'].items():
    if samp in SKIP or samp not in src['s2sku']:
        continue
    lst = []
    for f in files:
        m = re.match(r'(\d+)(?:-(\d+))?\.', f['name'])
        lst.append((m.group(2) and int(m.group(2)) or 0, 'rp_' + m.group(1) + ('_' + m.group(2) if m.group(2) else '')))
    lst += [(n, k) for k, n in EXTRA.get(samp, [])]
    lst.sort()
    for sku in src['s2sku'][samp]:
        it = by_sku.get(sku)
        if not it:
            continue
        acc = it.get('div') == 'ACC'
        out = []
        for j, (n, k) in enumerate(lst):
            p = os.path.join(ROOT, 'big', k + '.jpg')
            if not os.path.exists(p):
                continue
            RP[k] = list(Image.open(p).size)
            if acc:
                cap = f'實體照 {j + 1}' if len(lst) > 1 else '實體照'
            else:
                cap = '實體正面' if j == 0 else '實體反面'
                if len(lst) == 1:
                    cap = '實體照'
            if sku in NOTE:
                cap += '（不一定正確）'
            out.append([k, cap])
        if out:
            RPI[it['id']] = out
            if sku in NOTE:
                RPN[it['id']] = NOTE[sku]

# 同款借圖：沒有實拍的款色，借同款有實拍、照片確定的顏色（優先第一個）
by_style = {}
for it in items:
    by_style.setdefault(it['style'], []).append(it)
for it in items:
    if it['id'] in RPI:
        continue
    cand = [o for o in by_style[it['style']] if o['id'] in RPI and o['id'] not in RPN] or \
           [o for o in by_style[it['style']] if o['id'] in RPI]
    if cand:
        o = cand[0]
        RPB[it['id']] = [o['id'], f"實際商品為 {cname(it)}，實體圖為同款 {cname(o)} 款式供參考，顏色不同"]

head = ('// PXG FW27 實體圖（Greta 提供韓國展示會樣品照，Drive「PXG Sample Photos」，2026-12-11 匯入）。'
        'tools/build_rp.py 產生，對照用訂單本 T 欄 Sample number。PXG_RP: 圖檔鍵 → [寬,高]（big/<鍵>.jpg，長邊 1600px）；'
        'PXG_RPI: 款色 id → [[圖檔鍵, 說明]]；PXG_RPN: 存疑說明；PXG_RPB: 沒實拍的款色借同款\n')
js = head + ''.join(f'window.{n}={json.dumps(v, ensure_ascii=False, separators=(",", ":"))};\n'
                   for n, v in [('PXG_RP', RP), ('PXG_RPI', RPI), ('PXG_RPB', RPB), ('PXG_RPN', RPN), ('PXG_RPS', {})])
open(os.path.join(ROOT, 'rp.js'), 'w', encoding='utf-8').write(js)
none = [it['id'] for it in items if it['id'] not in RPI and it['id'] not in RPB]
print(f'實拍 {len(RPI)} 款色、存疑 {len(RPN)}、借同款 {len(RPB)}、沒有圖 {len(none)}：{none}')
