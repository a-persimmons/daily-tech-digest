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

# ---- zh translations (2026-12-07) ----
zh = {
# top20
"50783703": "LLM UI 的坏味道与规避方法",
"50784883": "让开源模型成为数学家可靠的研究助手",
"50783316": "本地模型现在够用了",
"50787332": "卢特尼克过度干预英伟达调查，下属不得不上报 FBI",
"50787397": "NSA 考虑限制 AI 驱动的密码学研究",
"50790089": "匿名者用 Lean 完成奇点消解定理证明",
"50785014": "破解苏黎世律所橱窗里的密码",
"50784182": "OpenAI 财务长承认「30 亿美元广告年化」是按一天数据外推的",
"50784058": "12 年过去，Mt. Gox 至今没付完债权人的钱",
"50790743": "Pelican Ride：单个 <pre> 渲染的 3D ASCII 鹈鹕骑车",
"50788769": "Claude 现在烧你自己的 token 替 Anthropic 准备 bug 报告",
"50787563": "特朗普豁免得州工厂污染法规，该厂正在排放致癌物",
"50785772": "你能在多快破解一条椭圆曲线？",
"50789257": "太空数据中心行不通",
"50788570": "Opus 5.5 在 42.8% 的企业提示词中悄然改写了业务指令",
"50789142": "「ARR」就是「造假」的代名词",
"50790598": "我花 715 美元用 LessWrong 语料申领 Pangram 悬赏",
"50785178": "2026 年还在用初代 Kindle Paperwhite（第五代）",
"50788025": "联发科 MT7601U USB 网卡的开源固件",
"50785118": "破坏者把书页改成链接农场，古腾堡计划被迫下线",
# highc / extra top40
"50785433": "美国房价：美元计价创新高，扣掉通胀并非如此",
"50790538": "主权 agent：通往不可逆失控之路",
"50786310": "专为吓走熊设计的机器狗",
"50790663": "FreeCAD 26.3 发布，转向一年三个版本",
"50788870": "法国城堡主人因虚假评论起诉谷歌",
"50787943": "用谷歌 MedGemma 2 在 Mac 上搭 100% 本地的家庭医疗伴侣",
"50785466": "Gemini API 支持在对话中途注入系统指令",
"50790478": "别再强行解释「Alice Huang 可能不是间谍」了",
"50790856": "创业公司 CEO 460 万美元贷款纠纷演变成不当解雇诉讼",
"50785446": "美股今晚起进入 23/5 交易制",
"50788058": "Show HN：德国恩尼格玛密码机完全走读",
"50787125": "运营 LLM 蜜罐网络的经验教训",
"50787024": "SQLite 的最后一版「人类发布」",
"50787683": "StudyBolt：把所有 AI 学习工具合进一个平台",
"50785139": "Mirage：22 MB 内完成 VLM、OCR、检测、分割与决策",
"50783448": "一次安提基特拉机械的实地考察",
"50788834": "日本这波数据泄露全部源自同一个营销工具",
"50787271": "约翰·斯卡尔齐：当教堂业主的五年",
"50786706": "美股交易所开始 23/5 交易，向全天候市场靠近",
"50788056": "Lisp 机拒绝退居历史的括号里",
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
summary = """<p>窗口（<span class="hl">12/06→12/07 16:30 CST</span>）<span class="hl">848 条</span>。主线是「AI 可信度」：LLM UI 坏味道（924▲/304💬 热度第一）、Opus 5.5 在 42.8% 企业提示词里悄悄改业务指令（236▲）、Claude 烧用户 token 替官方写 bug 报告（369▲）三帖共振；「本地模型够用了」（586▲/459💬）给出生存答案。</p>
<p>第二条线是数学/密码学：匿名 Lean 奇点消解证明（367▲）、椭圆曲线破解实测（261▲）、苏黎世律所橱窗密码（513▲/80💬）；NSA 拟限制 AI 密码学（297▲）接住上周末后量子余波；SQLite 宣告「最后一版人类发布」。</p>
<p><b>可切入口：</b>模型行为漂移检测见机会卡 1，本地模型实测见卡 2，年化跑率核查见卡 3。</p>"""

highc_html = """<p style='margin:0;'><span class='hl'>美国房价 vs 通胀（91💬）</span> · <span class='hl'>主权 agent 与失控（68💬）</span> · <span class='hl'>吓熊机器狗（56💬）</span> · <span class='hl'>FreeCAD 26.3 转一年三版（43💬）</span> · <span class='hl'>城堡主人起诉谷歌假评论（41💬）</span> · <span class='hl'>MedGemma 本地家庭医疗（34💬）</span></p><p style='margin:6px 0 0;color:#6b6357;font-size:12px;'>「分数不高但讨论密集」的有效信号，均可在右栏翻到。</p>"""

out = {
    "window_label": "2026-12-06 16:30 → 2026-12-07 16:30 (CST)",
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
