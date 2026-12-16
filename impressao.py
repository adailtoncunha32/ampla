"""Gera os ficheiros da marca para impressão (camisas, carrinha) em logotipos/impressao/.
Formas fechadas e cores lisas, sem máscaras nem degradês, para corte de vinil.
Uso: python impressao.py   (precisa de: pip install fonttools skia-pathops reportlab resvg-py pillow)"""
import io, re
from pathlib import Path
import pathops
import resvg_py
from PIL import Image
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas

Image.MAX_IMAGE_PIXELS = None
AQUI = Path(__file__).parent
SAIDA = AQUI / "logotipos" / "impressao"
SAIDA.mkdir(parents=True, exist_ok=True)
svg = (AQUI / "assets" / "ampla-logo.svg").read_text(encoding="utf-8")
ds = re.findall(r' d="([^"]+)"', svg)
assert len(ds) == 9, len(ds)
K = .5522847498
E = .82 * .2632                                      # escala do símbolo dentro do emblema
SIMB = (E, 0, 0, E, 69 + .82 * 15.5 - 318 * E, 45 - 466 * E)


def forma(*lista, t=(1, 0, 0, 1, 0, 0)):
    p = pathops.Path()
    for d in lista:
        parse_path(d, TransformPen(p.getPen(), t))
    return p


def disco(r, c=110):
    p = pathops.Path(); n = p.getPen(); k = r * K
    n.moveTo((c + r, c))
    n.curveTo((c + r, c + k), (c + k, c + r), (c, c + r)); n.curveTo((c - k, c + r), (c - r, c + k), (c - r, c))
    n.curveTo((c - r, c - k), (c - k, c - r), (c, c - r)); n.curveTo((c + k, c - r), (c + r, c - k), (c + r, c))
    n.closePath(); return p


op = lambda a, b, o: pathops.op(a, b, o)
DIF, UNI = pathops.PathOp.DIFFERENCE, pathops.PathOp.UNION
floco = forma(ds[1], t=SIMB)
floco.stroke(7.5 * E, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
floco.convertConicsToQuads(.01)
floco.simplify()
verde = op(forma(ds[4], t=SIMB), forma(ds[5], t=SIMB), UNI)
laranja = op(op(forma(ds[2], t=SIMB), forma(ds[3], t=SIMB), UNI), verde, DIF)
gota = op(forma(ds[6], t=SIMB), floco, DIF)
anel = op(op(disco(108.5), disco(105.5), DIF), op(disco(73), disco(71), DIF), UNI)
texto, nome, brilho = forma(ds[0]), forma(ds[7]), forma(ds[8])
for p in (texto, nome):
    p.simplify()

AZUL, CLARO, BRANCO = "#0B2550", "#4C97FF", "#FFFFFF"
CORES = [(disco(107), AZUL), (anel, CLARO), (texto, BRANCO), (laranja, "#FF7A1A"), (verde, "#4FA52E"),
         (gota, CLARO), (nome, BRANCO), (brilho, BRANCO)]
PECAS = [anel, texto, laranja, verde, gota, nome, brilho]


def segmentos(p):
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    r = DecomposingRecordingPen({}); p.draw(r); return r.value


def gravar(nome_f, camadas, png_de=None):
    corpo = ""
    for p, cor in camadas:
        s = SVGPathPen(None, ntos=lambda v: f"{v:.3f}".rstrip("0").rstrip(".")); p.draw(s)
        corpo += f'<path fill="{cor}" fill-rule="evenodd" d="{s.getCommands()}"/>'
    txt = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 220" width="500mm" height="500mm">{corpo}</svg>'
    (SAIDA / f"{nome_f}.svg").write_text(txt, encoding="utf-8")
    lado = 500 / 25.4 * 72; f = lado / 220
    c = canvas.Canvas(str(SAIDA / f"{nome_f}.pdf"), pagesize=(lado, lado)); c.setTitle("AMPLA - Climatização e Tecnologia")
    c.translate(0, lado); c.scale(f, -f)
    for p, cor in camadas:
        q = c.beginPath(); at = (0, 0)
        for o, a in segmentos(p):
            if o == "moveTo": q.moveTo(*a[0]); at = a[0]
            elif o == "lineTo": q.lineTo(*a[0]); at = a[0]
            elif o == "curveTo": q.curveTo(*a[0], *a[1], *a[2]); at = a[2]
            elif o == "qCurveTo":
                pts = list(a)
                for i in range(len(pts) - 1):
                    b = pts[i]; e = pts[i + 1] if i == len(pts) - 2 else ((b[0] + pts[i + 1][0]) / 2, (b[1] + pts[i + 1][1]) / 2)
                    q.curveTo(at[0] + 2 / 3 * (b[0] - at[0]), at[1] + 2 / 3 * (b[1] - at[1]),
                              e[0] + 2 / 3 * (b[0] - e[0]), e[1] + 2 / 3 * (b[1] - e[1]), *e); at = e
            elif o == "closePath": q.close()
        c.setFillColor(HexColor(cor)); c.drawPath(q, stroke=0, fill=1, fillMode=0)
    c.save()
    fonte = png_de or txt
    fonte = re.sub(r'width="[^"]+" height="[^"]+"', 'width="6000" height="6000"', fonte, count=1)
    im = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=fonte, width=6000, height=6000))))
    assert im.size == (6000, 6000) and im.mode == "RGBA", (im.size, im.mode)
    im.save(SAIDA / f"{nome_f}.png", dpi=(300, 300), optimize=True)


gravar("Ampla-1-cores", CORES, png_de=svg)          # o PNG a cores mantém o brilho igual ao do site
gravar("Ampla-2-so-branco", [(p, BRANCO) for p in PECAS])
gravar("Ampla-3-so-azul-escuro", [(p, AZUL) for p in PECAS])
