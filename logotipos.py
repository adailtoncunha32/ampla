"""Gera as 10 propostas de logótipo da AMPLA (SVG com letras em curvas) e a página /logotipos/.
Uso: python logotipos.py PASTA_DAS_FONTES   (precisa de: pip install fonttools uharfbuzz)"""
import math
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTES = Path(sys.argv[1])
SAIDA = Path(__file__).parent / "logotipos"
SAIDA.mkdir(exist_ok=True)
TEMAS = {  # I texto, B azul, L azul claro, T descritivo, Q laranja, V verde, N disco; 1/2/3 = claro/escuro dos degradês
    "claro": dict(I="#0B2550", B="#0B5FFF", L="#4C97FF", T="#44536B", Q="#FF7A1A", V="#4FA52E", N="#0B2550",
                  Q1="#FFB25C", Q2="#F26A0C", V1="#8CC63F", V2="#2C8A2C", B1="#69B4FF", B2="#0A44B8"),
    "escuro": dict(I="#FFFFFF", B="#3D87FF", L="#8BBCFF", T="#C3CEDF", Q="#FF8A33", V="#62B83B", N="#0B2550",
                   Q1="#FFC27A", Q2="#FF7A1A", V1="#9AD24A", V2="#3C9E36", B1="#9BD0FF", B2="#2A74F0"),
    "branco": dict.fromkeys(["I", "B", "L", "T", "Q", "V", "Q1", "Q2", "V1", "V2", "B1", "B2"], "#FFFFFF") | {"N": "none"},
}
TAG = "Climatização e Tecnologia"
_c = {}


def fonte(nome):
    if nome not in _c:
        f = FONTES / f"{nome}.ttf"
        _c[nome] = (TTFont(f), hb.Font(hb.Face(f.read_bytes())))
    return _c[nome]


def glifos(txt, nome, esp):
    """Lista (nome do glifo, x) em unidades da fonte e largura total, com kerning."""
    tt, hf = fonte(nome)
    buf = hb.Buffer(); buf.add_str(txt); buf.guess_segment_properties(); hb.shape(hf, buf)
    x, out = 0, []
    for i, p in zip(buf.glyph_infos, buf.glyph_positions):
        out.append((tt.getGlyphName(i.codepoint), x + p.x_offset, p.x_advance))
        x += p.x_advance + esp
    return out, x - esp


def texto(txt, nome, x, y, tam=None, larg=None, esp=0.0, cor="{I}", meio=False):
    """Texto em curvas. esp em em. Com larg, o tamanho ajusta-se à largura."""
    tt, _ = fonte(nome); u = tt["head"].unitsPerEm
    g, w = glifos(txt, nome, esp * u)
    k = (larg / w) if larg else tam / u
    if meio:
        x -= w * k / 2
    gs = tt.getGlyphSet(); pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    for n, gx, _a in g:
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, x + gx * k, y)))
    return f'<path fill="{cor}" d="{pen.getCommands()}"/>', w * k


def arco(txt, nome, tam, raio, cx, cy, esp, baixo=False, cor="#000"):
    """Texto em curvas ao longo de um círculo."""
    tt, _ = fonte(nome); u = tt["head"].unitsPerEm; k = tam / u
    g, w = glifos(txt, nome, esp * u); gs = tt.getGlyphSet(); d = ""
    for n, gx, av in g:
        a = ((gx + av / 2 - w / 2) * k) / raio
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}")
        c, s = math.cos(a), math.sin(a)
        if baixo:
            c, s = math.cos(-a), math.sin(-a); px, py = cx + raio * math.sin(a), cy + raio * math.cos(a)
        else:
            px, py = cx + raio * math.sin(a), cy - raio * math.cos(a)
        gs[n].draw(TransformPen(TransformPen(pen, (c, s, -s, c, px, py)), (k, 0, 0, -k, -av / 2 * k, 0)))
        d += pen.getCommands()
    return f'<path fill="{cor}" d="{d}"/>'


def rodar(txt, angs):
    return "".join(f'<g transform="rotate({a} 50 50)">{txt}</g>' for a in angs)


