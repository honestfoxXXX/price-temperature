"""2026-11-22: week-46 agri data + refreshed gold quotes."""
import json, pathlib

R = pathlib.Path(__file__).resolve().parents[1]
DAY = '2026-11-22'
MOA = 'https://www.moa.gov.cn/ztzl/nybrl/rlxx/202611/t20261116_6489476.htm'
SGE = 'https://www.sge.com.cn/sjxx/Au99_99'
GOLD = 'https://m.cls.cn/detail/2539782'
PERIOD, END = '2026-11-09—2026-11-15', '2026-11-15'

def load(p): return json.loads((R/p).read_text(encoding='utf-8'))
def save(p, x):
    t = R/p; t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(json.dumps(x, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

arch = R/'data/archive/2026-11-15'
for f in ('prices.json', 'watchlist.json', 'cpi.json'):
    if (R/'data'/f).exists() and not (arch/f).exists():
        save(str((arch/f).relative_to(R)), load('data/'+f))

FOOD = {'pork': ('猪肉', 14.80, -1.4, -17.7), 'beef': ('牛肉', 73.85, 0.5, 11.1),
        'lamb': ('羊肉', 67.56, 0.0, 7.9), 'chicken': ('白条鸡', 17.12, -0.5, -2.5),
        'egg': ('鸡蛋', 9.53, 0.3, 30.0), 'veg': ('28种蔬菜均价', 4.06, 0.7, -29.1),
        'fruit': ('6种水果均价', 6.64, 0.0, -6.7), 'fish': ('草鱼', 16.80, 0.2, None)}
REASON = {'pork': '连跌五周，7.4元一斤', 'egg': '连续两周小涨，同比仍高三成',
          'veg': '连跌之后首次转涨', 'beef': '逆势连涨'}

d = load('data/prices.json')
for cat in d['categories']:
    for it in cat['items']:
        if it['id'] == 'gold-spot':
            it.update(price=761.81, asOf='2026-11-20', source='上海黄金交易所 2026-11-20',
                      note='行情日期 2026-11-20，上海金早盘价；午盘 765.76。')
            continue
        if it['id'] == 'gold-jewelry':
            it.update(price=1080, unit='元/克', asOf='2026-11-20',
                      source='财联社 2026-11-20 品牌足金报价', sourceUrl=GOLD,
                      reason='主流品牌跌破1100，年内最多跌642元/克',
                      note='老庙 1080、周大福 1088、周生生 1089、老凤祥 1090；均为足金零售价，含工费与品牌溢价。')
            continue
        if it['id'] == 'platinum':
            continue
        it['verified'] = it['id'] in FOOD
        if not it['verified']:
            it['verificationNote'] = '历史录入，未在本期取得逐项可追溯证据；不作为当前报价、历史分位或购买建议。'
            continue
        name, price, mom, yoy = FOOD[it['id']]
        it.update(name=name, price=price, mom=mom, yoy=yoy, verdict='neutral', quality='官方',
                  asOf=END, source='农业农村部第46周原文（11/9—11/15）', sourceUrl=MOA,
                  changeBasis='周环比', period=PERIOD,
                  reason=REASON.get(it['id'], '已核实周度批发数据，不代表本地零售价。'),
                  note='11月16日发布，第46周全国批发周均价；元/公斤按 0.5 折为元/斤。'
                       + ('该文未给出草鱼同比，不填。' if yoy is None else '同比与上年同期比较。'))
        it.pop('priceText', None)
        it['verified'] = True

m = d['meta']
m.update(asOf=DAY, period='2026-11-22 更新',
         headline='金饰跌破<em>1100</em>，原料金只剩762。',
         lede='品牌足金零售 1080—1090 元/克，年内最多跌 642 元；同期上金所原料金 762 元/克，一克差 326 元。菜价连跌后首次转涨，猪肉连跌五周。',
         readme='核验日 2026-11-22。农产品为第46周（11/9—11/15）批发周均价；金饰为 11/20 品牌零售报价，原料金为同日上金所行情；CPI 为 2026年10月。批发价不等于零售价，金饰含工费。')
m['verifiedCount'] = 11
m['changelog'].insert(0, {'date': DAY, 'text': '更新第46周农产品（菜价转涨、猪肉五连跌）与 11/20 金价：品牌金饰跌破1100，原料金762。'})
d['sources'] = [{'name': '农业农村部：2026年第46周市场动态（11/16发布）', 'url': MOA},
                {'name': '财联社：11月20日品牌金饰报价跌破1100', 'url': GOLD},
                {'name': '上海黄金交易所 Au99.99 行情', 'url': SGE}]
save('data/prices.json', d)

VEG = {'黄瓜': 7.7, '油菜': 6.1, '大葱': 0.0, '白萝卜': -2.5, '大白菜': -2.3, '平菇': -2.1}
FISH = {'花鲢鱼': 2.2, '白鲢鱼': 1.2, '大带鱼': 0.7, '草鱼': 0.2, '鲤鱼': 0.0,
        '鲫鱼': -0.7, '大黄花鱼': -0.4}
FRUIT = {'巨峰葡萄': 2.0, '西瓜': 1.5, '香蕉': 0.6, '鸭梨': -1.9, '菠萝': -1.3, '富士苹果': -0.9}
watch = []
def add(name, cat, mom):
    watch.append(dict(id='w46-%d' % len(watch), name=name, cat=cat, mom=mom, yoy=None,
                      changeBasis='周环比', period=PERIOD,
                      note='第46周批发周均价较上周变化，不是零售报价。',
                      source='农业农村部第46周', sourceUrl=MOA, quality='官方', asOf=END))
for k, v in VEG.items(): add(k, 'produce', v)
for k, v in FISH.items(): add(k, 'meat', v)
for k, v in FRUIT.items(): add(k, 'produce', v)
save('data/watchlist.json', {'meta': {'period': '第46周批发数据', 'verifiedAt': DAY,
                                      'note': '不同统计期不可直接排名为同一周涨跌幅。'}, 'items': watch})
save('data/verification-%s.json' % DAY, {
    'verifiedAt': DAY, 'sources': [MOA, GOLD, SGE],
    'weeklyPeriod': PERIOD, 'weeklyPublishedAt': '2026-11-16',
    'index200': {'value': 111.09, 'wow': -0.06, 'yoy': -17.21},
    'gold': {'spot': 761.81, 'brandJewelry': [1080, 1088, 1089, 1090], 'gapPerGram': 326,
             'yearHigh': 1708},
    'verifiedPriceItems': list(FOOD), 'pendingLegacyItems': 62})
print('updated: week-46 agri + gold 11/20')
