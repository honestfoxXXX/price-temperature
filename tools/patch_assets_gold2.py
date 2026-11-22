import pathlib

p = pathlib.Path('tools/weekly_release.py')
s = p.read_text(encoding='utf-8')
start = s.index('def assets():')
end = s.index("if __name__=='__main__':")

new = """def assets():
    t=E['title']
    for h,tag in [(1440,'3x4'),(1920,'9x16')]:
        img=base().crop((0,0,W,h));d=ImageDraw.Draw(img)
        y=390 if h==1440 else 600
        textblock(img,'金饰跌破',y,92)
        textblock(img,'1100',y+150,110,color=GREEN)
        textblock(img,'年内最多跌 642 元/克',y+330,46,color=MUTED)
        textblock(img,'原料金 762 元',y+420,52,color=INK)
        textblock(img,'品牌店 1088 元',y+508,52,color=RED)
        textblock(img,'一克差 326',h-130,30,False,MUTED)
        img.convert('RGB').save(OUT/('封面-视频号-'+tag+'.png'))
    cover=Image.new('RGB',(1350,575),'#fff4ea');d=ImageDraw.Draw(cover)
    ico=Image.open(R/'assets/logo-icon-128.png').convert('RGBA').resize((68,68));cover.paste(ico,(100,55),ico)
    d.text((190,65),'今天贵不贵',font=font(34,True),fill=INK)
    d.text((100,200),t,font=fit(t,70,1150),fill=INK)
    d.text((100,330),'原料金 762 元　品牌金饰 1088 元',font=font(38,True),fill=INK)
    d.text((100,410),'一克差 326，30克手镯差近一万',font=font(34,True),fill=RED)
    d.text((100,500),'来源：上海黄金交易所 · 财联社',font=font(24),fill=MUTED)
    cover.save(OUT/'封面-公众号.png')

    article = (
        '# 金饰跌破1100，但先问一句怎么算｜今天贵不贵\\n\\n'
        '主流品牌足金零售已经跌到 **1080—1090 元/克**，年内最多跌掉 642 元。\\n\\n'
        '【在公众号编辑器中插入本期视频号视频】\\n\\n'
        '## 一克金，两个价\\n\\n'
        '- **原料金 762 元/克**（上海黄金交易所）\\n'
        '- **品牌金饰 1088 元/克**（周大福足金零售）\\n\\n'
        '中间差 **326 元/克**。这只金子本身值 762，多出来的部分是工费和品牌溢价。\\n\\n'
        '一只 30 克的手镯，这个差价接近 **一万元**。\\n\\n'
        '## 现在各家的价\\n\\n'
        '- 老庙 1080 元/克（较年内高点跌 642 元）\\n'
        '- 周大福 1088 元/克（跌 618 元）\\n'
        '- 周生生 1089 元/克（跌 619 元）\\n'
        '- 老凤祥 1090 元/克（跌 623 元）\\n\\n'
        '价格已经连跌九个交易日，主流品牌较年内高点回撤都超过三成。\\n\\n'
        '## 买之前问一句\\n\\n'
        '**“按克算，还是一口价？”**\\n\\n'
        '按克计价，你能算出每克多少钱；一口价商品不标克重，折算下来常常比按克贵不少。'
        '同样预算下，先问清这一句，再决定买哪件。\\n\\n'
        '【在这里上传本期「长图.jpg」】\\n\\n'
        '完整数据：\\nhttps://honestfoxXXX.github.io/price-temperature/\\n\\n'
        '**口径说明**：品牌金饰为足金零售报价，含工费与品牌溢价；原料金为上海黄金交易所 Au99.99 行情，'
        '不含任何加工费用。两者不能直接相减当作“商家赚多少”。\\n\\n'
        '**不做预测**：金价还会不会跌，我不知道。文中只讲已经发生的价格变化。\\n\\n'
        '每周日更新。什么该买，什么该等。\\n'
    )
    (OUT/'公众号文章.md').write_text(article,encoding='utf-8')

    notes = (
        '# 本期发布说明 · '+t+'\\n\\n'
        '1. 先发布视频号，再在公众号编辑器插入对应视频。\\n'
        '2. 视频号封面用3x4版，公众号封面用横版。\\n'
        '3. 公众号正文：导语 → 视频 → 两个价 → 各家报价 → 买之前问一句 → 长图 → 地址 → 口径。\\n'
        '4. 网站“阅读原文”填 https://honestfoxXXX.github.io/price-temperature/ 。\\n'
        '5. 按发布平台实际选项声明AI复刻配音/AI配乐；不承诺标注对推荐量的影响。\\n'
        '6. 品牌金饰含工费，原料金不含，两者不能直接相减。\\n'
        '7. 未操作视频号/公众号账号，尚未替用户发布。\\n\\n'
        '## 视频号短标题\\n金饰跌破1100\\n\\n'
        '## 视频号描述\\n'
        '主流品牌足金跌破1100元/克，年内最多跌642元。\\n'
        '但原料金已经到762，品牌店1088——一克差326，30克手镯差近一万。\\n'
        '买之前问一句：按克算，还是一口价。\\n'
        '数据：上海黄金交易所、财联社品牌报价。\\n'
        '#金价 #黄金 #买什么划算 #生活成本\\n'
    )
    (OUT/'发布说明.md').write_text(notes,encoding='utf-8')
    print('Covers and simple article ready')


"""
s = s[:start] + new + s[end:]
p.write_text(s, encoding='utf-8')
print('assets() rewritten for gold drop')