ST = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
# ------------------------------------------------------------------ símbolos (caixa 100 x 100)
s_sopro = (f'<mask id="m1" maskUnits="userSpaceOnUse" x="-10" y="-10" width="130" height="120"><rect x="-10" y="-10" width="130" height="120" fill="#fff"/>'
           f'<path d="M30 66C42 50 54 54 64 62S86 72 99 56" {ST} stroke="#000" stroke-width="20"/></mask>'
           f'<path mask="url(#m1)" d="M11 90L47 13L83 90" {ST} stroke="{{I}}" stroke-width="14"/>'
           f'<path d="M30 66C42 50 54 54 64 62S86 72 99 56" {ST} stroke="{{B}}" stroke-width="11"/>')
_m = "M50 4A46 46 0 0 0 50 96C16 66 84 34 50 4Z"
s_duo = f'<g transform="rotate(28 50 50)"><path transform="translate(-2.6 0)" fill="{{B}}" d="{_m}"/><path transform="translate(2.6 0) rotate(180 50 50)" fill="{{Q}}" d="{_m}"/></g>'
s_gota = ('<path fill="{B}" fill-rule="evenodd" d="M50 2C50 2 13 39 13 62A37 36 0 0 0 87 62C87 39 50 2 50 2Z'
          'M50 89C33 89 27 75 33 64C38 55 48 50 47 34C60 43 71 57 68 73C66 83 59 89 50 89Z"/>'
          '<path fill="{Q}" d="M50 83C42 83 39 76 43 70C46 66 50 63 51 56C57 61 61 68 59 75C58 80 55 83 50 83Z"/>')


# --- símbolo da AMPLA (chama, folha e gota com gelo), redesenhado a partir da imagem da empresa
CH_FORA = "M417 466C440 508 440 556 404 600C368 642 318 670 318 736C318 790 350 822 392 839C360 806 347 770 356 734C367 690 420 652 441 606C458 568 449 516 417 466Z"
CH_DENTRO = "M427 476C468 508 492 556 478 602C462 652 398 682 380 733C370 766 380 806 401 841C370 808 356 772 365 737C376 694 429 656 450 609C466 570 460 524 427 476Z"
CH_UNICA = "M417 466C466 504 494 554 479 602C463 652 398 682 380 733C370 766 380 806 401 841C350 826 318 792 318 736C318 670 368 642 404 600C440 556 440 508 417 466Z"
FOLHA_A = "M487 612C471 652 425 664 399 704C377 738 383 790 398 826C393 786 395 750 414 720C438 686 476 666 487 612Z"
FOLHA_B = "M487 612C476 666 438 686 414 720C395 750 393 786 398 826C400 782 407 754 432 724C460 692 496 668 487 612Z"
GOTA = "M492 560C536 604 581 654 581 724C581 796 528 846 466 846C426 846 405 826 407 796C409 752 447 734 475 702C505 668 507 616 492 560Z"


def gelo(cx, cy, comp, g, angs, ramos, rl):
    d = ""
    for a in angs:
        a = math.radians(a); d += f"M{cx} {cy}L{cx + comp * math.cos(a):.1f} {cy + comp * math.sin(a):.1f}"
        for q in ramos:
            x, y = cx + q * math.cos(a), cy + q * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.radians(55); d += f"M{x:.1f} {y:.1f}L{x + rl * math.cos(b):.1f} {y + rl * math.sin(b):.1f}"
    return f'<path d="{d}" {ST} stroke="#000" stroke-width="{g}"/>'


