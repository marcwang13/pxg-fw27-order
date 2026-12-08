/* PXG FW27 季節商品資訊（來源：原廠展示間 ZONE 1–5 說明頁、FW27 Partner order management list 的 Drop／品項資料）
   只放商品本身的資訊（配色、材質、版型、搭配）。不放價格、銷售目標、款數、折扣、內部時程。
   season＝右上「季節商品資訊」面板。sx＝series/ 展示間照片；pick＝'分頁|' 自動帶該 Drop 有圖的商品。 */
window.PXG_STORY = {
  season: {
    title: 'FW27 季節商品資訊',
    lead: 'FW27 分六波，從夏末輕薄款一路接到冬季保暖款。前三波是 Pre-Fall 和 Black Denim，白、灰、黑為主，用網眼、泡泡紗、丹寧感布料做出表面變化；後三波是本季主題 Cymatics Precision，從秋季喀什米爾、無壓條外套，到初冬防風混材、深冬羽絨與保暖套裝。',
    sections: [
      {
        h: '六波 Drop',
        table: {
          head: ['Drop', '主題', '重點'],
          rows: [
            ['Drop 1', 'Pre-Fall（Mesh Mix）', '白灰配色、紅色滾邊；女網眼上衣＋裙套裝，男泡泡紗外套＋短褲套裝'],
            ['Drop 2', 'Black Denim（Denim Texture）', '黑白為主，丹寧感布料；男霧粉、女淡粉點色'],
            ['Drop 3', 'Black Denim（Layered）', '換季疊穿：長袖 POLO、底層衣、針織背心、假兩件毛衣'],
            ['Drop 5', 'Cymatics Precision（Fall Active）', '喀什米爾、假兩件、寬褲、無壓條外套，深紅是本季重點色'],
            ['Drop 6', 'Cymatics Precision（Early Winter）', '薄鋪棉混材、防風針織、刷毛保暖，冬季帽款與耳罩'],
            ['Drop 7', 'Cymatics Precision（Winter Core）', '羽絨外套與背心、針織混材羽絨、貼合保暖長褲']
          ]
        }
      },
      {
        h: '各波系列',
        cards: [
          { t: 'Drop 1｜Pre-Fall（Mesh Mix）', sx: ['z1'], b: [
            '白與灰為底，滾邊和 LOGO 用紅色點綴，男女裝放在一起看很一致。',
            '女裝主推網眼上衣配裙子的套裝，天熱打球也透氣。',
            '男裝是泡泡紗防風外套＋短褲套裝，泡泡紗的凹凸紋理讓白、灰色更有層次，夏末好穿。'
          ]},
          { t: 'Drop 2｜Black Denim（Denim Texture）', sx: ['z2'], b: [
            '黑白為主，在 PXG 招牌黑上用丹寧感布料，光靠布面紋理就讓黑色有新鮮感。',
            '男裝加入霧粉、女裝用淡粉，跟黑白放在一起也不突兀。',
            '女裝有針織和梭織兩種套裝，上下身布料與顏色接得起來，整套穿最完整。'
          ]},
          { t: 'Drop 3｜Black Denim（Layered）', pick: ['D3 BLACK DENIM LAYERED|'], b: [
            '延續 Black Denim 的黑白灰，重點是換季疊穿。',
            '男裝：經典長袖 POLO、長袖底層衣、圓領毛衣、假兩件翻領毛衣、雙色錐形長褲。',
            '女裝：經典防風外套、紋理背心、拉鍊針織背心、百褶裙與 A 字裙、寬版長褲。'
          ]},
          { t: 'Drop 5｜Cymatics Precision（Fall Active）', sx: ['z3'], b: [
            '本季主題 Cymatics Precision：把看不見的振動，用布料質感、織紋、光澤和多種染色表現出來。',
            '男女都有喀什米爾單品，搭假兩件細節和寬褲，高爾夫穿搭更現代。',
            '無壓條外套（No-Tape Outerwear）用特殊車縫取代壓條，輕、軟、好活動，是本季代表單品。',
            '深紅是本季重點色，放在黑灰之間把整組串起來。'
          ]},
          { t: 'Drop 6｜Cymatics Precision（Early Winter）', sx: ['z4'], b: [
            '給初冬下場用：以薄鋪棉混材和防風單品為主，天冷時好疊穿。',
            '刷毛單品加強保暖；長褲用有紋理的布料，簡單搭配也有層次。',
            '冬季帽款這一波開始：毛帽、毛球護耳帽、護耳漁夫帽、耳罩、防風脖圍。'
          ]},
          { t: 'Drop 7｜Cymatics Precision（Winter Core）', sx: ['z5'], b: [
            '深冬打球需要的保暖和活動性：多款針織混材和保暖單品，冷天保住體溫，揮桿不卡。',
            '女裝主推冬季套裝，整套穿完整，分開單穿也好搭。',
            '羽絨：D.O. 中量／厚磅、ZEROG 輕量背心、縮褶厚磅、毛領針織混材等。'
          ]}
        ]
      },
      {
        h: '配件',
        cards: [
          { t: '球袋與包款', pick: ['D2 BLACK DENIM|球袋', 'D1 PRE-FALL|包款'], b: [
            '腳架球袋三款：8.5 吋 HYBRID、8.0 吋 LITE、女款 8.0 吋輕量。',
            '波士頓衣物袋兩款（雙材質、都會機能），COMFY 托特包、收納包、女款腰包與水桶包。'
          ]},
          { t: '帽款與襪子', pick: ['D6 EARLY WINTER|毛帽', 'D1 PRE-FALL|球帽'], b: [
            '夏末到秋季：Core Fit 球帽、軟頂球帽、遮陽帽、漁夫帽。',
            '入冬：燈芯絨、刷舊 LOGO、毛帽、護耳帽款，以及耳罩、脖圍。',
            '襪子從短襪到及膝襪，女款有條紋、緞帶、撞色和羊毛紗冬季款。'
          ]}
        ]
      }
    ],
    foot: '內容整理自原廠展示間說明頁與訂單表，只放商品資訊。ZONE 照片為展示間實拍，僅供陳列與搭配參考。'
  }
};
