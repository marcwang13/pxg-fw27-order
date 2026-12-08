# 多色款式圖 → 單色裁切框（pc.js：window.PXG_PC={款色id:[左,上,右,下] 比例]}），比照 DSTC pc.js。
# 原廠訂單表同一張圖常把同款各色並排（每色正面＋背面）。這支程式：
#   1. 依欄位留白切出各段，再把顏色相近且相鄰的段合併成一個配色（正面＋背面）
#   2. 依各配色的平均顏色，對到該圖的各個款色（顏色名稱 → 預期色）
# 人工指定放 tools/pc_override.json：{"款色id": [l,t,r,b]} 或 {"款色id": null}（不裁、顯示整張）
import json, os, sys, collections, itertools
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
EXP = {'White':(250,250,250),'IVORY':(238,233,218),'L/Beige':(222,212,192),'Beige':(200,186,160),'L/Grey':(205,205,205),'Ash Grey':(172,172,172),
       'M/Grey':(140,140,140),'D/Grey':(85,85,88),'Black':(28,28,28),'PINK':(232,184,190),'Red':(175,40,45),'BROWN':(115,78,58),
       'BK Pattern':(55,55,55),'GY Pattern':(150,150,150),'BK/WH Combination':(110,110,110)}
def color_en(it): c = it['color']; return c[c.index('（')+1:-1] if '（' in c else c

def panels(path):
    im = np.asarray(Image.open(path).convert('RGB')).astype(float)
    H, W, _ = im.shape
    lum = im.mean(axis=2)
    mask = lum < 236
    col = mask.sum(axis=0) > max(2, H * 0.004)
    segs = []; x = 0
    while x < W:
        if col[x]:
            s = x
            while x < W and col[x]: x += 1
            if x - s > W * 0.02: segs.append([s, x])
        else: x += 1
    if not segs: return [], (W, H)
    # 每段平均色（只算有內容的像素）
    def mean(s, e):
        m = mask[:, s:e]; px = im[:, s:e][m]
        return px.mean(axis=0) if len(px) else np.array([255., 255, 255])
    info = [dict(s=s, e=e, c=mean(s, e)) for s, e in segs]
    # 合併：相鄰、顏色差小 → 同一個配色
    groups = [[info[0]]]
    for a in info[1:]:
        b = groups[-1][-1]; g = groups[-1]
        gc = np.mean([x['c'] for x in g], axis=0)
        gap = a['s'] - b['e']
        if np.abs(a['c'] - gc).max() < 26 and len(g) < 2 and gap < W * 0.06: g.append(a)
        else: groups.append([a])
    out = []
    for g in groups:
        s = g[0]['s']; e = g[-1]['e']
        rows = np.where(mask[:, s:e].sum(axis=1) > 0)[0]
        t, b = (rows[0], rows[-1] + 1) if len(rows) else (0, H)
        out.append(dict(box=[s, t, e, b], c=np.mean([x['c'] for x in g], axis=0)))
    return out, (W, H)

def assign(ps, its):
    # 各款色的預期色 vs 各配色平均色，找總距離最小的一對一配對
    n, k = len(its), len(ps)
    if k < n: return None
    exp = [np.array(EXP.get(color_en(i), (128,128,128)), float) for i in its]
    best = None
    for perm in itertools.permutations(range(k), n):
        d = sum(np.linalg.norm(exp[a] - ps[p]['c']) for a, p in enumerate(perm))
        # 原表各色順序通常跟圖上左到右一致：順序一致時給一點加分
        if list(perm) == sorted(perm): d *= 0.85
        if best is None or d < best[0]: best = (d, perm)
    return best[1]

def main():
    s = open(R + 'data.js').read(); items = json.loads(s[s.index('['):s.rindex(']') + 1])
    by = collections.defaultdict(list)
    for i in items:
        if i['doll']: by[i['doll']].append(i)
    ov = {}
    if os.path.exists(R + 'tools/pc_override.json'): ov = json.load(open(R + 'tools/pc_override.json'))
    PC = {}; log = []
    for h, its in by.items():
        ps, (W, H) = panels(R + f'big/{h}.jpg')
        if len(ps) <= 1 and len(its) == 1: continue
        perm = assign(ps, its) if len(ps) > 1 else None
        if perm is None:
            log.append(f'{h}\t{len(ps)} 配色 / {len(its)} 款色\t未裁\t' + ','.join(i['id'] for i in its)); continue
        for a, p in enumerate(perm):
            x0, y0, x1, y1 = ps[p]['box']; pad = int(W * 0.01)
            x0 = max(0, x0 - pad); x1 = min(W, x1 + pad); y0 = max(0, y0 - pad); y1 = min(H, y1 + pad)
            PC[its[a]['id']] = [round(x0 / W, 4), round(y0 / H, 4), round(x1 / W, 4), round(y1 / H, 4)]
        log.append(f'{h}\t{len(ps)} 配色 / {len(its)} 款色\t自動\t' + ','.join(f"{i['id']}→{perm[a]+1}" for a, i in enumerate(its)))
    # 2026-12-08 目視全檢過的裁切框（比例，跟圖片解析度無關）優先，避免重產圖片後自動切法跑掉
    if os.path.exists(R + 'tools/pc_reviewed.json'):
        PC.update(json.load(open(R + 'tools/pc_reviewed.json')))
    for k, v in ov.items():
        if v is None: PC.pop(k, None)
        else: PC[k] = v
    with open(R + 'pc.js', 'w') as f: f.write('/* 多色款式圖單色裁切框：tools/percolor.py 產生（人工修正在 tools/pc_override.json） */\nwindow.PXG_PC=' + json.dumps(PC) + ';\n')
    os.makedirs(R + 'tools/match', exist_ok=True)
    open(R + 'tools/match/percolor.tsv', 'w').write('\n'.join(log) + '\n')
    print(len(PC), '款色有裁切框'); print(sum(1 for l in log if '未裁' in l), '張圖未裁')
main()