def chama(uid, estilo="degrade"):
    """Símbolo em caixa 100 x 100 (a largura real é 69)."""
    simples = estilo == "simples"
    if estilo == "degrade":
        grad = lambda n, a, b, x1, y1, x2, y2: f'<linearGradient id="{uid}{n}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"><stop stop-color="{{{a}}}"/><stop offset="1" stop-color="{{{b}}}"/></linearGradient>'
        defs = (grad("q", "Q1", "Q2", 450, 480, 350, 760) + grad("p", "Q1", "Q2", 470, 500, 372, 800)
                + grad("v", "V1", "V2", 480, 620, 390, 810) + grad("b", "B1", "B2", 530, 590, 450, 850))
        q1, q2, v1, v2, b = f"url(#{uid}q)", f"url(#{uid}p)", "{V2}", f"url(#{uid}v)", f"url(#{uid}b)"
    else:
        defs, q1, q2, v1, v2, b = "", "{Q}", "{Q}", "{V}", "{V}", "{B}"
    m = f'<mask id="{uid}m" maskUnits="userSpaceOnUse" x="300" y="460" width="300" height="400"><rect x="300" y="460" width="300" height="400" fill="#fff"/>'
    m += (gelo(470, 728, 150, 11, (90, 25, -40), (52,), 36) if simples else gelo(466, 724, 150, 7.5, (90, 28, -34), (44, 82), 30)) + "</mask>"
    f = f'<path fill="{q1}" d="{CH_UNICA}"/>' if simples else f'<path fill="{q1}" d="{CH_FORA}"/><path fill="{q2}" d="{CH_DENTRO}"/>'
    f += f'<path fill="{v1}" d="{FOLHA_A}"/><path fill="{v2}" d="{FOLHA_B}"/><path fill="{b}" mask="url(#{uid}m)" d="{GOTA}"/>'
    return f'{defs}{m}<g transform="translate(15.5 0) scale(.2632) translate(-318 -466)">{f}</g>'


s_dela, s_plana, s_simples = chama("a"), chama("b", "plana"), chama("c", "simples")
# gota única dividida em chama, folha e gelo
_g = "M50 1C50 1 12 39 12 62A38 37 0 0 0 88 62C88 39 50 1 50 1Z"
s_unica = ('<clipPath id="d1"><path d="' + _g + '"/></clipPath><mask id="d2"><rect width="100" height="100" fill="#fff"/>' + gelo(58, 69, 60, 4.2, (90, 25, -40), (16,), 11) + '</mask><g clip-path="url(#d1)">'
           '<path fill="{Q}" d="M60 -4C66 34 22 44 34 104H0V-4Z"/><path fill="{V}" d="M63.500 8C70 42 27 50 38.500 104H45C38 66 72 60 66 10Z"/>'
           '<path fill="{B}" mask="url(#d2)" d="M69.500 10C76 60 42 66 49 104H100V10Z"/></g>')
# letra A feita com chama, folha e gota
s_letra = ('<path fill="{Q}" d="M49 2C49 38 26 58 3 95H25C43 70 55 44 49 2Z"/><path fill="{B}" d="M54 12C59 45 50 52 60 66C66 76 70 84 75 95H98C80 66 62 46 54 12Z"/>'
           '<path fill="{V}" d="M34 83C40 66 48 62 56 66C60 76 50 84 34 83Z"/>')


def lado(simb, f1, f2, nome="Ampla", tam=86, esp=0.0, tagesp=.02, y=60, ytag=101, xt=118):
    w1, larg = texto(nome, f1, xt, y, tam=tam, esp=esp)
    w2, _ = texto(TAG, f2, xt + 2, ytag, larg=larg - 3, esp=tagesp, cor="{T}")
    return simb + w1 + w2, (0, 0, xt + larg, 109)


def dela():
    """A disposição original: símbolo em cima, nome, linha de luz e descritivo."""
    n, larg = texto("Ampla", "Montserrat-600", 150, 203, tam=70, meio=True)
    d, _ = texto(TAG, "Montserrat-500", 25, 250, larg=250, esp=.03, cor="{T}")
    luz = '<linearGradient id="z"><stop stop-color="{B}" stop-opacity="0"/><stop offset=".5" stop-color="{B}"/><stop offset="1" stop-color="{B}" stop-opacity="0"/></linearGradient><path fill="url(#z)" d="M15 227L150 225.600L285 227L150 228.400Z"/>'
    return f'<g transform="translate(79 0) scale(1.42)">{s_dela}</g>' + n + luz + d, (15, 0, 270, 257)


