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

# ---- zh translations (2026-12-03) ----
zh = {
# top20
"50730738": "NSA 建议立即迁移到后量子密码学",
"50730556": "英伟达联手 SpaceX 把数据中心送上天",
"50728302": "别信任这样说话的人",
"50729515": "对「AI」一词的异议",
"50735572": "Anthropic 和 OpenAI 应该公开它们秘密的内部模型",
"50734452": "如何看待 NSA 的这份公告",
"50732864": "自由职业 web 开发的终结",
"50736464": "后量子 WireGuard、WireGuard v2、持续的 AI 发现等",
"50726701": "CellGemma：帮助加速发现新癌症疗法的模型",
"50727922": "苦涩教训吃掉了你的 AI 工厂",
"50740554": "向后量子密码学过渡的联合声明",
"50729675": "GameMaker 采用 Godot 的 AI 政策，希望建立一致性",
"50736864": "折腾一年后，我的工厂终于顺畅运转",
"50732263": "Apple 在首页致敬沃伦·巴菲特",
"50733083": "Laravel Go",
"50731512": "加拿大警方突袭被控为朝鲜经营「笔记本农场」的住宅",
"50732321": "两起一氧化碳中毒致死事件后，福特召回逾 70 万辆车",
"50732593": "Fortnite 经 Proton 登陆 Linux",
"50730923": "AI「生存主义者」：为中期做准备",
"50732953": "Meta 发布 IRL 应用",
# highc
"50727349": "我真的受够了待在烟民身边",
"50733215": "AI 落地是一个组织设计问题",
"50731700": "议员指英伟达黄仁勋对国家安全「故意视而不见」",
"50733552": "Amber Eye：逼近顶级水平的《杀戮尖塔》引擎",
"50728799": "经济学家发现收走学生手机每年多出 1–2 周学习量",
"50733838": "Truss：为 agent 写的软件优化的编程语言",
"50732761": "亚分钟级 CI",
"50730306": "Show HN：Pryzmera——全 GPU 渲染的快速 PDF 查看器",
"50733624": "Zig 获得改进的浮点解析/格式化器",
"50733695": "NPM 九月月下载量突破 1 万亿",
# extra top40
"50734745": "OpenSSH 的后量子密码学",
"50735795": "Show HN：开源吉他练习室，带分轨提取与 NAM 音色",
"50731215": "用 agent 与形式化验证寻找更快的量子算法",
"50740535": "Agent 运行框架需要自己的 eBPF",
"50732125": "Gemini 4 Live 与 Gemini 4 Live 翻译",
"50733106": "Kagi Us-East4 故障",
"50740755": "Jeff Dean 的初创公司融资 12 亿美元",
"50730725": "Show HN：Warpspec——GPU 上的 TLA+ 模型检查，比 TLC 快 4600 倍",
"50735630": "软件的 Uber 化",
"50729602": "Fortnite 登陆 Linux",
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
summary = """<p>窗口（<span class="hl">12/02 16:30 → 12/03 16:30 CST</span>）共 <span class="hl">1224 条</span>，头条是密码学日：「NSA 建议立即迁移后量子密码学」（2145▲/1060💬）居全窗第一，解读帖（841▲/234💬）、后量子 WireGuard v2（736▲/159💬）、联合声明（284▲/207💬）四帖共振。</p>
<p>算力叙事上天：「英伟达联手 SpaceX 数据中心上天」（442▲/1216💬，讨论最多）、「苦涩教训吃掉 AI 工厂」（367▲/278💬）；AI 论战线「别信任这样说话的人」（995▲/422💬）、「对 AI 的异议」（479▲/693💬）、「应公开秘密内部模型」（705▲/453💬）三线并发。</p>
<p><b>可切入口：</b>PQC 就绪自查已到可验证节点，见机会卡 1；「AI 腔」信任税见机会卡 2。</p>"""

highc_html = """<p style='margin:0;'><span class='hl'>我真的受够了待在烟民身边（149💬）</span> · <span class='hl'>AI 落地是组织设计问题（133💬）</span> · <span class='hl'>议员指黄仁勋对国家安全「故意视而不见」（119💬）</span> · <span class='hl'>《杀戮尖塔》引擎逼近顶级水平（99💬）</span> · <span class='hl'>收走学生手机每年多 1–2 周学习量（97💬）</span> · <span class='hl'>Truss：为 agent 写的软件优化的语言（86💬）</span></p><p style='margin:6px 0 0;color:#6b6357;font-size:12px;'>「分数不高但讨论密集」的有效信号，均可在右栏翻到。</p>"""

out = {
    "window_label": "2026-12-02 16:30 → 2026-12-03 16:30 (CST)",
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
