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
        textblock(img,'油回到7块',y,92,color=GREEN)
        textblock(img,'菜开始涨了',y+150,92,color=RED)
        textblock(img,'92号两周降 0.86 元',y+330,46,color=MUTED)
        textblock(img,'加满一箱省 43 元',y+410,50)
        textblock(img,'黄瓜两周 +22%',y+500,50,color=RED)
        textblock(img,'油晚点加，菜趁早买',h-130,30,False,MUTED)
        img.convert('RGB').save(OUT/('封面-视频号-'+tag+'.png'))
    cover=Image.new('RGB',(1350,575),'#fff4ea');d=ImageDraw.Draw(cover)
    ico=Image.open(R/'assets/logo-icon-128.png').convert('RGBA').resize((68,68));cover.paste(ico,(100,55),ico)
    d.text((190,65),'今天贵不贵',font=font(34,True),fill=INK)
    d.text((100,200),t,font=fit(t,70,1150),fill=INK)
    d.text((100,330),'92号两周降0.86元，加满省43',font=font(36,True),fill=GREEN)
    d.text((100,410),'菜价连涨两周，黄瓜+22%',font=font(34,True),fill=RED)
    d.text((100,500),'来源：国家发改委 · 农业农村部',font=font(24),fill=MUTED)
    cover.save(OUT/'封面-公众号.png')

    article = (
        '# 油回到7块多，菜开始往回涨｜今天贵不贵\\n\\n'
        '这周两件事：**加油便宜了，买菜贵了。**\\n\\n'
        '【在公众号编辑器中插入本期视频号视频】\\n\\n'
        '## 油价：两连降\\n\\n'
        '11月26日24时起，汽油、柴油每吨分别下调 440 元、425 元，92号汽油每升 **−0.35 元**。\\n\\n'
        '这是11月内第二次下调。两次加起来，92号汽油 **累计降了 0.86 元/升**，'
        '50 升油箱加满 **省约 43 元**。全国多数地区 92号回到 **7.7—7.8 元/升**，柴油重返 7 元时代。\\n\\n'
        '## 菜价：连涨两周\\n\\n'
        '农业农村部第47周（11/16—11/22）批发均价 4.11 元/公斤，环比 **+1.2%**，连续第二周上涨。\\n\\n'
        '涨得最凶的几样：\\n\\n'
        '- 黄瓜 **+13.7%**（上周已 +7.7%，两周累计 **+22%**）\\n'
        '- 西葫芦 **+11.6%**\\n'
        '- 豆角 +6.8%、生菜 +6.3%、菜花 +6.2%\\n\\n'
        '**但别以为菜全在涨**：28 种菜里 **17 种在跌**，只有 10 种上涨。均价被黄瓜这几样拉上去了。\\n\\n'
        '同期猪肉 14.77 元/公斤（−0.2%），连跌五周后企稳；鸡蛋 9.43（−1.0%），同比仍高 30.8%。\\n\\n'
        '【在这里上传本期「长图.jpg」】\\n\\n'
        '完整数据：\\nhttps://honestfoxXXX.github.io/price-temperature/\\n\\n'
        '**口径说明**：油价为发改委 11月26日调价通知，折合每升幅度；菜价为全国批发市场周均价，'
        '统计期 11月16—22日，不等于你所在城市的零售价。两者统计期不同，不能当作同一天的对照。\\n\\n'
        '**这不是预测**：菜价会不会继续涨、油会不会再降，我不知道。文中只讲已经发生的变化。\\n\\n'
        '每周日更新。什么该买，什么该等。\\n'
    )
    (OUT/'公众号文章.md').write_text(article,encoding='utf-8')

    notes = (
        '# 本期发布说明 · '+t+'\\n\\n'
        '1. 先发布视频号，再在公众号编辑器插入对应视频。\\n'
        '2. 视频号封面用3x4版，公众号封面用横版。\\n'
        '3. 公众号正文：导语 → 视频 → 油价 → 菜价 → 长图 → 地址 → 口径。\\n'
        '4. 网站“阅读原文”填 https://honestfoxXXX.github.io/price-temperature/ 。\\n'
        '5. 按发布平台实际选项声明AI复刻配音/AI配乐；不承诺标注对推荐量的影响。\\n'
        '6. 油价统计期 11/26，菜价统计期 11/16—11/22，口径不同，文中已分开。\\n'
        '7. 未操作视频号/公众号账号，尚未替用户发布。\\n\\n'
        '## 视频号短标题\\n油回7块，菜开始涨\\n\\n'
        '## 视频号描述\\n'
        '油价两连降：92号两周累计降0.86元/升，加满一箱省43元，多数地区回到7.7—7.8元。\\n'
        '菜价连涨两周，黄瓜两周涨22%，但28种菜里还有17种在跌。\\n'
        '一句话：油可以晚点加，菜得趁早买。\\n'
        '数据：国家发改委、农业农村部。\\n'
        '#油价 #菜价 #生活成本\\n'
    )
    (OUT/'发布说明.md').write_text(notes,encoding='utf-8')
    print('Covers and simple article ready')


"""
s = s[:start] + new + s[end:]
p.write_text(s, encoding='utf-8')
print('assets() rewritten for oil+veg')
