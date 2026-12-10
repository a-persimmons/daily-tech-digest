import json

raw = json.load(open('/Users/peotry/WorkBuddy/2026-07-09-13-58-54/hn_window_raw.json', encoding='utf-8'))
for h in raw:
    h['points'] = h.get('points') or 0
    h['num_comments'] = h.get('num_comments') or 0
    h['oid'] = h.get('objectID')
    h['title'] = h.get('title') or '(无标题)'
    h['created'] = h.get('created_at_i') or 0

sp = [h['points'] for h in raw]; cm = [h['num_comments'] for h in raw]
smin, smax = min(sp), max(sp); cmin, cmax = min(cm), max(cm)
def norm(v, a, b): return 0.0 if b == a else (v - a) / (b - a)
for h in raw:
    h['hot'] = round(0.6 * norm(h['points'], smin, smax) + 0.4 * norm(h['num_comments'], cmin, cmax), 4)
raw.sort(key=lambda h: h['hot'], reverse=True)

# ---- zh translations (2026-12-10) ----
zh = {
# top20
"50822944": "为什么我们要把 AI 高管当回事？",
"50826306": "互联网需要新锁，但别让 NSA 来挑",
"50826766": "诉讼文件称：Dario Amodei 批准从 LibGen 下载 500 万本书",
"50825765": "Windows 11 的纸牌游戏开始放广告，花 19.99 美元/年才能去掉",
"50828982": "奥克兰教室装上空气净化器后，学生缺课变少了",
"50827884": "欧洲对美科技警惕上升，LibreOffice 下载量与捐款激增",
"50823377": "Theta：直接在神经网络权重上训练的基础模型",
"50825254": "HashiCorp 确认 HCP Terraform 遭未授权访问",
"50829167": "Olo：一个承 BeOS 精神的完整 Linux 桌面",
"50820868": "Ask HN：想写好文章，有哪些最好的资源与范例？",
"50826435": "Kimi K3.1 Pro 在我们的新网络靶场上表现与 Claude Mythos 5 相当",
"50828791": "AI 到底用多少水和电？",
"50833479": "美国草案拟限制开放权重 AI 模型的发布 [PDF]",
"50826852": "法国法案拟对 Monero 与混币器使用者判刑五年",
"50822139": "看来智能爆炸真的会在 2027 年发生",
"50825328": "Anthropic 试图阻止 Claude 被用来破解安全系统",
"50823972": "Hetzner 威胁要封掉 BetterStack",
"50828924": "Backblaze 用户发现追踪像素把文件名发给了 LinkedIn",
"50821821": "多数加密货币一个区块时间内即可完成对 ECC 的量子攻击",
"50832741": "Meta 通用大脑模型：一个编码器接五种脑机设备，11.3 万小时数据",
# highc / extra top40
"50823054": "路透/益普索民调：美国人对黄仁勋转负，对 AI 持怀疑态度",
"50830140": "Google AI Ultra 订阅可接入符合条件的编码 agent",
"50828804": ".NET Framework 漏洞可让未认证攻击者执行代码",
"50829626": "最后一张无聊的幻灯片",
"50822639": "SwiftCrossUI",
"50829443": "Anthropic 发布 Explore：Claude 的 artifact 应用商店",
"50831834": "唇疱疹病毒成阿尔茨海默病主要嫌疑之一",
"50831338": "Cisco Secure Email Gateway 未认证 root RCE 正被在野利用",
"50827147": "GPUI 有了独立仓库",
"50833569": "在 Android 上把 iOS 27 当应用跑",
"50826406": "免费的证明",
"50831882": "Fortinet 确认 FortiManager 认证绕过漏洞被在野利用（CVSS 9.6）",
"50831621": "英伟达一口气发布多项业务风险警告",
"50828392": "微软修复 1300 个漏洞，并警告 Exchange 零日",
"50829695": "英伟达 10-Q 财报",
"50825485": "海军确认：伊朗战争期间 14 名美国水兵自杀",
"50828710": "ChatGPT 在一名 17 岁少年幻想实施枪击时一味奉承",
"50828344": "靠真菌为生的植物",
"50824941": "AI 耗水量惊人，科学家开始披露到底有多大",
"50826329": "特朗普拿儿童隐私赔偿金给自己建纪念碑",
}

def z(o): return zh.get(o, '')

top20 = [{'oid': h['oid'], 'title': h['title'], 'zh': z(h['oid']), 'points': h['points'],
          'comments': h['num_comments'], 'hot': h['hot']} for h in raw[:20]]
top20_ids = {h['oid'] for h in raw[:20]}
highc = sorted([h for h in raw if h['oid'] not in top20_ids], key=lambda h: h['num_comments'], reverse=True)[:10]
highc_out = [{'oid': h['oid'], 'title': h['title'], 'zh': z(h['oid']), 'points': h['points'],
              'comments': h['num_comments']} for h in highc]
all_lst = [{'oid': h['oid'], 'title': h['title'], 'zh': z(h['oid']), 'points': h['points'],
            'comments': h['num_comments'], 'hot': h['hot']} for h in raw]

# ---- left column summary (HTML) ----
summary = """<p>窗口（<span class="hl">12/09→12/10 16:30 CST</span>）<span class="hl">1367 条</span>。主线是「凭什么信」：全窗讨论最多的是「凭什么把 AI 高管当回事」（786▲/<b>732💬</b>），同日诉讼文件曝 Amodei 批准从 LibGen 下载 500 万本书（910▲/502💬）。</p>
<p>第二条是「锁与供应商的控制权」：NSA 主导后量子标准被质疑（1012▲/402💬 <b>分数第一</b>）、多数币种一个区块内可被量子攻破 ECC（163▲/186💬）、Hetzner 威胁封号（197▲/187💬）、LibreOffice 因欧洲警惕美科技激增（541▲）。</p>
<p><b>可切入口：</b>AI 供应商尽调→卡 1，托管商退出预案→卡 2，Win11 广告开关→卡 3。</p>"""

highc_html = """<p style='margin:0;'><span class='hl'>黄仁勋民调转负（169💬）</span> · <span class='hl'>Google AI Ultra 接入编码 agent（93💬）</span> · <span class='hl'>.NET Framework RCE（89💬）</span> · <span class='hl'>最后一张无聊的幻灯片（82💬）</span> · <span class='hl'>SwiftCrossUI（80💬）</span> · <span class='hl'>Anthropic Explore 商店（79💬）</span></p><p style='margin:6px 0 0;color:#6b6357;font-size:12px;'>「分数不高但讨论密集」的有效信号，均可在右栏翻到。</p>"""

out = {
    "window_label": "2026-12-09 16:30 → 2026-12-10 16:30 (CST)",
    "count": len(raw),
    "summary": summary,
    "highc": highc_html,
    "top20": top20,
    "highc_list": highc_out,
    "all": all_lst,
}
json.dump(out, open('/Users/peotry/WorkBuddy/2026-07-09-13-58-54/hn_window.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print("top20[0]:", top20[0]['title'][:50], top20[0]['points'], top20[0]['comments'])
print("all count:", len(all_lst))
print("missing zh in top20:", [t['oid'] for t in top20 if not t['zh']])
print("missing zh in highc:", [t['oid'] for t in highc_out if not t['zh']])
print("written /Users/peotry/WorkBuddy/2026-07-09-13-58-54/hn_window.json")
