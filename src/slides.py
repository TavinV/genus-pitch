# -*- coding: utf-8 -*-
"""Conteúdo dos slides. Cada passo (clique) acompanha uma frase do roteiro (ver NOTES)."""
import json

from assets import MEDIA, icon, img, logo, mark, field, png


def src(t):
    return f'<div class="src">{t}</div>'



S = []  # (id, classes, steps, html, notes[por passo], tempo)


def slide(sid, steps, html, notes, time, cls=""):
    assert len(notes) == steps + 1, sid
    S.append(dict(id=sid, cls=cls, steps=steps, html=html, notes=notes, time=time))


# ---------------------------------------------------------------- 0 capa
TEAM = [("Otávio Vinícius Flauzino de Souza", "11261103039"),
        ("Igor Delfino Braga", "11261102520"),
        ("Lucas do Espírito Santo Gomes", "11261105049")]
team = "".join(
    f'<div class="abs membro" data-step="2" style="left:{130 + i * 570}px;--d:{.35 + i * .22:.2f}s"><b>{n}</b><span>RGM {r}</span></div>'
    for i, (n, r) in enumerate(TEAM))
slide("capa", 2, f'''
<div class="playbox" data-play="1">
  <div class="dawn" style="top:360px"></div>
  {field(0.55)}
  {logo(left=580, top=220, width=760)}
</div>
<div class="abs" data-step="2" style="left:0;width:1920px;top:520px;text-align:center">
  <div style="font-size:46px;font-weight:600;letter-spacing:-.02em">RH com ponto por <span class="hl">reconhecimento facial</span></div>
  <div style="font-size:24px;color:var(--faint);margin-top:18px;font-weight:600">Startup Challenge UMC 2026</div>
</div>
{team}''',
      ["(Tela escura. Respire e clique para a logo nascer.)",
       "“Bom dia! Meu nome é Otávio, e vim apresentar o Genus,",
       "…uma plataforma de RH com ponto por reconhecimento facial. Para explicar por que ela existe, preciso falar de um grupo enorme de empresas.”"],
      "0:00")

# ---------------------------------------------------------------- 1 mercado
slide("mercado", 3, f'''
<h1 data-in style="top:96px;font-size:66px">Um grupo <em>enorme</em> de empresas.</h1>
<div class="abs" style="left:130px;top:240px" data-step="1" data-fx="fade">
  <div class="num" style="font-size:330px;white-space:nowrap"><span data-count="3.8" data-dec="1" data-dur="1900">0</span></div>
  <div style="font-size:92px;font-weight:800;letter-spacing:-.035em;color:var(--lime);margin-top:-6px">milhões</div>
</div>
<div class="abs" data-step="2" style="left:130px;top:742px;font-size:46px;font-weight:600;line-height:1.3;letter-spacing:-.015em">de estabelecimentos com<br><b>1 a 19 vínculos formais</b></div>
<svg id="dots" viewBox="0 0 620 700"></svg>
<div class="abs" data-step="1" data-fx="fade" style="left:1180px;top:905px;font-size:21px;color:var(--faint);--d:1.4s">cada ponto = 10 mil estabelecimentos</div>
<div class="abs" data-step="3" data-fx="left" style="left:130px;top:900px"><span class="chip" style="background:var(--lime);color:var(--navy);border:0;font-weight:800">{icon("Scales")}Dispensados por lei do controle de jornada</span></div>
{src("Fonte: RAIS 2025, MTE.")}''',
      ["(Entrando no mercado.)",
       "“No Brasil, cerca de 3,8 milhões de estabelecimentos…",
       "…têm de 1 a 19 vínculos formais…",
       "…e são dispensados por lei do controle de jornada.”"],
      "0:15")

# ---------------------------------------------------------------- 2 necessidade
months = "".join(
    f'<div class="abs month glass" data-step="1" data-fx="pop" style="left:{130 + i * 169}px;top:470px;--d:{.35 + i * .09:.2f}s">mês {i + 1}<b>?</b></div>'
    for i in range(10))
tools = [("Table", "Planilhas", "fáceis de reescrever depois"), ("Notebook", "Papel", "folha de ponto à mão"),
         ("Clock", "Relógios mecânicos", "cartão e aparelho antigo")]
tools_html = "".join(
    f'<div class="tool glass" data-step="3" style="left:{130 + i * 580}px;--d:{i * .55:.2f}s">{icon(ic)}<div>{t}</div></div>'
    for i, (ic, t, d) in enumerate(tools))
slide("necessidade", 3, f'''
<h1 data-in>A lei dispensa.<br><em>A necessidade continua.</em></h1>
{months}
<div class="abs" data-step="2" style="left:130px;top:650px;font-size:38px;font-weight:600;color:#c9d6e8">Alegação de meses de horas extras: <b style="color:#fff">como mostrar a jornada de verdade?</b></div>
{tools_html}''',
      ["“Mas a necessidade continua:",
       "…se um funcionário alega meses de horas extras,",
       "…como o pequeno empresário mostra a jornada de verdade? Essa dispensa por lei, somada a essa necessidade, empurra muitos para…",
       "…planilhas, papel ou relógios mecânicos.” (os três entram sozinhos, em sequência)"],
      "0:30")

# ---------------------------------------------------------------- 3 comparativo
rows = [
    ("Fingerprint", "Relógio com digital e crachá", "R$ 1.549", "+ software", None, "tomada, rede, bobina e instalação", ""),
    ("ScanSmiley", "Relógio facial físico", "R$ 2.011", "+ software", None, "investimento alto em aparelho dedicado", ""),
    ("CreditCard", "Ahgora Pontoweb", "R$ 250", "/mês", 250, "pacote para até 30 pessoas", ""),
    ("CreditCard", "Pontotel", "até R$ 153", "/mês", 153, "pacote para até 10 pessoas", ""),
    (None, "Genus · só o relógio", "R$ 49", "/mês", 49, "usa o aparelho que a empresa já tem", "me"),
    (None, "Genus · plataforma completa", "R$ 119", "/mês", 119, "paga apenas os módulos que quiser", "me"),
]
steps_of = [1, 2, 3, 4, 6, 7]
rows_html = ""
for i, (ic, name, price, unit, v, prob, cls) in enumerate(rows):
    bar = f'<div class="bar"><i style="--w:{v / 250 * 100:.1f}%"></i></div>' if v else '<div class="bar hw"></div>'
    ico = icon(ic) if ic else mark(40, border=True)
    rows_html += (f'<div class="row {cls}" data-step="{steps_of[i]}" data-fx="left" style="top:{296 + i * 108 + (14 if i > 3 else 0)}px">'
                  f'<div class="nm">{ico}{name}</div><div class="pr">{price} <small>{unit}</small></div>{bar}<div class="pb">{prob}</div></div>')
