"""Cria as versões em inglês (/en/) e espanhol (/es/) a partir das páginas portuguesas já geradas.

As traduções estão em traducoes/en.json e traducoes/es.json (texto português -> texto traduzido).
O build.py chama gerar() no fim; o aspeto das páginas fica exatamente igual, só mudam os textos e os links.
"""
import json
import re
from html import escape, unescape
from pathlib import Path
from urllib.parse import quote, unquote

LINGUAS = {"en": {"lang": "en", "og": "en_GB"}, "es": {"lang": "es", "og": "es_ES"}}
ATRIBUTOS = ("alt", "aria-label", "placeholder", "title", "value")
META = re.compile(r'<meta (?:name="description"|property="og:(?:title|description|site_name)") content="')
# Campos do JSON-LD que não são texto para traduzir.
LD_FIXOS = {"@context", "@type", "@id", "logo", "image", "telephone", "email", "postalCode", "addressCountry",
            "streetAddress", "addressLocality", "addressRegion", "name_fixo"}


def normal(t):
    return re.sub(r"\s+", " ", unescape(t)).strip()


class Tradutor:
    def __init__(self, raiz, lingua, dominio):
        self.lingua, self.dominio = lingua, dominio
        self.mapa = json.loads((raiz / "traducoes" / f"{lingua}.json").read_text(encoding="utf-8"))
        self.falta = set()

    def t(self, texto):
        chave = normal(texto)
        if not chave or not re.search(r"[A-Za-zÀ-ú]", chave):
            return texto
        if chave not in self.mapa:
            self.falta.add(chave)
            return texto
        ini = re.match(r"\s*", texto).group(0)
        fim = re.search(r"\s*$", texto).group(0)
        return ini + self.mapa[chave] + fim

    def link(self, href):
        if href.startswith("/") and not href.startswith(("/assets/", "//", f"/{self.lingua}/")):
            return f"/{self.lingua}{href}"
        return href

    def url_absoluta(self, u):
        if u.startswith(self.dominio + "/") and "/assets/" not in u and "/#" not in u:
            return self.dominio + "/" + self.lingua + u[len(self.dominio):]
        return u

    def ld(self, o, chave=None):
        if isinstance(o, dict):
            return {k: self.ld(v, k) for k, v in o.items()}
        if isinstance(o, list):
            return [self.ld(v, chave) for v in o]
        if isinstance(o, str):
            if chave in ("url", "item"):
                return self.url_absoluta(o)
            if chave in LD_FIXOS:
                return o
            return self.t(o)
        return o

    def etiqueta(self, tag):
        def atr(m):
            return m.group(1) + escape(self.t(unescape(m.group(3))), quote=True) + m.group(4)
        tag = re.sub(r'(\s(%s)=")([^"]*)(")' % "|".join(ATRIBUTOS), atr, tag)
        if META.match(tag):
            tag = re.sub(r'( content=")([^"]*)(")', lambda m: m.group(1) + escape(self.t(unescape(m.group(2))), quote=True) + m.group(3), tag)

        def href(m):
            h = unescape(m.group(2))
            if "wa.me/" in h and "text=" in h:
                base, msg = h.split("text=", 1)
                h = base + "text=" + quote(self.t(unquote(msg)))
            else:
                h = self.link(h)
            return m.group(1) + escape(h, quote=True) + m.group(3)
        if not tag.startswith(('<link rel="alternate"', '<link rel="canonical"', '<link rel="stylesheet"', '<link rel="icon"',
                               '<link rel="preload"', '<link rel="preconnect"', '<link href=')):
            tag = re.sub(r'(\shref=")([^"]*)(")', href, tag)
        return tag

    def pagina(self, html, caminho, seletor):
        html = re.sub(r"<!--idioma-->.*?<!--/idioma-->", "\x00", html, count=1, flags=re.S)
        partes = re.split(r"(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)", html, flags=re.S)
        saida = []
        for p in partes:
            if not p:
                continue
            if p.startswith('<script type="application/ld+json">'):
                corpo = p[len('<script type="application/ld+json">'):-len("</script>")]
                saida.append('<script type="application/ld+json">' + json.dumps(self.ld(json.loads(corpo)), ensure_ascii=False) + "</script>")
            elif p.startswith(("<!--", "<script", "<style")):
                saida.append(p)
            elif p.startswith("<"):
                saida.append(self.etiqueta(p))
            else:
                partes_txt = p.split("\x00")
                saida.append("\x00".join(escape(self.t(unescape(x)), quote=False) for x in partes_txt))
        html = "".join(saida)
        cfg = LINGUAS[self.lingua]
        url_pt = self.dominio + caminho
        url = self.dominio + "/" + self.lingua + caminho
        html = html.replace('<html lang="pt-PT">', f'<html lang="{cfg["lang"]}">', 1)
        html = html.replace('<meta property="og:locale" content="pt_PT">', f'<meta property="og:locale" content="{cfg["og"]}">', 1)
        html = html.replace(f'<link rel="canonical" href="{url_pt}">', f'<link rel="canonical" href="{url}">', 1)
        html = html.replace(f'<meta property="og:url" content="{url_pt}">', f'<meta property="og:url" content="{url}">', 1)
        return html.replace("\x00", seletor, 1)


def gerar(raiz, dominio, caminhos, seletor):
    """caminhos: lista de endereços portugueses ("/", "/sobre/", ...). Devolve os endereços criados."""
    criados = []
    for lingua in LINGUAS:
        if not (raiz / "traducoes" / f"{lingua}.json").exists():
            print(f"Aviso: sem traducoes/{lingua}.json, a versão {lingua} não foi criada.")
            continue
        tr = Tradutor(raiz, lingua, dominio)
        for caminho in caminhos:
            origem = raiz / caminho.strip("/") / "index.html" if caminho != "/" else raiz / "index.html"
            html = tr.pagina(origem.read_text(encoding="utf-8"), caminho, seletor(caminho, lingua))
            destino = raiz / lingua / caminho.strip("/") / "index.html" if caminho != "/" else raiz / lingua / "index.html"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(html, encoding="utf-8")
            criados.append(f"/{lingua}{caminho}")
        if tr.falta:
            raise SystemExit(f"Faltam {len(tr.falta)} traduções em traducoes/{lingua}.json:\n" + "\n".join(sorted(tr.falta)))
    return criados
