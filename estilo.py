"""Aplica el diseño a index.html (generado con: jupyter nbconvert --to html analisis.ipynb --output index)."""
import re

CSS = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{--ink:#1f2a24;--muted:#5d6b63;--line:#e3e8e4;--bg:#f6f7f4;--card:#fff;--acc:#2f6b3a;--acc2:#c89b2c;--soft:#eef4ec}
html{scroll-behavior:smooth}
body,body.jp-Notebook{padding:0!important}
body{background:var(--bg)!important;color:var(--ink);font-family:Inter,system-ui,sans-serif!important;font-size:15px;line-height:1.65;margin:0}
.hero{background:linear-gradient(120deg,#1f4d29 0%,#2f6b3a 55%,#7a8f2e 100%);color:#fff;padding:56px 24px 88px}
.hero-in{max-width:1180px;margin:0 auto}
.hero .tag{display:inline-block;font-size:12px;letter-spacing:.12em;text-transform:uppercase;background:rgba(255,255,255,.14);padding:5px 12px;border-radius:999px;margin-bottom:18px}
.hero h1{font-size:38px;line-height:1.15;margin:0 0 12px;font-weight:700;color:#fff;letter-spacing:-.02em}
.hero p{margin:0;opacity:.88;font-size:16px;max-width:760px}
.hero .meta{margin-top:22px;font-size:14px;opacity:.9;display:flex;gap:22px;flex-wrap:wrap}
.hero .meta b{font-weight:600}
.kpis{max-width:1180px;margin:-56px auto 0;padding:0 24px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;position:relative}
.kpi{background:var(--card);border-radius:14px;padding:18px 20px;box-shadow:0 6px 24px rgba(20,40,25,.08);border:1px solid var(--line)}
.kpi .l{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
.kpi .v{font-size:26px;font-weight:700;color:var(--acc);margin-top:4px;letter-spacing:-.01em}
.kpi .s{font-size:13px;color:var(--muted)}
.layout{max-width:1180px;margin:36px auto 60px;padding:0 24px;display:grid;grid-template-columns:230px 1fr;gap:32px;align-items:start}
nav.toc{position:sticky;top:24px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}
nav.toc .t{font-size:12px;text-transform:uppercase;letter-spacing:.1em;color:var(--muted);margin-bottom:10px}
nav.toc a{display:block;color:var(--ink);text-decoration:none;font-size:14px;padding:7px 10px;border-radius:8px;border-left:3px solid transparent}
nav.toc a:hover{background:var(--soft);border-left-color:var(--acc)}
body.jp-Notebook main{background:var(--card)!important;border:1px solid var(--line);border-radius:16px;padding:36px 44px!important;box-shadow:0 2px 10px rgba(20,40,25,.04);min-width:0;overflow:hidden}
.jp-InputPrompt,.jp-OutputPrompt{display:none!important}
.jp-Cell{padding:0!important;margin-bottom:14px}
.jp-RenderedHTMLCommon{font-family:Inter,system-ui,sans-serif!important;font-size:15px!important;color:var(--ink)!important;padding-right:0!important}
.jp-RenderedHTMLCommon h1{display:none}
.jp-RenderedHTMLCommon h2{font-size:24px!important;font-weight:700;margin:40px 0 10px!important;padding-top:24px;border-top:1px solid var(--line);color:var(--acc)!important;letter-spacing:-.01em}
.jp-RenderedHTMLCommon h3{font-size:18px!important;color:var(--ink)!important;margin-top:24px!important}
.jp-RenderedHTMLCommon h2 .anchor-link,.jp-RenderedHTMLCommon h3 .anchor-link{display:none}
.jp-RenderedHTMLCommon strong{color:#1b3d22}
.jp-RenderedHTMLCommon a{color:var(--acc)}
.jp-CodeCell .jp-InputArea{border-radius:10px;overflow:hidden;border:1px solid #2c3530}
.jp-CodeCell .jp-InputArea .jp-InputArea-editor,.jp-CodeCell .highlight{background:#1e2621!important;border:none!important}
.jp-CodeCell .highlight pre{font-family:"JetBrains Mono",monospace!important;font-size:12.5px!important;line-height:1.55;color:#e6ede8!important;padding:14px 16px!important;margin:0}
.highlight .k,.highlight .kn,.highlight .ow{color:#ff9e64!important;font-weight:500}.highlight .s,.highlight .s1,.highlight .s2,.highlight .sa,.highlight .si{color:#a8d38b!important}
.highlight .c1,.highlight .c{color:#7f8f85!important;font-style:italic}.highlight .mi,.highlight .mf{color:#e8c46a!important}
.highlight .nb,.highlight .bp{color:#7dcfff!important}.highlight .nf,.highlight .nn{color:#9fd6a5!important}.highlight .o,.highlight .p,.highlight .n{color:#e6ede8!important}
.jp-CodeCell::before{content:"Python";display:block;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0 0 4px 2px}
.jp-OutputArea-output pre{font-family:"JetBrains Mono",monospace!important;font-size:12.5px!important;background:#f7f9f6;border:1px solid var(--line);border-radius:10px;padding:12px 14px!important;color:var(--ink)}
.jp-OutputArea{margin-top:8px}
.jp-OutputArea-output img{max-width:100%;height:auto;border-radius:10px;border:1px solid var(--line)}
table.dataframe{border-collapse:collapse!important;font-size:13px!important;font-family:Inter,sans-serif;border:1px solid var(--line)!important;border-radius:10px;overflow:hidden;margin:6px 0}
table.dataframe thead th{background:var(--acc)!important;color:#fff!important;font-weight:600;padding:8px 12px!important;border:none!important;text-align:right}
table.dataframe td,table.dataframe tbody th{padding:7px 12px!important;border:none!important;border-bottom:1px solid var(--line)!important;font-variant-numeric:tabular-nums}
table.dataframe tbody tr:nth-child(odd){background:#fafbf9!important}
table.dataframe tbody tr:hover{background:var(--soft)!important}
.jp-OutputArea-output.jp-RenderedHTMLCommon{overflow-x:auto}
footer.pie{max-width:1180px;margin:0 auto 40px;padding:0 24px;color:var(--muted);font-size:13px;text-align:center}
@media(max-width:900px){.layout{grid-template-columns:1fr}nav.toc{position:static}.kpis{grid-template-columns:repeat(2,1fr)}body.jp-Notebook main{padding:22px!important}.hero h1{font-size:28px}}
</style>
"""

HERO = """
<header class="hero"><div class="hero-in">
<span class="tag">Visión artificial · Fenotipado de maíz</span>
<h1>Evaluación de 120 modelos YOLO para medir la tusa de maíz</h1>
<p>Comparación de modelos YOLOv8 y YOLOv11 que estiman el largo y el ancho de la tusa a partir de una fotografía, validados con medidas de vernier en 30 tusas (T101–T130).</p>
<div class="meta"><span><b>Autora:</b> Greysi Jennifer Manosalva Gonzales</span><span><b>Fecha:</b> 16 de diciembre de 2026</span><span><b>Lenguaje:</b> Python</span><span><a href="https://github.com/GreysiMG/yolo-tusa-maiz" style="color:#fff">Repositorio en GitHub ↗</a></span></div>
</div></header>
<section class="kpis">
<div class="kpi"><div class="l">Modelo ganador</div><div class="v">v8-s-100</div><div class="s">YOLOv8 small · 100 épocas</div></div>
<div class="kpi"><div class="l">Tusas detectadas</div><div class="v">30 / 30</div><div class="s">Artículo (v11-m-1-100): 26 / 30</div></div>
<div class="kpi"><div class="l">R² ancho · largo</div><div class="v">0.883 · 0.990</div><div class="s">Artículo: 0.844 · 0.987</div></div>
<div class="kpi"><div class="l">RMSE ancho · largo</div><div class="v">0.28 · 0.75 cm</div><div class="s">Largo subestimado, ancho sobreestimado</div></div>
</section>
<div class="layout">
<nav class="toc"><div class="t">Contenido</div><div id="toc-links"></div>
<div class="t" style="margin-top:16px">Descargas</div><a href="metricas_120_modelos.csv">⬇ Métricas (CSV)</a><a href="analisis.ipynb">⬇ Notebook (.ipynb)</a></nav>
"""

FOOT = """</div>
<footer class="pie">Greysi Jennifer Manosalva Gonzales · 2026 · Generado con Jupyter (nbconvert) y publicado con GitHub Pages</footer>
<script>
(function(){var box=document.getElementById('toc-links');
document.querySelectorAll('.jp-RenderedHTMLCommon h2').forEach(function(h,i){if(!h.id)h.id='sec'+i;var a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent.replace('¶','').replace(/^Sección \\d+\\.\\s*/,'').trim();box.appendChild(a);});})();
</script>
"""

html = open("index.html", encoding="utf-8").read()
html = re.sub(r"<title>.*?</title>", "<title>Modelos YOLO · Tusa de maíz | G. Manosalva</title>", html, count=1, flags=re.S)
html = html.replace("</head>", CSS + "</head>", 1)
html = re.sub(r"(<body[^>]*>)", r"\1" + HERO.replace("\\", "\\\\"), html, count=1)
html = html.replace("</body>", FOOT + "</body>", 1)
open("index.html", "w", encoding="utf-8").write(html)
print("index.html con diseño aplicado")