seats = "".join(
    f'<div class="seat {"used" if i < 4 else ""}" style="left:{870 + (i % 6) * 150}px;top:{190 + (i // 6) * 140}px;transition-delay:{(i * .025 if i >= 4 else .9 + i * .12):.3f}s">{icon("User", "fill")}</div>'
    for i in range(30))
slide("comparativo", 7, f'''
<h1 data-in style="top:140px;font-size:66px">Uma empresa com <em>4 funcionários</em></h1>
<div class="colh" data-in style="top:256px;left:169px">Opção</div><div class="colh" data-in style="top:256px;left:669px">Custo</div>
<div class="colh" data-in style="top:256px;left:959px">Mensalidade &nbsp;·&nbsp; listrado = compra</div><div class="colh" data-in style="top:256px;left:1379px">Ponto principal</div>
{rows_html}
<div id="seats" data-step="5" data-until="6" data-fx="fade">
  <div class="abs" style="left:130px;top:280px;width:640px">
    <div style="font-size:70px;font-weight:800;line-height:1.1;letter-spacing:-.035em">O pequeno paga por um tamanho que <span class="hl">não tem.</span></div>
    <div style="font-size:30px;color:#c9d6e8;margin-top:44px;line-height:1.5">Pacote para até <b style="color:#fff">30 pessoas</b><br>Equipe real: <b class="hl">4 pessoas</b></div>
  </div>{seats}
</div>
{src("Preços publicados, acesso em 04/12/2026: revenda (PJ, SP), varejo, Ahgora (página possivelmente antiga) e Pontotel. Software dos relógios: licença à parte. Os pacotes não incluem necessariamente os mesmos recursos. Preços do Genus: proposta.")}''',
      ["“E por que não contratar uma solução? Fizemos o dever de casa. Vejam o que encontra uma empresa com quatro funcionários.",
       "O relógio com digital ou crachá exige comprar o aparelho, instalar, repor bobina e ainda pagar software.",
       "O facial físico é ainda mais caro.",
       "E os sistemas por assinatura cobram por pacotes…",
       "…de 10 ou 30 pessoas:",
       "…o pequeno paga por um tamanho que não tem.”",
       "(Gancho, sem pressa: “No Genus, só o relógio sai por 49 reais…)",
       "…e a plataforma completa, 119.”"],
      "0:50", "light")

# ---------------------------------------------------------------- 3a custo ao longo do tempo
HEAD = [4] * 4 + [9] * 4 + [14] * 4  # pessoas em cada um dos 12 meses


def acumulado(mensal):
    total, out = 0, [0]
    for n in HEAD:
        total += mensal(n)
        out.append(total)
    return out


def px(m):
    return 230 + m * 100


def py(v):
    return 890 - v * 590 / 3200




def licenca(n):
    """Licença RHiD (Control iD) na revenda Alfa Ponto: R$ 60/mês até 10; até 20, R$ 1.500/ano."""
    return 60 if n <= 10 else 1500 / 12


SERIES = [  # classe, passo, nome, valores por mês 0..12, ajuste vertical do rótulo
    ("hw1", 1, "Relógio facial + licença", [2011 + v for v in acumulado(licenca)], 16),
    ("hw2", 1, "Digital e crachá + licença", [1549 + v for v in acumulado(licenca)], -4),
    ("ahg", 2, "Ahgora", acumulado(lambda n: 250), -14),
    ("pon", 2, "Pontotel", acumulado(lambda n: 153 if n <= 10 else 279.23), 8),
    ("gr", 3, "Genus · só o ponto", acumulado(lambda n: 49 + 8 * max(0, n - 5)), 0),
]
assert [round(x[3][-1]) for x in SERIES] == [2991, 2529, 3000, 2341, 1004]


def brl(v):
    return f"R$ {round(v):,}".replace(",", ".")


g = "".join(f'<line class="grid" x1="230" x2="1430" y1="{py(v):.0f}" y2="{py(v):.0f}"/><text x="206" y="{py(v) + 7:.0f}" text-anchor="end">{brl(v)}</text>' for v in (0, 1000, 2000, 3000))
g += "".join(f'<text x="{px(m)}" y="924" text-anchor="middle">{m}</text>' for m in range(13))
for a, b, n in [(0, 4, 4), (4, 8, 9), (8, 12, 14)]:
    g += f'<rect x="{px(a) + 4}" y="942" width="392" height="42" rx="12" fill="#8aa9cf" fill-opacity="{.08 + n * .008:.2f}"/><text x="{(px(a) + px(b)) / 2}" y="970" text-anchor="middle" style="fill:#fff">{n} pessoas</text>'
g += '<text x="1456" y="924">meses</text>'
lines = ""
for cls, st, name, vals, dy in SERIES:
    d = "M" + "L".join(f"{px(m)} {py(v):.1f}" for m, v in enumerate(vals))
    y = py(vals[-1])
    lines += (f'<g class="serie {cls}" data-line="{st}"><path d="{d}" pathLength="1"/><circle cx="{px(0)}" cy="{py(vals[0]):.1f}" r="8"/>'
              f'<circle class="fim" cx="{px(12)}" cy="{y:.1f}" r="8"/>'
              f'<text class="fim" x="1456" y="{y + 8 + dy:.1f}"><tspan class="v">{brl(vals[-1])}</tspan><tspan dx="12">{name}</tspan></text></g>')
