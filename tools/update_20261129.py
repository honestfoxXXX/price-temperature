"""2026-11-29: week-47 agri + oil price cut + latest gold."""
import json, pathlib

R = pathlib.Path(__file__).resolve().parents[1]
DAY = '2026-11-29'
MOA = 'https://www.moa.gov.cn/ztzl/nybrl/rlxx/202611/t20261124_6489709.htm'
NDRC = 'https://www.ndrc.gov.cn/xwdt/xwfb/202611/t20261126_1409082_ext.html'
SGE = 'https://www.sge.com.cn/sjxx/Au99_99'
PERIOD, END = '2026-11-16—2026-11-22', '2026-11-22'

def load(p): return json.loads((R/p).read_text(encoding='utf-8'))
def save(p, x):
    t = R/p; t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(json.dumps(x, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

arch = R/'data/archive/2026-11-22'
for f in ('prices.json', 'watchlist.json', 'cpi.json'):
    if (R/'data'/f).exists() and not (arch/f).exists():
        save(str((arch/f).relative_to(R)), load('data/'+f))

FOOD = {'pork': ('猪肉', 14.77, -0.2, -17.3), 'beef': ('牛肉', 74.13, 0.4, 11.5),
        'lamb': ('羊肉', 67.90, 0.5, 8.2), 'chicken': ('白条鸡', 17.11, -0.1, -1.6),
        'egg': ('鸡蛋', 9.43, -1.0, 30.8), 'veg': ('28种蔬菜均价', 4.11, 1.2, -27.5),
        'fruit': ('6种水果均价', 6.67, 0.5, -6.2), 'fish': ('草鱼', 16.83, 0.2, None)}
REASON = {'veg': '连涨两周，黄瓜两周涨两成二', 'pork': '连跌五周后企稳',
          'egg': '连跌两周，同比仍高三成', 'beef': '逆势连涨'}

d = load('data/prices.json')
for cat in d['categories']:
    for it in cat['items']:
        if it['id'] == 'gold-spot':
            it.update(price=775.47, asOf='2026-11-27', source='上海黄金交易所 2026-11-27',
                      note='行情日期 2026-11-27，上海金早盘价；午盘 784.26，较上周反弹约1.8%。')
            continue
        if it['id'] in ('gold-jewelry', 'platinum'):
            continue
        if it['id'] in ('gas92', 'diesel'):
            it['verified'] = True
            it.update(asOf='2026-11-26', source='国家发改委 2026-11-26 调价通知', sourceUrl=NDRC,
                      mom=-0.35 if it['id'] == 'gas92' else -0.36, changeBasis='每升调价幅度',
                      period='2026-11-26',
                      reason='油价两连降，92号回到7元时代',
                      note='发改委：汽油、柴油每吨分别下调440元、425元；折合92号−0.35元/升、0号柴油−0.36元/升。'
                           '全国多数地区92号零售限价 7.7—7.8 元/升。')
            if it['id'] == 'gas92':
                it['price'] = 7.75
                it['spec'] = '全国多数地区零售限价 · 元/升'
            else:
                it['price'] = 8.0
                it['spec'] = '全国多数地区零售限价 · 元/升'
            continue
        it['verified'] = it['id'] in FOOD
        if not it['verified']:
            it['verificationNote'] = '历史录入，未在本期取得逐项可追溯证据；不作为当前报价、历史分位或购买建议。'
            continue
        name, price, mom, yoy = FOOD[it['id']]
        it.update(name=name, price=price, mom=mom, yoy=yoy, verdict='neutral', quality='官方',
                  asOf=END, source='农业农村部第47周原文（11/16—11/22）', sourceUrl=MOA,
                  changeBasis='周环比', period=PERIOD,
                  reason=REASON.get(it['id'], '已核实周度批发数据，不代表本地零售价。'),
                  note='11月23日发布，第47周全国批发周均价；元/公斤按 0.5 折为元/斤。'
                       + ('该文未给出草鱼同比，不填。' if yoy is None else '同比与上年同期比较。'))
        it.pop('priceText', None)
        it['verified'] = True

m = d['meta']
m.update(asOf=DAY, period='2026-11-29 更新',
         headline='油回到<em>7块</em>多，菜开始往回涨。',
         lede='油价两周两降，92号累计下调0.86元/升，加满一箱省约43元；同期菜价连涨两周，黄瓜两周涨22%，但28种菜里仍有17种在跌。',
         readme='核验日 2026-11-29。农产品为第47周（11/16—11/22）批发周均价；油价为 11/26 发改委调价；金价为 11/27 上金所行情；CPI 为 2026年10月。批发价不等于零售价。')
m['verifiedCount'] = 13
m['changelog'].insert(0, {'date': DAY, 'text': '更新第47周农产品（菜价连涨两周、猪肉企稳）、11/26 油价两连降、11/27 金价反弹。'})
d['sources'] = [{'name': '农业农村部：2026年第47周市场动态（11/23发布）', 'url': MOA},
                {'name': '国家发改委：2026年11月26日成品油调价', 'url': NDRC},
                {'name': '上海黄金交易所 Au99.99 行情', 'url': SGE}]
save('data/prices.json', d)

VEG = {'黄瓜': 13.7, '西葫芦': 11.6, '豆角': 6.8, '生菜': 6.3, '菜花': 6.2, '葱头': -3.0, '南瓜': 0.0}
FISH = {'花鲢鱼': -1.3, '大带鱼': -1.1, '鲫鱼': -0.7, '白鲢鱼': -0.4, '鲤鱼': -0.1,
        '大黄花鱼': 0.5, '草鱼': 0.2}
FRUIT = {'西瓜': 5.2, '巨峰葡萄': 2.7, '菠萝': -1.6, '富士苹果': -1.3, '香蕉': -0.6, '鸭梨': -0.6}
OIL = {'92号汽油': -0.35, '0号柴油': -0.36}
watch = []
def add(name, cat, mom, basis='周环比', note=None, src='农业农村部第47周', url=MOA, period=PERIOD):
    watch.append(dict(id='w47-%d' % len(watch), name=name, cat=cat, mom=mom, yoy=None,
                      changeBasis=basis, period=period,
                      note=note or '第47周批发周均价较上周变化，不是零售报价。',
                      source=src, sourceUrl=url, quality='官方', asOf=END))
for k, v in VEG.items(): add(k, 'produce', v)
for k, v in FISH.items(): add(k, 'meat', v)
for k, v in FRUIT.items(): add(k, 'produce', v)
for k, v in OIL.items():
    add(k, 'transport', v, basis='每升调价幅度',
        note='发改委调价通知，2026-11-26 24时起执行；不是批发周均价。',
        src='国家发改委 11/26 调价', url=NDRC, period='2026-11-26')
save('data/watchlist.json', {'meta': {'period': '第47周批发 + 11/26 油价', 'verifiedAt': DAY,
                                      'note': '不同统计期不可直接排名为同一周涨跌幅。'}, 'items': watch})
save('data/verification-%s.json' % DAY, {
    'verifiedAt': DAY, 'sources': [MOA, NDRC, SGE],
    'weeklyPeriod': PERIOD, 'weeklyPublishedAt': '2026-11-23',
    'index200': {'value': 111.79, 'wow': 0.70, 'yoy': -16.42},
    'oil': {'gasolinePerTon': -440, 'dieselPerTon': -425, 'gas92PerLiter': -0.35,
            'twoWeekPerLiter': -0.86, 'fullTankSaving': 43},
    'gold': {'spot': 775.47, 'prev': 761.81, 'asOf': '2026-11-27'},
    'verifiedPriceItems': list(FOOD) + ['gas92', 'diesel'], 'pendingLegacyItems': 60})
print('updated: week-47 + oil + gold; verified ->', 11 + 2)
