#!/usr/bin/env python3
"""Build offline self-contained site/index.html from knowledge/public/*.json only.
Deterministic UTF-8/LF; no JS, no external resources, html-escaped text."""
import argparse, hashlib, html, json, os
from pathlib import Path
ROOT = Path(os.environ.get("TI_CHECK_ROOT") or Path(__file__).resolve().parents[1])

def esc(x):
    return html.escape(str(x), quote=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=str(ROOT))
    a = ap.parse_args()
    pub = ROOT/"knowledge/public"
    facts_bytes = (pub/"facts.json").read_bytes()
    facts = json.loads(facts_bytes)
    cards = json.loads((pub/"cards.json").read_text(encoding="utf-8"))
    sources = json.loads((pub/"sources.json").read_text(encoding="utf-8"))
    projects = json.loads((pub/"projects.json").read_text(encoding="utf-8"))
    b = facts["benchmark"]
    rate = round(b["ok"]/b["planned"], 6)
    pct = f"{rate*100:.2f}%"
    css = """
body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',sans-serif;color:#112c3e;background:#f3f5f6;line-height:1.55}
main{max-width:920px;margin:0 auto;padding:24px}
header{background:#112c3e;color:#fff;padding:28px 24px}
header h1{margin:0 0 6px;font-size:30px}
section{background:#fff;border-radius:10px;padding:18px 20px;margin:16px 0}
h2{font-size:19px;margin:0 0 10px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}
.card{border:1px solid #d7e0e5;border-radius:8px;padding:10px 12px}
.note{color:#526575;font-size:13px}
footer{color:#526575;font-size:13px;padding:18px 24px}
"""
    out = []
    out.append("<!doctype html>")
    out.append("<html lang=\"zh-CN\">")
    out.append("<head>")
    out.append("<meta charset=\"utf-8\">")
    out.append("<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">")
    out.append("<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'\">")
    out.append("<title>Territory Intelligence · 销售辖区智能</title>")
    out.append(f"<!-- DATA-PUBLIC-FACTS-SHA256: {hashlib.sha256(facts_bytes).hexdigest()} -->")
    out.append("<style>" + css.strip() + "</style>")
    out.append("</head><body>")
    out.append("<header><h1>Territory Intelligence</h1><div>销售区域智能 · 从业务问题到可验证决策</div><div>Ontology · Mathematical Contract · Benchmark</div></header>")
    out.append("<main>")
    out.append("<section id=\"hero\"><h2>项目定位</h2><p>面向销售辖区中的覆盖、责任与空间决策,提供本体、数学合同、独立验解与可复算基准。</p><p class=\"note\">公开候选页 · 仅清权摘要与展示,由单源公开投影确定性生成。</p></section>")
    out.append("<section id=\"evidence\"><h2>Research Evidence</h2>")
    out.append("<div class=\"grid\">")
    out.append(f"<div class=\"card\"><strong>{esc(b['planned'])}</strong><br>计划运行(合成)</div>")
    out.append(f"<div class=\"card\"><strong>{esc(b['ok'])}</strong><br>成功找到可行解</div>")
    out.append(f"<div class=\"card\"><strong>{esc(b['no_feasible_found'])}</strong><br>未找到可行解(保留在分母)</div>")
    out.append(f"<div class=\"card\"><strong>{esc(pct)}</strong><br>可行率 = OK / planned</div>")
    out.append("</div>")
    out.append(f"<p>失败 {esc(b['no_feasible_found'])} 次全部计入分母,不隐藏失败;ERROR={esc(b['error'])}, NOT_RUN={esc(b['not_run'])}。以上为特定合成实例、指定操作预算与两种传统基线下的结果,不是产品商业成功率,也不构成算法优越性一般性结论。</p>")
    out.append("</section>")
    out.append("<section id=\"scenarios\"><h2>Business Scenarios</h2><ul>")
    out.append("<li>快消外勤 · 10–20 名业务代表(主场景,完整):双指标(门店数/市场潜力上下界)、显式连通性与 toy 目标。</li>")
    out.append("<li>经销商区域(仅研究):多不连续簇;不宣称通过任何验收。</li>")
    out.append("<li>KA 大客户(仅研究):客户集中分布;未建合同/实例/评测。</li>")
    out.append("</ul><p class=\"note\">主场景为合成数据研究证据,非客户交付承诺;真实路网/距离/CRB 与真实地理数据未引入。</p></section>")
    out.append("<section id=\"method\"><h2>Method</h2><p>来源书目 → 本体概念/能力问题 → 问题合同 → 独立 oracle 与 evaluator → 预注册基准 → 冻结实测报告 → 场景与知识视图。</p><p class=\"note\">public_test 仅为已曝光公开复算集,非独立确认样本;操作预算只计候选评价次数,不主张全成本等价;不记录墙钟、不做固定目标耗时比较。</p></section>")
    out.append("<section id=\"knowledge\"><h2>Knowledge</h2><div class=\"grid\">")
    for c in cards:
        out.append(f"<div class=\"card\"><strong>{esc(c['title'])}</strong><br><span class=\"note\">{esc(c['type'])} · {esc(c['status'])}</span><p>{esc(c['summary'])}</p></div>")
    out.append("</div>")
    out.append(f"<p class=\"note\">已公开来源书目 {len(sources)} 条;权利未明者仅保留书目级引用。</p></section>")
    out.append("<section id=\"ecosystem\"><h2>Project Ecosystem</h2><div class=\"grid\">")
    for p in projects:
        out.append(f"<div class=\"card\"><strong>{esc(p['project_id'])}</strong><br><span class=\"note\">{esc(p['compatibility_status'])} · {esc(p['revision'][:12])}</span></div>")
    out.append("</div><p class=\"note\">候选兼容映射与固定版本登记;登记不是认证,不构成兼容认证或上游迁移承诺。</p></section>")
    out.append("<section id=\"limitations\"><h2>Limitations &amp; Rights</h2><ul>")
    out.append("<li>仅合成研究数据;未引入真实地理、客户数据或 sealed 评测集。</li>")
    out.append("<li>全部失败进入统计分母;公开页不隐藏失败。</li>")
    out.append("<li>操作预算仅计候选评价次数;不主张全成本等价;ops_to_final_best 为事后最优解首次达到位置,不是固定目标耗时。</li>")
    out.append("<li>未训练任何模型;未发布 HF 数据集或模型;许可待审资产(原始实例/真值/运行清单)未随本页公开。</li>")
    out.append("<li>第三方来源仅按书目级或合法取得范围引用;不包含第三方全文或图表。</li>")
    out.append("</ul></section>")
    out.append("</main><footer>Territory Intelligence · Phase E 公开候选页 · 合成数据研究展示 · 由公开投影确定性生成</footer></body></html>")
    text = "\n".join(out) + "\n"
    p = Path(a.out_dir)/"site/index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))
if __name__ == "__main__":
    main()