slide("tempo", 3, f'''
<h1 data-in style="top:96px;font-size:66px">Quanto custa <em>quando a empresa cresce?</em></h1>
<div class="abs" data-in style="left:130px;top:192px;font-size:28px;color:#c9d6e8;font-weight:600;--d:.15s">Gasto total acumulado em 12 meses, indo de 4 para 14 pessoas</div>
<svg class="chart linhas" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px">{g}{lines}</svg>
<div class="src" style="bottom:20px;font-size:16px;max-width:1700px">Relógios: aparelho + licença RHiD (Control iD), revenda Alfa Ponto: R$ 60/mês até 10 pessoas; até 20, R$ 1.500/ano. Pontotel: até R$ 153 (1 a 10) e até R$ 279,23 (11 a 20). Ahgora: R$ 250 (até 30). Genus (proposta): R$ 49 + R$ 8 por pessoa acima de 5. Acesso em 04/12/2026.</div>''',
      ["(Trecho novo, fala sugerida.) “E quanto custa quando a empresa cresce, de 4 para 14 pessoas em um ano?",
       "O relógio físico já começa lá em cima, com a compra do aparelho, e ainda soma a licença do software todo mês.",
       "As assinaturas acumulam mês a mês e saltam de faixa.",
       "No Genus, só o ponto soma cerca de mil reais no ano.”"],
      "1:35")

# ---------------------------------------------------------------- 4 agro
farms = "".join(
    f'<div class="farm {"no" if i < 7 else ""}" style="left:{i * 98}px"><div class="h">{icon("Barn")}</div>'
    f'<div class="w" style="transition-delay:{i * .08:.2f}s">{icon("WifiSlash" if i < 7 else "WifiHigh")}</div></div>'
    for i in range(10))
slide("agro", 4, f'''
{field(0.9)}
<h1 data-in style="top:84px;font-size:62px">E há um segundo cenário: <em>o campo.</em></h1>
<div class="abs" data-step="1" data-fx="fade" style="left:130px;top:210px">
  <div class="num" style="font-size:210px;white-space:nowrap"><span data-count="5.07" data-dec="2" data-dur="1800">0</span><span style="font-size:80px;color:var(--lime)"> milhões</span></div>
  <div style="font-size:36px;font-weight:600;color:#c9d6e8;margin-top:14px">de estabelecimentos agropecuários &nbsp;<span style="font-size:22px;color:var(--faint)">Censo Agro 2017</span></div>
</div>
<div class="abs" data-step="2" data-fx="fade" style="left:130px;top:535px;width:980px;height:150px">{farms}</div>
<div class="abs" data-step="2" style="left:130px;top:700px;display:flex;align-items:center;gap:30px;--d:.5s">
  <div class="num" style="font-size:110px;color:#e9a23b"><span data-count="71.8" data-dec="1">0</span>%</div>
  <div style="font-size:34px;font-weight:600;line-height:1.35">sem internet em 2017<br><span style="color:var(--faint);font-size:25px">cerca de 7 em cada 10</span></div>
</div>
<div class="abs glass" data-step="3" data-fx="right" style="left:1190px;top:455px;width:600px;height:520px;padding:44px 50px">
  <div style="font-size:23px;font-weight:700;color:var(--sky)">Entre os que empregam formalmente · RAIS 2025</div>
  <div class="num" style="font-size:112px;margin-top:30px"><span data-count="363" data-dec="0">0</span><span style="font-size:52px"> mil</span></div>
  <div style="font-size:27px;color:#c9d6e8;margin-top:6px">estabelecimentos com empregados</div>
  <div data-step="4" style="margin-top:30px;border-top:1px solid rgba(255,255,255,.14);padding-top:22px">
    <div class="num" style="font-size:78px;color:var(--lime)"><span data-count="1.8" data-dec="1">0</span><span style="font-size:40px"> milhão</span></div>
    <div style="font-size:27px;color:#c9d6e8">de vínculos</div></div>
</div>
{src("Fontes: IBGE, Atlas do espaço rural (Censo Agro 2017); RAIS 2025, MTE. São bases diferentes e não se cruzam.")}''',
      ["“E há um segundo cenário: o campo.",
       "O Brasil tem cerca de 5 milhões de estabelecimentos agropecuários,",
       "…e no Censo Agro de 2017, 7 em cada 10 não tinham internet.",
       "Entre os que empregam formalmente, são 363 mil estabelecimentos…",
       "…e 1,8 milhão de vínculos.”"],
      "1:55")

# ---------------------------------------------------------------- 5 solução
apps = "".join(f'<i class="{"g" if i == 5 else ""}"></i>' for i in range(24))
R = json.loads((MEDIA / "rosto.json").read_text())
P, (bx1, by1, bx2, by2) = R["pts"], R["box"]
mesh = "".join(f'M{P[a][0]} {P[a][1]}L{P[b][0]} {P[b][1]}' for a, b in R["edges"])
mesh = f'<path d="{mesh}"/>' + "".join(
    f'<circle cx="{x}" cy="{y}" r="2.1" style="--d:{.3 + (y - by1) / (by2 - by1) * 1.3:.2f}s"/>' for x, y in P)
X1, Y1, X2, Y2 = bx1 - 16, by1 - 26, bx2 + 16, by2 + 14
face = f'''<svg viewBox="0 0 394 854" preserveAspectRatio="xMidYMid slice">
 <defs><linearGradient id="sombra" x1="0" y1="0" x2="0" y2="1"><stop offset=".62" stop-color="#081a33" stop-opacity="0"/><stop offset=".88" stop-color="#081a33" stop-opacity=".96"/></linearGradient></defs>
 <image href="{img("rosto")}" width="394" height="854" preserveAspectRatio="xMidYMid slice"/>
 <rect width="394" height="854" fill="url(#sombra)"/>
 <g class="mesh">{mesh}</g>
 <g fill="none" stroke="#dbff00" stroke-width="5" stroke-linecap="round"><path d="M{X1} {Y1 + 34}V{Y1}H{X1 + 34}M{X2} {Y1 + 34}V{Y1}H{X2 - 34}M{X1} {Y2 - 34}V{Y2}H{X1 + 34}M{X2} {Y2 - 34}V{Y2}H{X2 - 34}"/></g>
 <text x="197" y="762" text-anchor="middle" font-family="Manrope" font-weight="700" font-size="23" fill="#fff">Verificando prova de vida</text>
 <text x="197" y="806" text-anchor="middle" font-family="Manrope" font-size="13" fill="#c9d6e8">imagem demonstrativa</text></svg>'''