def palavra():
    e, h = 15, 84
    a = lambda x: f'<path d="M{x} {h}L{x + 40} 4L{x + 80} {h}" fill="none" stroke="{{I}}" stroke-width="{e}" stroke-linejoin="miter" stroke-miterlimit="6"/><rect x="{x + 29}" y="60" width="22" height="13" fill="{{B}}"/>'
    d = (f'<path d="M107.500 {h}V-12L146 48L184.500 -12V{h}M221.500 {h}V7.500H254A21.500 21.500 0 0 1 254 50.500H229M304 -4V{h - 7.5}H352" fill="none" stroke="{{I}}" stroke-width="{e}" stroke-linejoin="miter" stroke-miterlimit="9"/>')
    t, _ = texto(TAG, "Outfit-500", -6, 120, larg=462, esp=.12, cor="{T}")
    corte = f'<clipPath id="c5"><rect x="-10" y="0" width="490" height="{h}"/></clipPath>'
    return corte + f'<g clip-path="url(#c5)">{a(0)}{d}{a(370)}</g>' + t, (-8, 0, 466, 126)


def emblema():
    """Logótipo escolhido: símbolo, AMPLA, linha de luz e descritivo à volta; os dois círculos em azul."""
    cima = arco(TAG, "Montserrat-600", 19.5, 83, 110, 110, .09, cor="#FFFFFF")
    nome, _ = texto("AMPLA", "Montserrat-800", 110, 149, tam=25, esp=.03, cor="#FFFFFF", meio=True)
    luz = ('<linearGradient id="ez"><stop stop-color="#4C97FF" stop-opacity="0"/><stop offset=".5" stop-color="#FFFFFF"/><stop offset="1" stop-color="#4C97FF" stop-opacity="0"/></linearGradient>'
           '<radialGradient id="eb"><stop stop-color="#8FD0FF" stop-opacity=".95"/><stop offset="1" stop-color="#4C97FF" stop-opacity="0"/></radialGradient>'
           '<ellipse cx="110" cy="158.500" rx="26" ry="3.600" fill="url(#eb)"/><path fill="url(#ez)" d="M62 158.500L110 157.400L158 158.500L110 159.600Z"/>')
    s = chama("e", "plana").replace("{B}", "{L}")
    return (DISCO + cima + f'<g transform="translate(69 45) scale(.82)">{s}</g>' + nome + luz), (1, 1, 218, 218)


DISCO = ('<circle cx="110" cy="110" r="107" fill="{N}"/><circle cx="110" cy="110" r="107" fill="none" stroke="{L}" stroke-width="3"/>'
         '<circle cx="110" cy="110" r="72" fill="none" stroke="{L}" stroke-width="2"/>')


def selo_pequeno(uid, estilo):
    """Versão para tamanhos pequenos (cabeçalho e ícone do separador): só o círculo e o símbolo."""
    s = chama(uid, estilo).replace("{B}", "{L}")
    return ('<circle cx="50" cy="50" r="47" fill="{N}" stroke="{L}" stroke-width="4"/>'
            f'<g transform="translate(16.500 13) scale(.7)">{s}</g>'), (1, 1, 98, 98)


def emblema_gelo():
    """Emblema redondo com floco. O nome é ajustado para caber sempre dentro do anel (raio 70)."""
    cima = arco(TAG.upper(), "Archivo-600", 15.5, 81, 110, 110, .12)
    baixo = arco("DESDE 2016", "Archivo-600", 15.5, 92, 110, 110, .16, baixo=True)
    nome, _ = texto("AMPLA", "Archivo-800", 54, 132, larg=112, esp=.01, cor="#000")
    br = "".join(f'<g transform="rotate({a} 110 75)"><path d="M110 75V53M104 58L110 64L116 58" {ST} stroke="#000" stroke-width="4.2"/></g>' for a in range(0, 360, 60))
    m = (f'<mask id="m10"><rect width="220" height="220" fill="#fff"/><circle cx="110" cy="110" r="70" fill="none" stroke="#000" stroke-width="2.500"/>{cima}{baixo}{nome}{br}'
         '<circle cx="24" cy="133" r="3.200"/><circle cx="196" cy="133" r="3.200"/><path d="M80 146H140" stroke="#000" stroke-width="3" stroke-linecap="round"/></mask>')
    return m + '<circle cx="110" cy="110" r="106" fill="{F}"/><circle cx="110" cy="110" r="108" fill="{B}" mask="url(#m10)"/>', (2, 2, 216, 216)


