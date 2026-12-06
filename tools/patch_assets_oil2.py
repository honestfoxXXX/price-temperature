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
        textblock(img,'国际豆油',y,84)
        textblock(img,'+19.2%',y+130,118,color=RED)
        textblock(img,'国内食用油',y+320,72,color=GREEN)
        textblock(img,'−1.1%',y+410,104,color=GREEN)
        textblock(img,'比去年还便宜',y+540,48,color=MUTED)
        textblock(img,'不用提前囤，按平时买',h-130,30,False,MUTED)
        img.convert('RGB').save(OUT/('封面-视频号-'+tag+'.png'))
    cover=Image.new('RGB',(1350,575),'#fff4ea');d=ImageDraw.Draw(cover)
    ico=Image.open(R/'assets/logo-icon-128.png').convert('RGBA').resize((68,68));cover.paste(ico,(100,55),ico)
    d.text((190,65),'今天贵不贵',font=font(34,True),fill=INK)
    d.text((100,200),t,font=fit(t,62,1150),fill=INK)
    d.text((100,320),'国际豆油 +19.2%',font=font(36,True),fill=RED)
    d.text((100,390),'国内食用油 −1.1%（比去年）',font=font(34,True),fill=GREEN)
    d.text((100,500),'来源：农业农村部 · 国家统计局',font=font(24),fill=MUTED)
    cover.save(OUT/'封面-公众号.png')

    article = (
        '# 国际豆油涨两成，国内食用油反而更便宜｜今天贵不贵\\n\\n'
        '国际粮油报价在涨，国内超市的米面油没跟着动。\\n\\n'
        '【在公众号编辑器中插入本期视频号视频】\\n\\n'
        '## 国际：一年涨了多少\\n\\n'
        '农业农村部第48周数据：\\n\\n'
        '- 泰国米 5%破碎 **+37.2%**、100%B级 **+33.5%**（曼谷离岸价，同比）\\n'
        '- 国际豆油 **+19.2%**（芝加哥期货，同比）\\n'
        '- 国际小麦 **+11.9%**\\n\\n'
        '## 国内：比去年还低\\n\\n'
        '国家统计局 10月CPI 分项**同比**：\\n\\n'
        '- 食用油 **−1.1%**\\n'
        '- 粮食 **−0.5%**\\n\\n'
        '**这里要说清楚**：同比是“比去年便宜”，但**环比其实是微涨的**——食用油 +0.3%、粮食 +0.1%。'
        '所以准确的说法是“比去年还低”，不是“还在跌”。\\n\\n'
        '今年前十个月，粮食累计 **−0.4%**。\\n\\n'
        '## 怎么办\\n\\n'
        '**不用因为国际新闻提前囤，按平时买就行。**\\n\\n'
        '食用油有保质期，囤多了吃不完会氧化，反而浪费。'
        '而且国际报价是国内贸易和期货价，国内零售看的是国内供需、储备和政策，两者不是一根管子直通。\\n\\n'
        '【在这里上传本期「长图.jpg」】\\n\\n'
        '完整数据：\\nhttps://honestfoxXXX.github.io/price-temperature/\\n\\n'
        '**口径说明**：国际为离岸价/期货价**同比**，国内为 CPI 分项**同比**，统计对象不同，不能相减；'
        '文中凡出现“比去年”，均指同比，不代表最近一个月在跌。\\n\\n'
        '**这不是预测**：国内粮油后面会不会涨，我不知道。文中只讲已经发生的变化。\\n\\n'
        '每周日更新。什么该买，什么该等。\\n'
    )
    (OUT/'公众号文章.md').write_text(article,encoding='utf-8')

    notes = (
        '# 本期发布说明 · '+t+'\\n\\n'
        '1. 先发布视频号，再在公众号编辑器插入对应视频。\\n'
        '2. 视频号封面用3x4版，公众号封面用横版。\\n'
        '3. 公众号正文：导语 → 视频 → 国际 → 国内 → 怎么办 → 长图 → 地址 → 口径。\\n'
        '4. 网站“阅读原文”填 https://honestfoxXXX.github.io/price-temperature/ 。\\n'
        '5. 按发布平台实际选项声明AI复刻配音/AI配乐；不承诺标注对推荐量的影响。\\n'
        '6. 全文“比去年”均为同比；环比数据已在正文里单列，避免误读成“还在跌”。\\n'
        '7. 未操作视频号/公众号账号，尚未替用户发布。\\n\\n'
        '## 视频号短标题\\n国际豆油涨，国内油更便宜\\n\\n'
        '## 视频号描述\\n'
        '国际豆油一年涨19.2%，泰国米涨37.2%，但国内食用油同比 −1.1%、粮食 −0.5%，都比去年便宜。\\n'
        '油有保质期，不用因为新闻提前囤。\\n'
        '数据：农业农村部第48周、国家统计局10月CPI。\\n'
        '#食用油 #粮价 #生活成本\\n'
    )
    (OUT/'发布说明.md').write_text(notes,encoding='utf-8')
    print('Covers and simple article ready')


"""
s = s[:start] + new + s[end:]
p.write_text(s, encoding='utf-8')
print('assets() rewritten for edible-oil lead')