def mini(w, h, radius):
    return f'<div class="device" style="left:0;top:0;width:{w}px;height:{h}px;border-radius:{radius}px"><div class="screen" style="left:12px;top:12px;width:{w - 30}px;height:{h - 30}px;border-radius:{max(radius - 12, 6)}px;">{kiosk_wide(min((w - 30) / 500, (h - 30) / 330))}</div></div>'


def kiosk_wide(k):
    return f'''<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) scale({k:.2f});width:440px;text-align:center;color:#111c2b">
 <div style="display:flex;justify-content:center;gap:14px;align-items:center;font-size:40px;font-weight:800;letter-spacing:-.03em">{mark(46)}Genus</div>
 <div style="font:800 84px/1 ui-monospace,Consolas,monospace;margin:28px 0 30px">10:00</div>
 <div style="background:#102c50;color:#fff;border-radius:18px;padding:22px;font-size:27px;font-weight:700">Registrar ponto</div></div>'''


slide("solucao", 5, f'''
<div class="pulse"></div><div class="pulse p2"></div>
<div class="cap" data-in data-gone="1" style="top:300px"><h2>Para esses dois públicos, <span class="hl">o Genus.</span></h2><p>Um ponto por reconhecimento facial extremamente flexível.</p></div>
<div class="cap" data-step="1" data-until="2" style="top:330px"><h2>O celular vira <span class="hl">relógio de ponto.</span></h2><p>Sem aparelho dedicado, sem bobina.</p></div>
<div class="cap" data-step="3" data-until="4" style="top:330px"><h2>Há uma <span class="hl">pessoa real</span> diante da câmera?</h2><p>O sistema confere antes de reconhecer.</p></div>
<div class="cap" data-step="4" style="top:330px"><h2>Rosto reconhecido,<br><span class="hl">ponto registrado.</span></h2></div>
<div class="abs" data-step="5" data-fx="right" style="left:1280px;top:430px;width:520px">
  <div style="font-size:130px;color:var(--lime)">{icon("WifiSlash")}</div>
  <div style="font-size:48px;font-weight:800;letter-spacing:-.025em;line-height:1.15;margin-top:24px">Reconhecimento<br>sem internet</div>
  <div style="margin-top:26px"><span class="chip">{icon("CheckCircle")}já testado</span></div>
</div>
<div class="device" id="phone"><div class="island"></div><div class="screen">
  <div class="apps">{apps}</div>
  <img class="home" src="{img('totem-home')}" alt="">
  <div class="scan">{face}<div class="beam" style="--a:{Y1 + 8:.0f}px;--b:{Y2 - 8:.0f}px;left:{X1:.0f}px;right:{394 - X2:.0f}px"></div></div>
  <img class="done" src="{img('totem-done')}" alt="">
</div></div>
<div class="dv" style="left:640px;top:330px;width:380px;height:600px;--d:.15s">{mini(380, 520, 38)}<label style="top:545px">Tablet</label></div>
<div class="dv" style="left:1075px;top:480px;width:380px;height:450px;--d:.3s">{mini(380, 252, 18)}<div style="position:absolute;left:-30px;top:252px;width:440px;height:16px;border-radius:3px 3px 20px 20px;background:#41597a"></div><label style="top:395px">Notebook</label></div>
<div class="dv" style="left:1500px;top:410px;width:350px;height:520px;--d:.45s">{mini(350, 270, 16)}<div style="position:absolute;left:150px;top:270px;width:50px;height:76px;background:#2b405e"></div><div style="position:absolute;left:100px;top:342px;width:150px;height:12px;border-radius:8px;background:#41597a"></div><div style="position:absolute;left:151px;top:-34px;width:48px;height:34px;border-radius:12px 12px 0 0;background:#2b405e"><div style="margin:9px auto;width:14px;height:14px;border-radius:50%;background:#dbff00"></div></div><label style="top:465px">Computador com câmera</label></div>
<div class="abs" data-step="2" data-until="3" data-fx="fade" style="left:640px;top:200px;width:1200px"><div style="font-size:58px;font-weight:800;letter-spacing:-.03em">Roda no que a empresa <span class="hl">já tem.</span></div></div>
''',
      ["“Para esses dois públicos desenvolvemos o Genus: um ponto por reconhecimento facial extremamente flexível,",
       "(O celular se transforma.)",
       "…que roda em celular, tablet, notebook ou computador com câmera.",
       "O sistema confere se há uma pessoa real diante da câmera,",
       "(Ponto registrado.)",
       "…e o reconhecimento sem internet já foi testado.”"],
      "2:20")

# ---------------------------------------------------------------- 6 registro
blocks = ""
for i, (t, h1, h2, x) in enumerate([("06:58", "9f3a…c21e", "—", 130), ("11:02", "47bd…08aa", "9f3a…c21e", 700), ("12:01", "c6e0…5b92", "47bd…08aa", 1270)]):
    blocks += (f'<div class="abs block glass {"mid" if i == 1 else ""}" data-step="1" data-fx="right" style="left:{x + (40 if i else 0) * 0}px;--d:{i * .35:.2f}s">'
               f'<div class="n">Marcação · NSR {i + 1:09d}</div><div class="v">{t}</div><div class="hash">hash <b>{h1}</b><br>anterior {h2}</div></div>')
links = "".join(f'<div class="link" style="left:{x}px;--d:{.5 + i * .35:.2f}s"></div>' for i, x in enumerate([575, 1145]))
links = '<div class="link" style="left:570px;width:130px;--d:.55s"></div><div class="link" style="left:1140px;width:130px;--d:.9s"></div>'
slide("registro", 3, f'''
<h1 data-in>Projetado desde a base para atender<br>às exigências da <em>Portaria 671</em></h1>
{blocks}{links}
<div class="abs" data-step="2" style="left:130px;top:748px;--d:.5s;display:flex;gap:24px">
  <span class="chip">{icon("PencilSimpleSlash")}Nenhuma marcação é editada</span><span class="chip">{icon("Prohibit")}Nenhuma é apagada</span></div>
<div class="abs glass" data-step="3" style="left:130px;top:848px;width:1580px;height:164px;display:flex;align-items:center;gap:38px;padding:0 44px;font-size:36px;font-weight:700">
  <svg class="lock" viewBox="0 0 64 76" width="104" height="124"><circle class="onda" cx="32" cy="52" r="26"/><path class="haste" d="M18 52V24a14 14 0 0 1 28 0v14"/><g class="corpo"><rect x="7" y="34" width="50" height="38" rx="10"/><circle cx="32" cy="50" r="5.5"/><rect x="29.5" y="52" width="5" height="11" rx="2.5"/></g></svg>
  <div>Biometria criptografada <span class="hl">no envio</span> e <span class="hl">no armazenamento</span></div></div>
<div class="src" style="bottom:20px">Horários e hashes ilustrativos.</div>''',
      ["“Ele foi projetado desde a base para atender às exigências da Portaria 671:",
       "…cada marcação recebe numeração sequencial e hash encadeado,",
       "…e nenhuma pode ser apagada ou editada.",
       "A biometria é criptografada no envio e no armazenamento.”"],
      "2:45")