_aicone = ('<path d="M6 92L50 8L94 92" fill="none" stroke="{I}" stroke-width="17" stroke-linejoin="miter" stroke-miterlimit="6"/><rect x="38" y="66" width="24" height="15" fill="{B}"/>')
LOGOS = [
    ("A vossa, corrigida", "O símbolo que já usam, redesenhado em alta qualidade. Só \u201cAmpla\u201d, e por baixo \u201cClimatização e Tecnologia\u201d.", dela(), s_dela),
    ("A vossa, em linha", "O mesmo símbolo em cores lisas, com o nome ao lado. Boa para o site, a carrinha e as faturas.", lado(s_plana, "Montserrat-800", "Montserrat-600", tam=84, xt=100), s_plana),
    ("Símbolo simplificado", "Menos traços na chama e no gelo. Lê-se melhor em tamanho pequeno e em bordados.", lado(s_simples, "Outfit-600", "Outfit-500", tam=96, y=62, ytag=105, xt=100), s_simples),
    ("Gota única", "Chama, folha e gelo dentro de uma só gota. A evolução mais moderna da vossa ideia.", lado(s_unica, "Manrope-800", "Manrope-600", tam=86, xt=106), s_unica),
    ("Letra A", "Chama, folha e gota formam a letra A de Ampla.", lado(s_letra, "Sora-700", "Sora-500", tam=80, y=60, xt=116), s_letra),
    ("Emblema", "O logótipo escolhido: o vosso símbolo, AMPLA e a linha de luz, com o descritivo à volta.", emblema(), None),
    ("Sopro", "Outra direção: a letra A com uma corrente de ar a atravessá-la.", lado(s_sopro, "Manrope-800", "Manrope-600", xt=122), s_sopro),
    ("Quente e frio", "Outra direção: azul e laranja em equilíbrio, para frio e aquecimento.", lado(s_duo, "Outfit-600", "Outfit-500", tam=96, y=62, ytag=105), s_duo),
    ("Só letras", "Outra direção: letras largas desenhadas de raiz, sem símbolo.", palavra(), _aicone),
    ("Emblema com floco", "O selo redondo com floco de neve, com o nome bem dentro do círculo. Para fardas, carrinhas e autocolantes.", emblema_gelo(), None),
]


def svg(corpo, vb, tema, margem=4):
    corpo = corpo.replace("{F}", "none" if tema == "branco" else "#FFFFFF")
    x, y, w, h = vb; x -= margem; y -= margem; w += 2 * margem; h += 2 * margem
    for k, v in TEMAS[tema].items():
        corpo = corpo.replace("{" + k + "}", v)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w * 3:.0f}" height="{h * 3:.0f}">{corpo}</svg>'


cartoes = []
for i, (nome, ideia, (corpo, vb), icone) in enumerate(LOGOS, 1):
    for t in TEMAS:
        (SAIDA / f"{i:02d}-{t}.svg").write_text(svg(corpo, vb, t), encoding="utf-8")
    ic, cx = (icone, (0, 0, 100, 100)) if icone else (corpo, vb)
    (SAIDA / f"{i:02d}-icone.svg").write_text(svg(ic, cx, "claro"), encoding="utf-8")
    (SAIDA / f"{i:02d}-icone-escuro.svg").write_text(svg(ic, cx, "escuro"), encoding="utf-8")
    alto = " alto" if vb[2] / vb[3] < 2 else ""
    cartoes.append(f"""<article id="n{i}"><header><b>{i}</b><div><h2>{nome}</h2><p>{ideia}</p></div></header>
<div class="palco{alto}"><img src="{i:02d}-claro.svg" alt="Proposta {i}, {nome}, em fundo branco"></div>
<div class="usos"><div class="preto{alto}"><img src="{i:02d}-escuro.svg" alt="Em fundo preto"></div><div class="azul{alto}"><img src="{i:02d}-branco.svg" alt="Em fundo azul"></div>
<div class="icones"><img src="{i:02d}-icone.svg" alt="Símbolo" width="64" height="64"><img src="{i:02d}-icone.svg" alt="" width="32" height="32"><span><img src="{i:02d}-icone-escuro.svg" alt="" width="36" height="36"></span></div></div></article>""")

