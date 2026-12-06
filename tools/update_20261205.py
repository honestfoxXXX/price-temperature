"""2026-12-05: week-48 agri + 12/04 gold; oil and CPI unchanged."""
import json, pathlib

R = pathlib.Path(__file__).resolve().parents[1]
DAY = '2026-12-05'
MOA = 'http://zdscxx.moa.gov.cn:8080/nyb/pc/messageView.jsp?id=84295'
NDRC = 'https://www.ndrc.gov.cn/xwdt/xwfb/202611/t20261126_1409082_ext.html'
SGE = 'https://www.sge.com.cn/sjxx/Au99_99'
NBS = 'https://www.stats.gov.cn/xxgk/sjfb/zxfb2020/202611/t20261109_1965795.html'
PERIOD, END = '2026-11-23—2026-11-29', '2026-11-29'


def load(p): return json.loads((R / p).read_text(encoding='utf-8'))
def save(p, x):
    t = R / p
    t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(json.dumps(x, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


arch = R / 'data/archive/2026-11-29'
for f in ('prices.json', 'watchlist.json', 'cpi.json'):
    if (R / 'data' / f).exists() and not (arch / f).exists():
        save(str((arch / f).relative_to(R)), load('data/' + f))

FOOD = {
    'pork': ('猪肉', 15.06, 2.0, -15.5),
    'beef': ('牛肉', 74.51, 0.5, 12.4),
    'lamb': ('羊肉', 68.00, 0.1, 8.3),
    'chicken': ('白条鸡', 17.09, -0.1, -2.2),
    'egg': ('鸡蛋', 9.26, -1.8, 27.4),
    'veg': ('28种蔬菜均价', 4.20, 2.2, -27.1),
    'fruit': ('6种水果均价', 6.72, 0.7, -7.8),
    'fish': ('草鱼', 16.74, -0.5, None),
}
REASON = {
    'veg': '连涨三周，本周涨幅扩大到2.2%',
    'pork': '止跌反弹2.0%，结束五周连跌',
    'egg': '连跌两周，同比仍高三成',
    'beef': '延续上涨',
    'lamb': '小幅上涨',
    'chicken': '基本持平',
    'fruit': '均价小幅上涨',
    'fish': '草鱼周跌0.5%',
}

d = load('data/prices.json')
for cat in d['categories']:
    for it in cat['items']:
        if it['id'] == 'gold-spot':
            it.update(
                price=798.57, spec='上金所 Au99.99 · 早盘', unit='元/克',
                mom=None, yoy=None, pct5=0, verdict='neutral', quality='官方',
                asOf='2026-12-04', period='2026-12-04', changeBasis='克价',
                source='上海黄金交易所 2026-12-04', sourceUrl=SGE, verified=True,
                reason='原料金周涨约3%，但日内波动明显',
                note='12月4日上海金早盘798.57元/克，午盘回落至781.49元/克；较早盘口径较11月27日的775.47元/克涨约3.0%。原料金不等于金饰零售价。',
            )
            it.pop('verificationNote', None)
            continue
        if it['id'] in ('gold-jewelry', 'platinum'):
            it['verified'] = False
            it['verificationNote'] = '本期品牌零售报价来源互相冲突，未取得统一可追溯口径；暂不展示旧报价和购买建议。'
            continue
        if it['id'] in ('gas92', 'diesel'):
            it.update(
                verified=True, mom=None, yoy=None, pct5=0, verdict='must',
                asOf='2026-11-26', period='2026-11-26', changeBasis='每升调价幅度',
                source='国家发改委 2026-11-26 调价通知', sourceUrl=NDRC,
                reason='本期无新调价，仍执行11月26日价格',
                note='11月26日24时起汽油、柴油每吨分别下调440元、425元；折合92号−0.35元/升、0号柴油−0.36元/升。本期未新增调价，不把旧幅度写成本周变化。',
            )
            it.pop('verificationNote', None)
            continue
        it['verified'] = it['id'] in FOOD
        if not it['verified']:
            it['verificationNote'] = '历史录入，未在本期取得逐项可追溯证据；不作为当前报价、历史分位或购买建议。'
            continue
        name, price, mom, yoy = FOOD[it['id']]
        it.update(
            name=name, price=price, mom=mom, yoy=yoy, verdict='neutral', quality='官方',
            asOf=END, source='农业农村部第48周原文（11/23—11/29）', sourceUrl=MOA,
            changeBasis='周环比', period=PERIOD, verified=True,
            reason=REASON[it['id']],
            note='11月30日发布，第48周全国批发周均价；元/公斤按0.5折为元/斤。'
                 + ('该文未给出草鱼同比，不填。' if yoy is None else '同比与上年同期比较。'),
        )
        it.pop('priceText', None)
        it.pop('verificationNote', None)

m = d['meta']
m.update(
    asOf=DAY, period='2026-12-05 更新',
    headline='菜价<em>三连涨</em>，猪肉止跌；金价盘中回落。',
    lede='第48周28种蔬菜批发均价涨2.2%，连涨三周；猪肉涨2.0%，结束五周连跌。上金所原料金早盘较上周涨约3%，午盘回落至781.49元/克。油价本期无新调整，仍执行11月26日价格。',
    summary='第48周农产品批发价格200指数113.00，比前一周升1.21点。蔬菜均价涨2.2%，猪肉止跌反弹2.0%，鸡蛋跌1.8%。12月4日原料金早盘798.57元/克，午盘回落至781.49元/克；较早盘口径较11月27日涨约3.0%，但日内波动明显。',
    readme='核验日2026-12-05。农产品为第48周（11/23—11/29）批发周均价；金价为12/4上金所早盘价；油价仍执行11/26发改委调价；CPI为2026年10月，11月数据12月9日发布。批发价不等于零售价。',
    auditNote='口径提醒：农产品为全国批发周均价，不等于本地零售价；原料金不等于金饰零售价。本期品牌金饰与铂金零售报价来源冲突，暂不展示旧价和购买建议。',
    verifiedCount=11,
)
m['action'] = {
    'buy': [
        {'id': 'egg', 'note': '周跌1.8% · 同比仍涨27.4%'},
        {'id': 'fish', 'note': '草鱼周跌0.5% · 批发'},
        {'id': 'chicken', 'note': '白条鸡周跌0.1%'},
        {'id': 'fruit', 'note': '6种水果均价周涨0.7%'},
    ],
    'wait': [
        {'id': 'veg', 'note': '连涨三周 · 本周+2.2%'},
        {'id': 'pork', 'note': '止跌反弹 +2.0%'},
        {'id': 'beef', 'note': '周涨0.5%'},
        {'id': 'lamb', 'note': '周涨0.1%'},
    ],
    'must': [
        {'id': 'gold-spot', 'note': '早盘周涨3% · 午盘回落'},
        {'id': 'gas92', 'note': '11/26调价 · 本期未变'},
        {'id': 'diesel', 'note': '11/26调价 · 本期未变'},
        {'id': 'gold-jewelry', 'note': '零售报价不统一 · 暂缓'},
    ],
}
m['changelog'].insert(0, {
    'date': DAY,
    'text': '更新第48周农产品：菜价三连涨、猪肉止跌反弹、鸡蛋连跌；更新12/4原料金早盘冲高、午盘回落。油价与CPI沿用最新已发布口径，零售金饰因报价冲突暂缓展示。',
})
d['sources'] = [
    {'name': '农业农村部：2026年第48周市场动态（11/30发布）', 'url': MOA},
    {'name': '上海黄金交易所 Au99.99 行情（12/4）', 'url': SGE},
    {'name': '国家发改委：2026年11月26日成品油调价', 'url': NDRC},
    {'name': '国家统计局：2026年10月份CPI', 'url': NBS},
]
save('data/prices.json', d)

VEG = {'油菜': 9.0, '黄瓜': 8.4, '豆角': 8.4, '西葫芦': 8.3, '生菜': 7.4, '韭菜': 7.1, '茄子': 5.0,
       '土豆': 0.0, '生姜': -1.6, '大白菜': -1.6, '平菇': -1.5, '白萝卜': -1.3, '冬瓜': -1.2, '大葱': -1.0}
FISH = {'花鲢鱼': 0.8, '大带鱼': 0.5, '鲤鱼': -1.5, '大黄花鱼': -1.2, '鲫鱼': -1.0, '白鲢鱼': -0.7, '草鱼': -0.5}
FRUIT = {'西瓜': 9.1, '巨峰葡萄': 1.5, '菠萝': -1.6, '富士苹果': -0.9, '鸭梨': -0.8, '香蕉': -0.6}
watch = []
def add(name, cat, mom, note, src='农业农村部第48周', url=MOA, period=PERIOD, basis='周环比', as_of=END):
    watch.append(dict(id='w48-%d' % len(watch), name=name, cat=cat, mom=mom, yoy=None,
                      changeBasis=basis, period=period, note=note, source=src,
                      sourceUrl=url, quality='官方', asOf=as_of))
for k, v in VEG.items():
    add(k, 'produce', v, '第48周批发周均价较上周变化，不是零售报价。')
for k, v in FISH.items():
    add(k, 'meat', v, '第48周批发周均价较上周变化，不是零售报价。')
for k, v in FRUIT.items():
    add(k, 'produce', v, '第48周批发周均价较上周变化，不是零售报价。')
add('原料金', 'gold', 3.0, '同口径早盘价比较：12/4为798.57，11/27为775.47；午盘已回落至781.49。',
    src='上海黄金交易所', url=SGE, period='2026-12-04', basis='较11/27早盘', as_of='2026-12-04')
save('data/watchlist.json', {
    'meta': {'period': '第48周批发 + 12/4 金价', 'verifiedAt': DAY,
             'note': '不同统计期不可直接排名为同一周涨跌幅。'},
    'items': watch,
})

cpi = load('data/cpi.json')
cpi['meta']['verifiedAt'] = DAY
cpi['meta']['note'] = '10月CPI同比+0.7%、环比持平；11月数据12月9日发布，本期沿用10月。仅列本表选取分项，非穷尽。'
save('data/cpi.json', cpi)

save('data/verification-%s.json' % DAY, {
    'verifiedAt': DAY,
    'sources': [MOA, SGE, NDRC, NBS],
    'weeklyPeriod': PERIOD,
    'weeklyPublishedAt': '2026-11-30',
    'index200': {'value': 113.00, 'wow': 1.21, 'yoy': -16.30},
    'food': {k: {'name': v[0], 'price': v[1], 'mom': v[2], 'yoy': v[3]} for k, v in FOOD.items()},
    'gold': {'early': 798.57, 'midday': 781.49, 'prevEarly': 775.47, 'weeklyPct': 3.0, 'asOf': '2026-12-04'},
    'oil': {'unchangedThisWeek': True, 'lastAdjustment': '2026-11-26', 'gas92PerLiter': -0.35, 'dieselPerLiter': -0.36},
    'cpi': {'period': '2026-10', 'nextRelease': '2026-12-09'},
    'verifiedPriceItems': list(FOOD) + ['gas92', 'diesel', 'gold-spot'],
    'pendingLegacyItems': 62,
    'excludedRetailGold': '品牌金饰与铂金零售报价来源冲突，本期不展示旧价。',
})
print('updated: week-48 + 12/04 gold; verified -> 11; watch ->', len(watch))