# ---------------------------------------------------------------- 7 plataforma
mods = [("CalendarCheck", "Escalas e apuração", "jornada calculada", "rh-apuracao"),
        ("HourglassMedium", "Banco de horas", "saldo, ajustes e abonos", "rh-banco-horas"),
        ("SunHorizon", "Férias", "programação e saldo", "rh-ferias"),
        ("LockSimple", "Espelho e fechamento", "o mês fechado", "rh-fechamento"),
        ("FirstAidKit", "Atestados", "análise de sinais de fraude", "rh-atestados")]
mods_html = "".join(
    f'<div class="mod glass" data-step="{i + 2}" data-fx="left" style="top:{330 + i * 118}px">{icon(ic)}<div>{t}<small>{d}</small></div><div class="sw"></div></div>'
    for i, (ic, t, d, _) in enumerate(mods))
shots = "".join(f'<img class="shot" data-shot="{i + 1 if i else "0,1"}" src="{img(n)}" alt="">'
                for i, n in enumerate(["rh-home"] + [m[3] for m in mods]))
slide("plataforma", 7, f'''
<h1 data-in>O Genus não é só o relógio.</h1>
<div class="abs" data-step="1" style="left:130px;top:250px;font-size:34px;font-weight:600;color:var(--lime)">É uma plataforma modular de RH.</div>
{mods_html}
<div class="laptop" data-in style="--d:.25s"><div class="lid"><div class="screen">{shots}</div></div><div class="base"></div></div>
<div class="abs" data-step="7" data-fx="pop" style="left:1030px;top:984px"><span class="chip" style="background:var(--lime);color:var(--navy);border:0;font-weight:800">{icon("ToggleRight")}Cada estabelecimento ativa o que precisa</span></div>
<div class="src" style="bottom:22px">Telas reais do portal em modo de demonstração, com dados fictícios.</div>''',
      ["“E o Genus não é só o relógio.",
       "É uma plataforma modular de RH:",
       "…escalas e apuração da jornada,",
       "…banco de horas,",
       "…férias,",
       "…espelho e fechamento do mês,",
       "…e atestados com análise de sinais de fraude.",
       "Cada estabelecimento ativa o que precisa.”"],
      "3:00")

# ---------------------------------------------------------------- 8 piloto
cards = [("Plugs", "Piloto implantado", 1, ""), ("Handshake", "Ajudamos na implementação", 1, ""), ("SealCheck", "O cliente aprovou", 2, "ok")]
cards_html = "".join(f'<div class="stepc {c}" data-step="{st}" style="left:{130 + i * 570}px;top:600px;--d:{.45 if i == 1 else 0}s">{icon(ic)}<br><b>{t}</b></div>' for i, (ic, t, st, c) in enumerate(cards))
slide("piloto", 2, f'''
<img class="abs" data-in src="{png("montengel")}" alt="Montengel Engenharia e Comércio" style="left:420px;top:180px;width:1080px">
{cards_html}''',
      ["“Implantamos um piloto na Montengel Energia Solar,",
       "…ajudamos na implementação, (os dois cartões entram em sequência)",
       "…e o cliente aprovou."],
      "3:20", "light")

# ---------------------------------------------------------------- 8b depoimento
slide("depoimento", 3, f'''
<div class="abs aspas" data-in style="top:100px">“</div>
<div class="abs fala" data-in style="top:140px;--d:.2s">Tínhamos uma dificuldade em controlar os apontamentos da equipe que trabalha fora da base da empresa, <mark>principalmente em locais sem acesso à internet.</mark></div>
<div class="abs fala" data-step="1" style="top:386px">A ferramenta Genus veio para facilitar esse processo e resolver essa necessidade de forma prática e eficiente. <mark>Nossa equipe ficou muito satisfeita com a solução,</mark> que trouxe mais facilidade e agilidade para o nosso dia a dia.</div>
<div class="abs fala" data-step="2" style="top:640px">Agradecemos pelo desenvolvimento e por atender tão bem à nossa necessidade!</div>
<div class="abs" data-in style="left:250px;top:792px;display:flex;align-items:center;gap:36px;--d:.4s"><img src="{png("montengel")}" alt="Montengel" style="width:330px"><span style="font-size:23px;color:var(--muted);font-weight:600;border-left:2px solid var(--line);padding-left:36px">Mensagem do cliente</span></div>
<div class="abs" data-step="3" style="left:130px;top:918px;width:1660px;padding:22px 38px;border-radius:20px;background:var(--amber-bg);color:var(--amber);font-size:26px;font-weight:600;line-height:1.5;display:flex;gap:26px;align-items:center">
  <div style="font-size:50px">{icon("Info")}</div><div>Ainda sem volume suficiente de batidas dos colaboradores reais.<br><b>A seguir: testes com voluntários e benchmarks de carga.</b></div></div>''',
      ["(Fala sugerida.) “Nas palavras deles: a dificuldade era controlar a equipe fora da base, principalmente sem internet.",
       "E a equipe ficou muito satisfeita com a solução.”",
       "(Deixe a banca ler o agradecimento.)",
       "“Ainda não temos dados suficientes de batidas com os colaboradores reais da empresa. Por isso, as projeções a seguir usam testes com voluntários e benchmarks de carga.”"],
      "3:30", "light")


