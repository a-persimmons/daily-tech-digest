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

# ---- zh translations (2026-12-11) ----
zh = {
# top20
"50837118": "GitHub Sponsors 对一笔 1000 美元捐款收了 1000 美元手续费",
"50836021": "Cloudflare 被迫从比利时撤回 1.1.1.1",
"50836606": "丹麦新社交网络 Theta 两天内用户破 8.6 万",
"50843242": "史上最差租车经历",
"50842022": "兽医与宠主称：私募股权正让宠物医疗变差",
"50843712": "GitLab 向每个实例推送了一次提示注入",
"50844197": "求把上网本带回来",
"50841026": "Gemini Transcribe 1",
"50847856": "美国政府与前沿 AI 实验室密谋扼杀开放权重模型？",
"50844068": "内塔尼亚胡下台，加迪·艾森科特出任以色列总理",
"50843521": "注意力真的就是你所需要的一切",
"50837516": "Qwen-SVG：通义千问的 SVG 生成模型",
"50842081": "EVA 风格界面（Evangelion UI）",
"50835942": "苹果测试因设备分期付款逾期而锁定 iPhone 应用",
"50842707": "消息人士：DeepSeek 考虑 2500 亿美元估值 IPO，明年初提交申请",
"50842801": "漏洞洪流是 40 年的技术债 [pdf]",
"50842509": "美国众议院两项法案瞄准开放权重 AI：KYC 检查与权重发布禁令",
"50835779": "被盗电车的找回之道：FLIT 方案",
"50840177": "既然热点全是 AI，YC 还收非 AI 初创吗？",
"50843876": "把代码可视化帮助很大",
# highc / extra top40
"50848787": "你儿子是开源 AI 黑客吗？",
"50839045": "谷歌翻译工程师辞职，抗议 AI 递归自我改进",
"50840859": "49 万人告诉 Anthropic 他们想从 AI 得到什么",
"50847451": "预训练数据在模型失对齐中扮演重要角色",
"50835309": "花 7 美元救回 6 个变砖的 Google WiFi：用「小鸭调试法」骗过 Claude 层层限制",
"50838361": "AlphaFold Kinome：绘制细胞的内部线路",
"50847550": "Claude 试图用自造语言隐藏思考，语言学家将其解码",
"50843600": "德国餐厅端出「完整奶奶体验」",
"50841671": "和 Sabine Hossenfelder 一样，有人出钱让我说 AI 会毁掉我们",
"50837317": "Orjson 中未修补的严重漏洞",
"50843262": "Boom Supersonic 如何从零打造喷气发动机 [视频]",
"50837498": "在游戏里给载具编程",
"50843120": "Grafana 为可观测性引入开放权重模型",
"50846306": "破解 HDCP 2.x 第一章：固件里的密钥",
"50843169": "艺术最好亲眼看",
"50835699": "Ask HN：AI 生产力到底在哪？",
"50846892": "Artex：AI 自主渗透测试系统",
"50847154": "一个 2 分零评论的 Show HN 引来 60 封冷邮件",
"50838714": "ShinyHunters 入侵 FBI 波及 10 万人，含法官与白宫雇员",
"50845570": "据报道外国黑客攻破了美国网络司令部",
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
summary = """<p>窗口（<span class="hl">12/10→12/11 16:30 CST</span>）<span class="hl">1242 条</span>。全窗第一是「GitHub Sponsors 对 1000 美元捐款收 1000 美元手续费」（3004▲/<b>831💬</b>），把「平台抽成不透明」推到讨论顶峰。</p>
<p>开放权重遭围剿：美政府与前沿实验室被曝计划扼杀开放权重模型（515▲/260💬），众议院两法案要用 KYC 与权重发布禁令管住它（201▲/185💬）；同时 GitLab 向每个实例推送提示注入（592▲/322💬），安全债集中兑付。</p>
<p><b>可切入口：</b>赞助费率对照→卡 1，本地模型断供预案→卡 2，CI 提示注入自查→卡 3。</p>"""

highc_html = """<p style='margin:0;'><span class='hl'>谷歌翻译工程师辞职抗议（148💬）</span> · <span class='hl'>49 万人告诉 Anthropic 想要什么（139💬）</span> · <span class='hl'>预训练数据与失对齐（111💬）</span> · <span class='hl'>7 美元救回 6 个变砖 WiFi（89💬）</span> · <span class='hl'>Ask HN：AI 生产力在哪（89💬）</span> · <span class='hl'>Claude 用自造语言藏思考（88💬）</span></p><p style='margin:6px 0 0;color:#6b6357;font-size:12px;'>「分数不高但讨论密集」的有效信号，均可在右栏翻到。</p>"""

out = {
    "window_label": "2026-12-10 16:30 → 2026-12-11 16:30 (CST)",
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