(SAIDA / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-PT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Propostas de logótipo | AMPLA</title><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Manrope:wght@800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0}}body{{font:400 1rem/1.6 Inter,system-ui,sans-serif;color:#14171C;background:#E9EDF3}}
.w{{max-width:1240px;margin:auto;padding:56px 24px 80px}}h1,h2,header b{{font-family:Manrope,sans-serif;letter-spacing:-.02em;line-height:1.15}}
h1{{font-size:clamp(2rem,4.4vw,3.2rem);text-wrap:balance}}.intro{{max-width:56ch;margin:14px 0 40px;font-size:1.07rem;color:#4F5867}}
.lista{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px}}article{{background:#fff;border-radius:20px;overflow:hidden;display:flex;flex-direction:column}}
header{{display:flex;gap:18px;padding:24px 28px 0}}header b{{font-size:2.2rem;color:#0B5FFF;min-width:1.2em}}h2{{font-size:1.3rem}}header p{{color:#4F5867;font-size:.97rem;margin-top:4px}}
.palco{{flex:1;height:290px;min-height:290px;display:grid;place-items:center;padding:20px}}.palco img{{width:min(78%,400px);height:auto}}.palco.alto img{{width:auto;height:244px}}
.usos{{display:grid;grid-template-columns:1fr 1fr 1fr;height:124px}}.usos>div{{display:grid;place-items:center;padding:14px}}.usos>div>img{{max-width:100%;height:auto;width:150px}}
.usos .alto>img{{width:auto;height:92px}}.preto{{background:#0A0A0A}}.azul{{background:#0B5FFF}}
.usos .icones{{display:flex;justify-content:center;align-items:center;gap:14px;background:#F4F6F9}}.icones>img{{flex:none;width:auto!important}}.icones>img:nth-child(1){{height:54px}}.icones>img:nth-child(2){{height:26px}}
.icones span{{width:54px;height:54px;border-radius:14px;background:#0A0A0A;display:grid;place-items:center;flex:none}}
@media (max-width:860px){{.lista{{grid-template-columns:minmax(0,1fr)}}.w{{padding:36px 16px 60px}}header{{padding:20px 20px 0}}.palco{{height:230px;min-height:230px}}.palco.alto img{{height:180px}}.icones{{gap:8px!important;padding:8px!important}}.icones>img:nth-child(2){{display:none}}.icones>img:nth-child(1),.icones span{{height:42px;width:42px}}}}
</style></head><body><main class="w"><h1>10 propostas de logótipo para a AMPLA</h1>
<p class="intro">Cada proposta aparece em fundo branco, preto e azul, e em tamanho pequeno, como no telemóvel. As propostas 1 a 6 partem do vosso símbolo. As 7 a 10 são ideias diferentes. Escolha o número de que mais gosta. Também pode juntar ideias, como o símbolo da 1 com as letras da 4.</p>
<div class="lista">{''.join(cartoes)}</div></main></body></html>""", encoding="utf-8")
print("10 logótipos em", SAIDA)

RAIZ = Path(__file__).parent / "assets"
(RAIZ / "ampla-logo.svg").write_text(svg(*emblema(), "claro", 1), encoding="utf-8")
(RAIZ / "ampla-selo.svg").write_text(svg(*selo_pequeno("s", "plana"), "claro", 0), encoding="utf-8")
(RAIZ / "favicon.svg").write_text(svg(*selo_pequeno("f", "simples"), "claro", 0), encoding="utf-8")