# ---------------------------------------------------------------- 9 vazão
def bars(cls, data, x0, w, gap, vmax, H, top_i, fmt, labels, inside=False):
    out = ""
    for i, v in enumerate(data):
        h = v / vmax * H
        x = x0 + i * (w + gap)
        out += (f'<rect class="col {"top" if i == top_i else ""}" x="{x}" y="{H - h:.1f}" width="{w}" height="{h:.1f}" rx="10" style="--d:{i * .14:.2f}s"/>'
                f'<g class="lbl" style="--d:{i * .14:.2f}s"><text class="val" x="{x + w / 2}" y="{H - h + 52 if inside else H - h - 18:.1f}" text-anchor="middle">{fmt(v)}</text></g>'
                f'<text x="{x + w / 2}" y="{H + 40}" text-anchor="middle">{labels[i]}</text>')
    return out


c1 = bars("c1", [13.0, 17.1, 17.7, 16.8], 30, 130, 50, 20, 420, 2, lambda v: f"{v:.1f}".replace(".", ","), ["1", "4", "8", "16"])
slide("vazao", 2, f'''
<h1 data-in>Um único <em>processador virtual.</em></h1>
<div class="abs" data-step="1" data-fx="fade" style="left:130px;top:340px">
  <div class="num" style="font-size:250px;white-space:nowrap"><span data-count="17.7" data-dec="1" data-dur="1700">0</span></div>
  <div style="font-size:46px;font-weight:700;color:var(--lime)">reconhecimentos por segundo</div></div>
<div class="abs glass" data-step="2" style="left:130px;top:710px;width:720px;padding:30px 40px">
  <div class="num" style="font-size:96px;white-space:nowrap">~<span data-count="1063" data-dec="0">0</span><span style="font-size:40px"> por minuto</span></div>
  <div style="margin-top:16px"><span class="tag">PROJEÇÃO a partir do pico medido</span></div></div>
<svg class="chart c1" viewBox="0 0 780 470" style="left:1020px;top:420px;width:780px;height:470px">
  <line class="grid" x1="0" x2="780" y1="420" y2="420"/><line class="grid" x1="0" x2="780" y1="210" y2="210"/><line class="grid" x1="0" x2="780" y1="0" y2="0"/>{c1}</svg>
<div class="abs" data-in style="left:1020px;top:340px;font-size:24px;font-weight:700;color:#c9d6e8">Reconhecimentos/s por requisições simultâneas</div>
{src("Benchmark próprio do motor facial, 29/10/2026 · 1 vCPU (AMD EPYC 9354P) · base de 50 pessoas · não inclui o caminho completo do produto.")}''',
      ["“E o resultado foi forte. Em um servidor com um único processador virtual,",
       "…chegamos a 17,7 reconhecimentos por segundo,",
       "…o que projeta mais de mil por minuto."],
      "3:45")

# ---------------------------------------------------------------- 9b rajada
slide("rajada", 2, f'''
<h1 data-in>Mil requisições <em>de uma vez.</em></h1>
<svg id="burst" viewBox="0 0 1090 600"></svg>
<div class="abs" data-step="2" data-fx="right" style="left:1300px;top:420px">
  <div class="num" style="font-size:190px;color:var(--lime)"><span data-count="1000" data-dec="0" data-dur="1400">0</span></div>
  <div style="font-size:52px;font-weight:800;letter-spacing:-.02em">de 1.000<br>processadas</div></div>
<div class="abs" data-step="1" data-until="2" data-fx="right" style="left:1300px;top:500px;font-size:40px;font-weight:700;line-height:1.35">1.000 requisições<br><span style="color:var(--sky)">enviadas juntas</span></div>
{src("Cada quadrado é uma requisição. Todas respondidas, com timeout de 180 s, em cerca de 79 s. Base de 50 pessoas, 1 vCPU.")}''',
      ["(Pausa curta.)",
       "Enviamos mil requisições de uma vez,",
       "…e todas foram processadas."],
      "3:58")

# ---------------------------------------------------------------- 9c latência
c3 = bars("c3", [67, 92, 83, 101], 40, 170, 70, 120, 440, -1, lambda v: f"{v} ms", ["1 pessoa", "50 pessoas", "100 pessoas", "240 pessoas"], inside=True)
y100 = 440 - 100 / 120 * 440
slide("latencia", 3, f'''
<h1 data-in>Um <em>décimo de segundo</em> ou perto disso.</h1>
<div class="abs" data-step="1" data-fx="fade" style="left:130px;top:360px">
  <div class="num" style="font-size:150px;white-space:nowrap"><span data-count="67" data-dec="0">0</span><span style="color:var(--faint);font-size:64px"> a </span><span data-count="101" data-dec="0">0</span></div>
  <div style="font-size:44px;font-weight:700;color:var(--lime)">milissegundos</div>
  <div style="font-size:26px;color:#c9d6e8;margin-top:16px">tempo mediano · bases de 1 a 240 pessoas</div></div>
<svg class="chart c3" viewBox="0 0 960 490" style="left:850px;top:370px;width:960px;height:490px">
  <line class="grid" x1="0" x2="960" y1="440" y2="440"/>{c3}
  <line class="ref" x1="0" x2="960" y1="{y100:.1f}" y2="{y100:.1f}"/><text class="reft" x="0" y="{y100 - 14:.1f}" style="fill:#dbff00">100 ms</text></svg>
<div class="abs" data-step="3" style="left:130px;top:760px"><span class="chip" style="font-size:30px;padding:22px 34px">{icon("ShieldCheck")}Fraudes barradas nos nossos testes</span></div>
<div class="abs" data-step="3" data-fx="fade" style="left:130px;top:915px;display:flex;gap:64px;font-size:30px;font-weight:800;--d:.4s">
  <span>17,7/s</span><span>~1.063/min <small style="font-size:19px;color:var(--sky)">projeção</small></span><span>1.000 de 1.000 processadas</span><span class="hl">67 a 101 ms</span></div>
{src("p50 no cliente, uma requisição por vez (30 por ponto), 29/10/2026. Amostra pequena: a oscilação entre 50 e 100 pessoas é ruído.")}''',
      ["Com bases de 1 a 240 pessoas,",
       "…o tempo mediano ficou em torno…",
       "…de um décimo de segundo ou menos.",
       "Nos nossos testes, as tentativas de fraude foram barradas.”"],
      "4:08")

