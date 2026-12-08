#!/usr/bin/env python3
"""把原廠 FW27 PXG CONVENTION / GTM UPDATE 簡報（2026-12-08）的商品資訊套進 data.js。
跑在 build_data.py 之後（build_data 重產 data.js 會蓋掉這些欄位）。可重複執行。
- mon   ＝ ETA 到台月份（原廠訂單表 Global Retail intro date＋1 個月；只放月份，不放原廠日期）
- theme ＝ 簡報裡的命名系列／重點概念：ZERO-G、ZEN-O、RICON、喀什米爾、無壓條拉鍊
- dt    ＝ 前面補簡報的商品說明（不重複加）
"""
import json, re, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / 'data.js'
s = P.read_text(encoding='utf-8')
i, j = s.index('['), s.rindex(']') + 1
items = json.loads(s[i:j])

# ETA＝原廠訂單表 Global Retail intro date 的月份＋1（D1/D2 2027-08、D3 09、D5 10、D6 11、D7 12，各 Drop 一致）
# 只放 ETA 月份，不放原廠日期。Drop 4＝DARKNESS 新副線，另開 spot 訂單，不在本訂貨。
ETA = {'Drop 1': 'ETA 9月', 'Drop 2': 'ETA 9月', 'Drop 3': 'ETA 10月',
       'Drop 5': 'ETA 11月', 'Drop 6': 'ETA 12月', 'Drop 7': 'ETA 1月'}

FR = {  # 款號 → (theme, 說明)
    'PLWPM6312': ('ZERO-G', 'FRANCHISE 命名系列 ZERO-G：PXG 招牌輕量羽絨背心，每季升級的核心外套款'),
    'PLWPM4130': ('ZERO-G', 'ZERO-G 系列：針織混材款，深冬重點'),
    'PLFPM6106': ('ZEN-O', 'FRANCHISE 命名系列 ZEN-O（PXG MA-1）：招牌飛行外套，男女都有'),
    'PLFPW6109': ('ZEN-O', 'FRANCHISE 命名系列 ZEN-O（PXG MA-1）：招牌飛行外套，男女都有'),
    'PLFPM4117': ('RICON', 'FRANCHISE 命名系列 RICON（男）：招牌袖線設計（Sleeve line detail）'),
    'PLWPM2122': ('RICON', 'RICON 系列（男）：袖線設計，針織混材'),
}
HYBRID_VEST = {'PLWPM4131': '喀什米爾擴充：HYBRID VEST，梭織前片＋針織後片'}
CASH = re.compile(r'CASH', re.I)
CASH_SKIP = {'PLWPW4124'}  # 喀什米爾只占 4%，不算擴充系列
TAPE = re.compile(r'NO-TAPE', re.I)
TAPE_TXT = 'YKK AiryString® 無壓條拉鍊：拿掉拉鍊布帶，更輕、更柔軟好活動，外觀俐落'
CASH_TXT = '本季喀什米爾擴充系列（Cashmere Expansion）'

def add(it, line):
    line = '・' + line
    if line in (it.get('dt') or ''):
        return
    it['dt'] = line + ('\n' + it['dt'] if it.get('dt') else '')

n = {'mon': 0, 'fr': 0, 'cash': 0, 'tape': 0}
for it in items:
    if it.get('drop') in ETA:
        it['mon'] = ETA[it['drop']]; n['mon'] += 1
    st = it.get('style', '')
    txt = ' '.join([it.get('en', ''), it.get('tech', ''), it.get('fab', '')])
    if st in FR:
        it['theme'], line = FR[st]; add(it, line); n['fr'] += 1
    elif TAPE.search(it.get('en', '')):
        it['theme'] = '無壓條拉鍊'; add(it, TAPE_TXT); n['tape'] += 1
        it['dt'] = it['dt'].replace('・無壓條拉鍊\n', '')
    elif CASH.search(it.get('tech', '')) and st not in CASH_SKIP and it.get('div') == 'APP' and it.get('drop') in ('Drop 5', 'Drop 6', 'Drop 7'):
        it['theme'] = '喀什米爾'; n['cash'] += 1
        add(it, HYBRID_VEST.get(st, CASH_TXT))
    elif st in HYBRID_VEST:
        add(it, HYBRID_VEST[st])

head = s[:i]
P.write_text(head + json.dumps(items, ensure_ascii=False) + s[j:], encoding='utf-8')
print(n)
