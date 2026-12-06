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
        textblock(img,'国际米价',y,88)
        textblock(img,'+37%',y+140,118,color=RED)
        textblock(img,'国内米面油',y+330,72,color=GREEN)
        textblock(img,'粮 食 −0.5%　食用油 −1.1%',y+430,44,color=GREEN)
        textblock(img,'按平时买，不用囤',y+530,50)
        textblock(img,'国际涨，国内没跟',h-130,30,False,MUTED)
        img.convert('RGB').save(OUT/('封面-视频号-'+tag+'.png'))
    cover=Image.new('RGB',(1350,575),'#fff4ea');d=ImageDraw.Draw(cover)
    ico=Image.open(R/'assets/logo-icon-128.png').convert('RGBA').resize((68,68));cover.paste(ico,(100,55),ico)
    d.text((190,65),'今天贵不贵',font=font(34,True),fill=INK)
    d.text((100,200),t,font=fit(t,66,1150),fill=INK)
    d.text((100,320),'泰国米 +37.2%　国际豆油 +19.2%',font=font(34,True),fill=RED)
    d.text((100,395),'国内粮食 −0.5%　食用油 −1.1%',font=font(34,True),fill=GREEN)
    d.text((100,500),'来源：农业农村部 · 国家统计局',font=font(24),fill=MUTED)
    cover.save(OUT/'封面-公众号.png')

    article = (
        '# 国际粮价涨三成七，国内米面油还在跌｜今天贵不贵\\n\\n'
        '新闻里天天说国际粮价大涨，但超市的米面油并没有跟着涨。\\n\\n'
        '【在公众号编辑器中插入本期视频号视频】\\n\\n'
        '## 国际：一年涨了多少\\n\\n'
        '农业农村部第48周数据，曼谷离岸价同比：\\n\\n'
        '- 泰国米 5%破碎 **+37.2%**\\n'
        '- 泰国米 100%B级 **+33.5%**\\n'
        '- 国际豆油 **+19.2%**\\n'
        '- 国际小麦 **+11.9%**\\n\\n'
        '## 国内：反而在跌\\n\\n'
        '国家统计局 10月CPI 分项同比：\\n\\n'
        '- 粮食 **−0.5%**\\n'
        '- 食用油 **−1.1%**\\n\\n'
        '而且不是这一个月的事——今年前十个月，国内粮食价格累计 **−0.4%**。\\n\\n'
        '## 所以怎么办\\n\\n'
        '**按平时买，不用囤。**\\n\\n'
        '国际报价是离岸价、期货价，国内零售价看的是国内供需、储备和政策，'
        '两者不是一根管子直通。看到"国际米价暴涨"的标题，不必把它当成超市要涨价的预告。\\n\\n'
        '【在这里上传本期「长图.jpg」】\\n\\n'
        '完整数据：\\nhttps://honestfoxXXX.github.io/price-temperature/\\n\\n'
        '**口径说明**：国际为泰国曼谷离岸周均价与芝加哥期货的**同比**；国内为 CPI 粮食、食用油分项的**同比**。'
        '两者统计对象不同——一个是国际贸易报价，一个是国内居民消费价格，不能直接相减。\\n\\n'
        '**这不是预测**：国内粮价后面会不会涨，我不知道。文中只讲已经发生的变化。\\n\\n'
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
        '6. 国际报价与国内CPI分项口径不同，文中已分开标注。\\n'
        '7. 未操作视频号/公众号账号，尚未替用户发布。\\n\\n'
        '## 视频号短标题\\n国际米价涨，国内没跟\\n\\n'
        '## 视频号描述\\n'
        '泰国大米一年涨37.2%，国际豆油涨19.2%，但国内粮食CPI −0.5%、食用油 −1.1%，前十个月累计还在跌。\\n'
        '国际报价和超市价签不是一根管子直通。米面油按平时买，不用囤。\\n'
        '数据：农业农村部第48周、国家统计局10月CPI。\\n'
        '#米面油 #粮价 #生活成本\\n'
    )
    (OUT/'发布说明.md').write_text(notes,encoding='utf-8')
    print('Covers and simple article ready')


"""
s = s[:start] + new + s[end:]
p.write_text(s, encoding='utf-8')
print('assets() rewritten for grain/oil')