# ---------------------------------------------------------------- 10 planos
plans = [("CalendarCheck", "Escalas e apuração", "escalas, feriados e cálculo da jornada", 20),
         ("HourglassMedium", "Banco de horas", "saldo, ajustes e abonos", 15),
         ("SunHorizon", "Férias e fechamento", "férias, espelho e fechamento do mês", 15),
         ("FirstAidKit", "Atestados", "envio e análise de sinais de fraude", 20)]
plans_html = "".join(f'<div class="plan" data-step="{3 + i}" data-fx="left" style="top:{474 + i * 106}px">{icon(ic)}<div><b>+ {t}</b><span>{d}</span></div><div class="p">+ R$ {v}</div></div>'
                     for i, (ic, t, d, v) in enumerate(plans))
slide("planos", 8, f'''
<h1 data-in style="top:140px;font-size:66px">Comece pelo ponto. <em>Some o que precisar.</em></h1>
<div class="abs" data-in data-gone="1" style="--d:.4s;left:130px;top:440px;width:1000px">
  <div style="font-size:34px;color:var(--muted);font-weight:600">Assinaturas para uma empresa pequena</div>
  <div class="num" style="font-size:170px;margin-top:26px;color:var(--steel);white-space:nowrap">~R$ 150<span style="font-size:70px"> a </span>250</div></div>
<div class="plan base" data-step="1" style="top:330px">{mark(56, border=True)}<div><b>Relógio · até 5 funcionários</b><span>registro de ponto facial e cadastro dos funcionários</span></div><div class="p">R$ 49</div></div>
<div class="abs" data-step="2" data-until="3" data-fx="fade" style="left:130px;top:490px;font-size:36px;font-weight:700;color:var(--amber);width:1000px;line-height:1.5">É apenas o relógio de ponto:<br>sem escalas, banco de horas ou outros recursos de RH.</div>
{plans_html}
<div class="plan" data-step="8" style="top:906px;height:74px;border-style:dashed;background:transparent">{icon("UserPlus")}<b>Acima de 5 funcionários</b><div class="p">+ R$ 8 <span>cada</span></div></div>
<div class="total" data-step="1" data-fx="right" style="height:650px">
  <div class="lab"><span data-plan-label>Plano Relógio</span></div>
  <div class="num val"><small>R$ </small><span id="total">49</span></div>
  <div style="font-size:34px;font-weight:600;color:#c9d6e8">por mês</div>
  <div class="meter"><i style="flex:49"></i><i style="flex:20"></i><i style="flex:15"></i><i style="flex:15"></i><i style="flex:20"></i></div>
  <div data-step="7" data-fx="pop" style="margin-top:56px;font-size:36px;font-weight:800;background:var(--lime);color:var(--navy);display:inline-block;padding:16px 30px;border-radius:99px">Plataforma completa</div>
</div>
<div class="src" style="bottom:26px">Preços propostos, para até 5 funcionários.</div>''',
      ["“Enquanto sistemas por assinatura cobram de cerca de 150 a 250 reais de uma empresa pequena,",
       "…no Genus ela começa pagando 49 reais para até 5 funcionários.",
       "Esse plano é apenas o relógio de ponto: não inclui escalas, banco de horas nem os outros recursos de RH.",
       "Eles são módulos, contratados conforme a necessidade… (escalas)",
       "(banco de horas)",
       "(férias e fechamento)",
       "(atestados)",
       "…e a plataforma completa sai por 119 reais.",
       "Acima de 5, são 8 reais por funcionário.”"],
      "4:18", "light")

# ---------------------------------------------------------------- 11 economia x risco
slide("risco", 4, f'''
<h1 data-in data-gone="2" style="top:120px;font-size:70px">E quanto isso <em>economiza?</em></h1>
<div class="grp" data-step="1" data-until="2" data-fx="fade">
  <div class="abs" style="left:130px;top:300px;font-size:44px;font-weight:600;color:#c9d6e8">Só o ponto, frente ao preço publicado pela Pontotel</div>
  <div class="abs num" style="left:130px;top:420px;font-size:250px;white-space:nowrap"><span style="font-size:100px">~R$ </span><span data-count="1250" data-dec="0">0</span></div>
  <div class="abs" style="left:130px;top:690px;font-size:56px;font-weight:800;color:var(--lime)">de economia por ano</div>
  <div class="abs" style="left:130px;top:820px;font-size:30px;color:var(--faint)">(R$ 153 − R$ 49) × 12 meses</div>
</div>
<div class="grp" data-step="2" data-fx="fade">
  <h1 style="top:150px;font-size:70px">Agora comparem com <em>o risco.</em></h1>
  <div class="abs" style="left:130px;top:320px;width:620px;font-size:34px;line-height:1.6;color:#c9d6e8">1 funcionário<br>salário de <b style="color:#fff">R$ 2.000</b><br><b style="color:#fff">1 hora extra por dia</b><br>durante <b style="color:#fff">2 anos</b></div>
  <div class="abs" style="left:130px;bottom:149px;width:1660px;height:2px;background:rgba(255,255,255,.25)"></div>
</div>
<div class="grp" data-step="3" data-fx="fade">
  <div class="vbar" style="left:920px;height:530px;background:#e9a23b"></div>
  <div class="abs num" style="left:850px;width:410px;text-align:center;bottom:710px;font-size:92px;white-space:nowrap"><span style="font-size:44px">~R$ </span><span data-count="7200" data-dec="0">0</span></div>
  <div class="abs" style="left:850px;width:410px;text-align:center;top:946px;font-size:25px;font-weight:700">Horas extras cobradas, sem reflexos</div>
</div>
<div class="grp" data-step="4" data-fx="fade">
  <div class="vbar" style="left:1420px;height:210px;background:var(--lime)"></div>
  <div class="abs num" style="left:1340px;width:430px;text-align:center;bottom:390px;font-size:92px;white-space:nowrap;color:var(--lime)"><span style="font-size:44px">&lt; R$ </span><span data-count="2900" data-dec="0">0</span></div>
  <div class="abs" style="left:1340px;width:430px;text-align:center;top:946px;font-size:25px;font-weight:700">Genus completo, mesmos 2 anos</div>
</div>
<div class="src" style="bottom:28px">Cenário: R$ 2.000 ÷ 220 h, + 50%, 22 dias por mês, 24 meses. Genus: R$ 119 × 24 = R$ 2.856. Os pacotes não incluem necessariamente os mesmos recursos.</div>''',
      ["(Vire para a conta.)",
       "“Para quatro pessoas, quem precisa só do ponto economiza cerca de 1.250 reais por ano frente ao preço publicado pela Pontotel.",
       "Agora comparem com o risco: um único funcionário, com salário de 2 mil reais, cobrando uma hora extra por dia durante dois anos,",
       "…representa cerca de 7.200 reais, sem os reflexos.",
       "O Genus completo, no mesmo período, custa menos de 2.900.”"],
      "4:38")

