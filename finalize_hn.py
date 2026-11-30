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

# ---- zh translations (2026-11-30) ----
zh = {
"50690685": "为什么我没法卖给你一个 1 欧元的邮箱",
"50687973": "Google 账号因使用 Gemini 被封？",
"50686688": "Google Antigravity ACP 用「custom-agent」每个 token 消耗 4 倍配额",
"50686093": "「极度恐惧」：科学家分享自己被 ICE 逮捕的经历，尽管履历清白",
"50691466": "Anthropic 在理论密码分析上取得重大突破",
"50693315": "被 Google 封号了？",
"50687538": "你家应该有一个共享的双因素认证码",
"50692564": "MIT 密码学研讨会设专场讨论「理解 Anthropic 的结果」",
"50689816": "想让故障转移真正管用，就得经常用它",
"50693649": "Claude 和我发现了一颗矮行星候选天体",
"50690625": "四起联邦案件追踪到 9.74 亿美元英伟达芯片与服务器流向中国",
"50689389": "作者指控英伟达植入盗版书籍并分享给 Adobe",
"50690267": "家庭灰尘中的微塑料",
"50690043": "近 20 亿份凭证暴露在一个可公开访问的数据库中",
"50693569": "后量子加密的采用",
"50693701": "司美格鲁肽间接提升生育力，导致意外怀孕",
"50691994": "我他妈讨厌 Snaps",
"50687448": "从二进制重建 Borland 的 DOS 编译器",
"50686078": "装个线缆调制解调器就进监狱（1999）",
"50689903": "TrojanMaxxing：用权重空间编程一次性击穿 VLM 后门",
"50694304": "英伟达据报将 Q4 游戏 GPU 供应再削减 20–30%",
"50692780": "ICE 加大使用 Flock 摄像头抓捕移民",
"50695539": "数独的隐藏规则",
"50690404": "被低估的感恩理由 VI",
"50693617": "自托管的软件开发工厂",
"50693326": "大气 CO2 水平在降低我们的智力、让我们焦虑吗？",
"50688934": "Perplexity 与 Cloudflare 的决策模型带有中国偏见",
"50687817": "众包 AI agent 求解 P 是否等于 NP",
"50687017": "想做一门主流的可形式化验证语言",
"50691676": "美国经济如何运转——一张交互地图",
"50691630": "俄罗斯的战争把乌克兰变成世界级军工生产国",
"50688360": "我喜欢攻克难题",
"50693812": "网络的美国锁：聊聊 Let's Encrypt",
"50689977": "建造一个不受欢迎的世界",
"50692234": "软件已死、将死，或被警告",
"50693623": "蓝藻可适应模拟火星环境",
"50688088": "Netflix 观众即使不看 BBC 也要付 BBC 执照费",
"50694426": "循环模型是快速的多 token 预测器",
"50692592": "机器人学习的终结与最后的研究议程",
"50689469": "Salesforce：把飞思卡尔开发板改造成 Macintosh",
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
summary = """<p>窗口（<span class="hl">11/29 16:30 → 11/30 16:30 CST</span>）共 <span class="hl">797 条</span>， Google 封号引爆信任线：「因用 Gemini 被封」（575▲/366💬）与「被 Google 封号了？」（513▲/258💬）双帖同窗，合计 600+ 评论。</p>
<p>AI 成本与密码学并行：Antigravity 用 custom-agent 每 token 吃 4 倍配额（629▲/306💬）、Anthropic 理论密码分析突破（411▲/361💬）与 MIT 专场（288▲/188💬）共振；近 20 亿凭证暴露（236▲/118💬）把账号安全推上台面。</p>
<p><b>可切入口：</b>封号申诉模板库与 AI 配额异常探针都到了 Show HN 验证点，见机会卡 1、2。</p>"""

highc_html = """<p style='margin:0;'><span class='hl'>英伟达 Q4 游戏 GPU 再砍 20–30%</span>（166▲/92💬） · <span class='hl'>ICE 加大用 Flock 摄像头抓人</span>（136▲/106💬） · <span class='hl'>Perplexity/Cloudflare 决策模型带中国偏见</span>（109▲/96💬） · <span class='hl'>众包 AI agent 解 P=NP</span>（94▲/87💬） · <span class='hl'>自托管软件开发工厂</span>（162▲/69💬） · <span class='hl'>数独的隐藏规则</span>（169▲/71💬）</p><p style='margin:6px 0 0;color:#6b6357;font-size:12px;'>「分数不高但讨论密集」的有效信号，均可在右栏翻到。</p>"""

out = {
    "window_label": "2026-11-29 16:30 → 2026-11-30 16:30 (CST)",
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