# ---------------------------------------------------------------- 12 meta
clis = "".join(f'<div class="cli" style="left:{130 + (i % 6) * 134}px;top:{390 + (i // 6) * 118 - 20}px;width:106px;height:98px;--d:{i * .05:.2f}s">{icon("Buildings")}</div>' for i in range(30))
slide("meta", 2, f'''
<h1 data-in>Meta: <em>30 clientes em 12 meses</em></h1>
{clis}
<div class="abs" data-step="2" data-fx="right" style="left:1050px;top:400px">
  <div class="num" style="font-size:200px;white-space:nowrap"><span style="font-size:76px">~R$ </span><span data-count="54" data-dec="0">0</span><span style="font-size:76px"> mil</span></div>
  <div style="font-size:48px;font-weight:800;color:var(--lime);margin-top:6px">por ano</div>
  <div style="font-size:30px;color:#c9d6e8;margin-top:26px">30 clientes × mensalidade média de R$ 150 × 12</div>
  <div style="margin-top:36px"><span class="tag">META · projeção, não é receita realizada</span></div>
</div>''',
      ["“Nossa meta é chegar a…",
       "…30 clientes em 12 meses,",
       "…cerca de 54 mil reais por ano com mensalidade média de 150.”"],
      "4:58")

# ---------------------------------------------------------------- 13 time
people = [("time-otavio", "Otávio Vinícius", "Full Stack"), ("time-lucas", "Lucas Gomes", "Full Stack"), ("time-igor", "Igor Delfino", "Full Stack")]
ppl = "".join(f'<div class="abs person glass" data-step="{i + 1}" style="left:{130 + i * 570}px"><img class="foto" src="{img(f)}" alt=""><b>{n}</b><span>{r}</span></div>' for i, (f, n, r) in enumerate(people))
slide("time", 5, f'''
<h1 data-in style="top:100px">Três desenvolvedores.</h1>
{ppl}
<div class="abs" data-step="4" data-until="5" style="left:130px;top:790px;font-size:52px;font-weight:800;letter-spacing:-.02em">O desenvolvimento <span class="hl">nós queremos tocar.</span></div>
<div class="abs" data-step="5" style="left:130px;top:760px;display:flex;align-items:center;gap:30px;font-size:36px;font-weight:700">
  <span>Com a <b class="hl">Mestres da Web</b>, buscamos</span>
  <span class="chip" style="background:var(--lime);color:var(--navy);border:0;font-size:38px;font-weight:800">{icon("Megaphone")}Vendas</span>
  <span class="chip" style="background:var(--lime);color:var(--navy);border:0;font-size:38px;font-weight:800">{icon("HardDrives")}Infraestrutura</span></div>
<div class="abs" data-step="5" style="--d:1.3s;left:130px;top:900px;font-size:38px;color:#c9d6e8;font-weight:600">para levar o Genus a quem hoje não tem controle nenhum.</div>''',
      ["“Somos três desenvolvedores full stack:",
       "…eu,",
       "…Lucas Gomes",
       "…e Igor Delfino.",
       "O desenvolvimento nós queremos tocar.",
       "Com a Mestres da Web, buscamos vendas e infraestrutura para levar o Genus a quem hoje não tem controle nenhum.”",
       ],
      "5:08")

# ---------------------------------------------------------------- 14 fim
slide("obrigado", 0, f'''
<div class="playbox" data-play="0">
  <div class="dawn"></div>{field()}
  {logo(left=610, top=300, width=700)}
</div>
<div class="abs" data-in style="left:0;width:1920px;top:600px;text-align:center;--d:2.3s">
  <div style="font-size:110px;font-weight:800;letter-spacing:-.04em">Obrigado.</div></div>''',
      ["“Obrigado.”  (Fim. Para perguntas, tecle Q e depois o número.)"],
      "5:28")

MAIN = len(S)

# ---------------------------------------------------------------- apoio
QA = [
    ("“As mil de uma vez responderam rápido?”", "<strong>Não.</strong> Todas foram respondidas em cerca de <strong>79 segundos</strong>, com espera mediana de <strong>62 segundos</strong>. Foram <strong>915 identificações</strong>; as outras 85 não passaram na prova de vida ou não tinham rosto detectado."),
    ("“Já gera o AFD e o comprovante?”", "<strong>Ainda não.</strong> São próximas entregas, junto com o AEJ e a assinatura digital."),
    ("“O offline já está no produto?”", "O reconhecimento <strong>foi testado</strong>; a integração é a <strong>próxima etapa</strong>."),
    ("“Dá para bater por digital ou crachá?”", "Dá, <strong>com relógio físico</strong>. Mas é preciso comprar o aparelho, instalar, repor bobina e pagar software."),
    ("“Sem obrigação de ponto, quem prova a hora extra?”", "<strong>Em regra, o funcionário.</strong> Mesmo assim, sem registro a discussão fica nas testemunhas."),
    ("“E a Pontotel?”", "É uma referência e também atende com tablet coletivo e facial. <strong>Começamos por quem é pequeno demais para os pacotes atuais.</strong>"),
]
for i, (q, a) in enumerate(QA):
    slide(f"qa{i + 1}", 0, f'<h1 data-in style="top:200px">{q}</h1><div class="a" data-in style="--d:.2s">{a}</div>{mark(44, cls="mark")}',
          ["Slide de apoio. Q = próxima pergunta · número = ir direto · Esc = voltar ao Obrigado."], "apoio", "qa")
