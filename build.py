"""Gera o site estático da AMPLA — Climatização e Tecnologia.

Para alterar textos, contactos ou fotos, edite este ficheiro e corra:
    python build.py
As páginas HTML, o sitemap.xml e o robots.txt são criados nesta pasta.
"""
import json
from datetime import date
from html import escape
from pathlib import Path
from urllib.request import urlopen

RAIZ = Path(__file__).parent
DOMINIO = "https://amplaclimatizacao.pt"
HOJE = date.today().isoformat()
VERSAO = format(int((Path(__file__).parent / "assets" / "site.css").stat().st_mtime), "x")

EMPRESA = {
    "nome": "AMPLA",
    "nome_completo": "AMPLA — Climatização e Tecnologia",
    "slogan": "Conforto, eficiência e tecnologia para o seu espaço",
    "telefone": "+351 913 975 787",
    "tel_link": "+351913975787",
    "whatsapp": "351913975787",
    "email": "ampla@reparacaoclimatizacao.pt",
    "fundacao": "2016",
    "moradas": [
        {"local": "Lisboa", "rua": "R. Conselheiro Martins de Carvalho 5, Cave Esquerda",
         "cp": "1400-069", "cidade": "Lisboa", "regiao": "Lisboa"},
        {"local": "Santa Maria da Feira", "rua": "Av. Dr. Francisco Sá Carneiro 1441",
         "cp": "4520-617", "cidade": "Santa Maria da Feira", "regiao": "Aveiro"},
    ],
    "zonas": ["Lisboa", "Margem Sul", "Setúbal", "Sintra", "Cascais", "Santa Maria da Feira", "Algarve"],
}


# Endereço onde o site está publicado agora (para as imagens de partilha). Mudar para DOMINIO ao ligar o domínio.
PUBLICADO = "https://amplaclimatizacao.pt"


def foto(pid, w=1200, q=70):
    """Devolve a fotografia guardada em assets/fotos; se ainda não existir, descarrega-a uma vez."""
    destino = Path(__file__).parent / "assets" / "fotos" / f"{pid}-{w}.webp"
    if not destino.exists():
        destino.parent.mkdir(parents=True, exist_ok=True)
        with urlopen(f"https://images.unsplash.com/photo-{pid}?fm=webp&fit=crop&w={w}&q={q}", timeout=60) as r:
            destino.write_bytes(r.read())
    return f"/assets/fotos/{destino.name}"


def wa(msg):
    from urllib.parse import quote
    return f"https://wa.me/{EMPRESA['whatsapp']}?text={quote(msg)}"


# ----------------------------------------------------------------- ícones
ICONES = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2z"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></symbol>
<symbol id="i-bolt" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 3 14h9l-1 8 10-12h-9z"/></symbol>
<symbol id="i-doc" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/></symbol>
<symbol id="i-snow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 2v20M3.3 7l17.4 10M3.3 17 20.7 7M9 4l3 3 3-3M9 20l3-3 3 3"/></symbol>
<symbol id="i-flame" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22c4 0 7-3 7-7 0-4-3-6-4-9-1 2-2 3-4 3 0-2-1-4-2-5-1 4-4 6-4 11 0 4 3 7 7 7z"/></symbol>
<symbol id="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></symbol>
<symbol id="i-building" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/></symbol>
<symbol id="i-drop" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.7 6.3 8.3a8 8 0 1 0 11.4 0z"/></symbol>
<symbol id="i-tool" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.2-.3-.2-.6-.4zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 0 1 2.2 12C2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 6.9 2.9a9.7 9.7 0 0 1 2.9 6.9c0 5.4-4.4 9.8-9.8 9.8zm8.4-18.2A11.8 11.8 0 0 0 12 .2C5.5.2.2 5.5.2 12c0 2.1.5 4.1 1.6 5.9L.1 24l6.3-1.7a11.8 11.8 0 0 0 5.6 1.4c6.5 0 11.8-5.3 11.8-11.8 0-3.2-1.2-6.1-3.4-8.3z"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="f-pt" viewBox="0 0 30 20"><rect width="12" height="20" fill="#046A38"/><rect x="12" width="18" height="20" fill="#DA291C"/><circle cx="12" cy="10" r="4.4" fill="#FFE900"/><circle cx="12" cy="10" r="2.6" fill="#DA291C"/><path d="M10.6 8.6h2.8v2.4a1.4 1.4 0 0 1-2.8 0z" fill="#fff"/></symbol>
<symbol id="f-gb" viewBox="0 0 60 30"><clipPath id="f-gb-c"><path d="M30 15h30v15zv15H0zH0V0zV0h30z"/></clipPath><path d="M0 0v30h60V0z" fill="#012169"/><path d="M0 0l60 30m0-30L0 30" stroke="#fff" stroke-width="6"/><path d="M0 0l60 30m0-30L0 30" clip-path="url(#f-gb-c)" stroke="#C8102E" stroke-width="4"/><path d="M30 0v30M0 15h60" stroke="#fff" stroke-width="10"/><path d="M30 0v30M0 15h60" stroke="#C8102E" stroke-width="6"/></symbol>
<symbol id="f-es" viewBox="0 0 30 20"><rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/></symbol>
<symbol id="i-logo" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M3.3 7l17.4 10M3.3 17 20.7 7M9 4l3 3 3-3M9 20l3-3 3 3"/></symbol>
</svg>"""


CUR = ' aria-current="page"'


def ic(nome, extra=""):
    return f'<svg{extra}><use href="#i-{nome}"/></svg>'


# ----------------------------------------------------------------- serviços
# A mesma lista em todas as páginas de equipamento, a pedido da empresa.
FAZEMOS = ["Manutenção preventiva e corretiva", "Diagnóstico de avarias e reparação do equipamento",
           "Troca de peças e sobressalentes", "Orçamentação e instalação de novos equipamentos"]
SERVICOS = [
    {
        "slug": "reparacao-ar-condicionado", "nome": "Reparação de ar condicionado", "icone": "snow", "tag": "Climatização",
        "title": "Reparação e Manutenção de Ar Condicionado em Lisboa | AMPLA",
        "description": "Reparação, limpeza e manutenção de ar condicionado em Lisboa, Margem Sul, Sintra, Cascais, Santa Maria da Feira e Algarve. Diagnóstico de avarias e assistência técnica.",
        "h1": "Reparação e manutenção de ar condicionado",
        "lead": "Assistência técnica para ar condicionado que não arrefece, não aquece, pinga, faz ruído, cheira mal ou gasta mais energia. Diagnóstico profissional antes de qualquer reparação.",
        "hero": "1792799888905-8696bd32a11a", "card": "1681042803902-f79c240d8f03",
        "resumo": "Manutenção, reparação, troca de peças e instalação de ar condicionado em casas e empresas.",
        "fazemos": FAZEMOS,
        "equipamentos": "Split, multi-split, condutas, cassete, teto e chão.",
        "seccoes": [
            ("Reparação de ar condicionado com diagnóstico profissional",
             ["O ar condicionado deixou de ser um equipamento de luxo: está em casas, lojas, escritórios e alojamentos. Mesmo assim, muitos utilizadores não sabem que cuidados prolongam a vida útil do equipamento e evitam avarias repetidas.",
              "Sem manutenção, o ar condicionado perde rendimento, gasta mais energia, ganha maus odores, vibra e acumula sujidade. A AMPLA avalia o equipamento, identifica a causa dos sintomas e indica a solução técnica mais adequada."]),
            ("Manutenção preventiva: muito mais do que limpar filtros",
             ["A limpeza regular é essencial, mas a manutenção inclui também verificar ligações, regulação do termóstato, comando, flanges e fixações, vibrações e sinais de fuga.",
              "Um equipamento mal ligado ou mal regulado consome mais e rende menos. A prevenção evita avarias, melhora o conforto e reduz a troca de peças."]),
            ("Ligações, vibrações e escoamento",
             ["As ligações devem estar firmes para evitar vibrações, fugas e ruídos. O escoamento da água também tem de estar desimpedido: problemas na drenagem causam pingos, humidade, mau cheiro e danos na parede ou no teto."]),
            ("Baterias, serpentinas e rendimento",
             ["Baterias e serpentinas sujas ou obstruídas fazem o equipamento trabalhar em esforço. Perde capacidade, demora a chegar à temperatura e gasta mais energia. A limpeza técnica devolve o rendimento e a estabilidade."]),
            ("Ar mais limpo e menos consumo",
             ["A falta de manutenção favorece ferrugem, corrosão, poeiras, fungos, bactérias e bolores, que afetam o ar que respira. Um sistema em bom estado trabalha com menos esforço, gasta menos e dura mais."]),
        ],
        "sinais": ["Liga, mas não arrefece ou não aquece como devia.", "Pinga água ou há humidade junto à unidade interior.",
                   "Vibra, faz ruído ou deita mau cheiro.", "A fatura de eletricidade subiu sem mudar o uso.",
                   "Mostra códigos de erro, não arranca ou desliga sozinho.", "Filtros saturados ou pouca saída de ar."],
        "faq": [
            ("De quanto em quanto tempo devo fazer manutenção ao ar condicionado?",
             "Em casa, recomendamos pelo menos uma manutenção por ano, de preferência antes do verão. Em lojas, escritórios e restauração, com uso intensivo, duas ou mais."),
            ("O meu ar condicionado pinga água. É grave?",
             "Normalmente é um problema de drenagem: tubo de escoamento entupido, mal inclinado ou tabuleiro sujo. Convém resolver depressa para evitar danos na parede e bolores."),
            ("Reparam a marca do meu ar condicionado?",
             "Envie-nos a marca, o modelo e uma fotografia da unidade. Confirmamos logo se podemos ajudar e qual o próximo passo."),
            ("Porque é que o ar condicionado não arrefece?",
             "As causas mais comuns são filtros e baterias sujos, falta de gás por fuga, avaria no ventilador ou no compressor, ou problemas elétricos. Só um diagnóstico técnico confirma."),
        ],
        "fotos": ["1792799881226-e841c0f9c125", "1718203862467-c33159fdc504"],
    },
    {
        "slug": "bombas-de-calor", "nome": "Bombas de calor", "icone": "flame", "tag": "Aquecimento",
        "title": "Bombas de Calor: Instalação e Assistência Técnica | AMPLA",
        "description": "Instalação, manutenção e reparação de bombas de calor para águas quentes sanitárias (AQS), aquecimento central e piso radiante em Lisboa, Santa Maria da Feira e Algarve.",
        "h1": "Bombas de calor: instalação, manutenção e assistência",
        "lead": "Águas quentes e aquecimento com muito menos consumo. Instalamos, mantemos e reparamos bombas de calor em habitações, empresas e alojamentos.",
        "hero": "1776860155275-eee24bfb1dee", "card": "1776860150305-108ed577d7d4",
        "resumo": "Manutenção, reparação, troca de peças e instalação de bombas de calor para águas quentes e aquecimento.",
        "fazemos": FAZEMOS,
        "equipamentos": "Bombas de calor para águas quentes sanitárias (AQS), aquecimento central e piso radiante.",
        "seccoes": [
            ("Uma solução eficiente para aquecer água e espaços",
             ["A bomba de calor retira energia do ar exterior para aquecer água e ambientes. Por cada unidade de eletricidade, entrega várias de calor, o que a torna uma das soluções mais económicas para AQS e aquecimento.",
              "A AMPLA avalia o espaço, o equipamento, a instalação existente e as necessidades reais de utilização, para propor uma solução eficiente, segura e à medida."]),
            ("Assistência técnica a bombas de calor",
             ["Quando a bomba de calor perde rendimento, faz ruído, bloqueia ou gasta mais do que devia, é preciso uma avaliação técnica. Verificamos componentes elétricos, hidráulicos e frigoríficos e resolvemos a causa."]),
            ("Instalação correta, mais anos de vida",
             ["A instalação influencia diretamente o desempenho e a durabilidade. Dimensionamos o equipamento, escolhemos a localização certa e deixamos tudo testado. A manutenção regular mantém a eficiência e prepara o sistema para os meses de maior uso."]),
        ],
        "sinais": ["Falta de água quente ou demora a aquecer.", "Códigos de erro no painel.", "Ruído ou vibração anormal.",
                   "Consumo de eletricidade elevado.", "Desliga sozinha ou entra em bloqueio.", "Fugas de água junto ao depósito."],
        "faq": [
            ("Vale a pena trocar a caldeira por uma bomba de calor?",
             "Em muitas casas sim: a bomba de calor gasta bastante menos energia para aquecer a mesma água. Avaliamos o consumo e o espaço disponível antes de recomendar."),
            ("A bomba de calor precisa de manutenção?",
             "Sim. Uma revisão anual verifica o circuito frigorífico, o ânodo do depósito, as ligações e os filtros, e evita avarias e perda de rendimento."),
            ("Fazem bombas de calor para aquecimento central?",
             "Sim. Instalamos e mantemos bombas de calor ar-água para radiadores, piso radiante e ventiloconvetores."),
        ],
        "fotos": ["1776860150272-653efc74193c", "1700124113583-81aa99ea2aa2"],
    },
    {
        "slug": "vrv-vrf", "nome": "VRV / VRF", "icone": "building", "tag": "Empresas",
        "title": "Sistemas VRV e VRF: Instalação e Manutenção | AMPLA",
        "description": "Instalação, manutenção e reparação de sistemas VRV e VRF para escritórios, hotéis, lojas e edifícios em Lisboa, Santa Maria da Feira e Algarve.",
        "h1": "Sistemas VRV e VRF para empresas e edifícios",
        "lead": "Climatização centralizada de grande capacidade para escritórios, hotéis, lojas e condomínios. Instalação, manutenção e assistência técnica.",
        "hero": "1681042803902-f79c240d8f03", "card": "1705444509014-fed54b6191bf",
        "resumo": "Manutenção, reparação, troca de peças e instalação de sistemas VRV e VRF em escritórios, hotéis e lojas.",
        "fazemos": FAZEMOS,
        "equipamentos": "Sistemas VRV e VRF, com unidades interiores de conduta, cassete e parede.",
        "seccoes": [
            ("Climatização eficiente para espaços grandes",
             ["Os sistemas VRV e VRF ligam várias unidades interiores a uma só unidade exterior e ajustam o caudal de refrigerante a cada divisão. O resultado é conforto individual por zona e consumos mais baixos do que vários equipamentos independentes."]),
            ("Manutenção que evita paragens",
             ["Num escritório, hotel ou loja, uma avaria na climatização afeta clientes e equipas. A manutenção programada verifica pressões, comunicações, filtros, drenagens e componentes elétricos, e antecipa problemas antes de pararem o sistema."]),
            ("Diagnóstico de avarias",
             ["Códigos de erro, falhas de comunicação, unidades que não arrefecem ou compressores em bloqueio exigem técnicos com experiência em expansão direta. Fazemos o diagnóstico, explicamos o problema e apresentamos o orçamento antes de reparar."]),
        ],
        "sinais": ["Códigos de erro em uma ou mais unidades.", "Divisões que não chegam à temperatura.", "Falhas de comunicação entre unidades.",
                   "Ruído anormal na unidade exterior.", "Consumo energético a subir.", "Sistema sem manutenção há mais de um ano."],
        "faq": [
            ("Qual a diferença entre VRV e VRF?",
             "É a mesma tecnologia: VRV é a designação usada por um fabricante e VRF a designação genérica. Ambos controlam o volume de refrigerante para cada unidade interior."),
            ("Fazem contratos de manutenção para empresas?",
             "Sim. Definimos um plano de visitas à medida do edifício e do número de equipamentos, com prioridade em avarias."),
        ],
        "fotos": ["1705579604902-eb832f58bf85", "1776860154052-d91c90b25c59"],
    },
    {
        "slug": "paineis-solares", "nome": "Painéis solares", "icone": "sun", "tag": "Energia",
        "title": "Painéis Solares: Instalação e Manutenção | AMPLA",
        "description": "Instalação, manutenção e reparação de painéis solares térmicos, termossifões e sistemas solares para águas quentes em Lisboa, Santa Maria da Feira e Algarve.",
        "h1": "Painéis solares para águas quentes e poupança de energia",
        "lead": "Aproveite o sol de Portugal para aquecer a água da sua casa ou negócio. Instalação, manutenção e reparação de sistemas solares.",
        "hero": "1624397640148-949b1732bb0a", "card": "1655300256335-beef51a914fe",
        "resumo": "Manutenção, reparação, troca de peças e instalação de painéis solares térmicos e termossifões.",
        "fazemos": FAZEMOS,
        "equipamentos": "Painéis solares térmicos, termossifões e sistemas solares para águas quentes (AQS).",
        "seccoes": [
            ("Água quente com energia gratuita",
             ["Portugal tem dos níveis de radiação solar mais altos da Europa. Um sistema solar térmico bem dimensionado assegura grande parte da água quente de uma casa durante o ano e reduz o uso de gás ou eletricidade."]),
            ("Termossifão ou sistema forçado?",
             ["O termossifão é simples e não precisa de bomba: o depósito fica junto aos coletores. O sistema forçado coloca o depósito dentro de casa e usa um grupo de circulação. Avaliamos o telhado, o consumo e o espaço para recomendar a melhor opção."]),
            ("Manutenção para manter o rendimento",
             ["Com o tempo, o fluido solar degrada-se, os coletores acumulam sujidade e podem surgir fugas. Uma revisão periódica mantém o rendimento e prolonga a vida do sistema."]),
        ],
        "sinais": ["A água já não aquece como antes.", "Fugas no telhado ou junto ao depósito.", "Pressão do circuito a baixar.",
                   "Coletores sujos ou vidros partidos.", "Ruídos no grupo de circulação.", "Sistema sem revisão há vários anos."],
        "faq": [
            ("Os painéis solares funcionam no inverno?",
             "Sim, com menor rendimento. Nos dias sem sol, o apoio é feito por resistência elétrica, caldeira ou bomba de calor."),
            ("Fazem manutenção a termossifões já instalados?",
             "Sim. Fazemos revisão, troca de fluido, reparação de fugas e substituição de componentes em sistemas já instalados."),
        ],
        "fotos": ["1694248407533-d74c41fb5b68", "1613665813446-82a78c468a1d"],
    },
    {
        "slug": "caldeiras", "nome": "Caldeiras", "icone": "drop", "tag": "Águas quentes",
        "title": "Caldeiras e Aquecimento Central: Assistência Técnica | AMPLA",
        "description": "Instalação, manutenção e reparação de caldeiras, sistemas de aquecimento de águas e aquecimento central em Lisboa, Santa Maria da Feira e Algarve.",
        "h1": "Caldeiras e aquecimento central",
        "lead": "Água quente sem falhas e aquecimento central em bom estado. Instalamos, revemos e reparamos caldeiras.",
        "hero": "1650551182956-47efa0f90b64", "card": "1518276779712-dfdcb9daa7a1",
        "resumo": "Manutenção, reparação, troca de peças e instalação de caldeiras e aquecimento central.",
        "fazemos": FAZEMOS,
        "equipamentos": "Caldeiras elétricas e a gasóleo, aquecimento central, radiadores e termoacumuladores.",
        "seccoes": [
            ("Água quente quando precisa",
             ["Uma caldeira que falha deixa a casa sem água quente. Diagnosticamos a avaria, substituímos as peças necessárias ou indicamos o equipamento mais adequado quando a reparação não compensa."]),
            ("Revisão anual: segurança e economia",
             ["A revisão verifica a combustão, a exaustão, as ligações e os componentes de segurança. Um equipamento revisto é mais seguro, gasta menos e dura mais."]),
            ("Aquecimento central",
             ["Instalamos e mantemos sistemas de aquecimento central com radiadores ou piso radiante, com caldeira ou bomba de calor, e equilibramos o circuito para aquecer toda a casa por igual."]),
        ],
        "sinais": ["A água sai morna ou a temperatura oscila.", "A caldeira não acende ou desliga-se sozinha.", "Radiadores frios em parte da casa.",
                   "Perda de pressão na caldeira.", "Cheiros ou ruídos anormais.", "Equipamento sem revisão há mais de um ano."],
        "faq": [
            ("Com que frequência devo rever a caldeira?",
             "Recomendamos uma revisão por ano, idealmente antes do inverno."),
            ("Compensa reparar ou trocar a caldeira?",
             "Depende da idade e da avaria. Depois do diagnóstico dizemos com clareza se compensa reparar ou substituir, e apresentamos as duas opções."),
        ],
        "fotos": ["1650551182991-b07558247564", "1518276779712-dfdcb9daa7a1"],
    },
    {
        "slug": "instalacao-ar-condicionado", "nome": "Instalação de ar condicionado", "icone": "snow", "tag": "Instalação",
        "title": "Instalação de Ar Condicionado em Lisboa e Margem Sul | AMPLA",
        "description": "Venda e instalação de ar condicionado split, multi-split, condutas e cassete em Lisboa, Margem Sul, Sintra, Cascais, Santa Maria da Feira e Algarve. Orçamento sem compromisso.",
        "h1": "Instalação de ar condicionado com orçamento sem compromisso",
        "lead": "Escolhemos o equipamento certo para cada divisão, instalamos com acabamento cuidado e deixamos tudo testado. Para casas, lojas, escritórios e alojamentos.",
        "hero": "1761330440311-16e160cad236", "card": "1761330439671-a7f20c285c5e",
        "resumo": "Orçamentação e instalação de ar condicionado novo, com manutenção, reparação e troca de peças.",
        "fazemos": FAZEMOS,
        "equipamentos": "Split, multi-split, condutas, cassete, teto e chão.",
        "seccoes": [
            ("O equipamento certo para cada espaço",
             ["Um ar condicionado subdimensionado trabalha sempre no limite e gasta mais; um sobredimensionado liga e desliga constantemente e não dá conforto. Antes de propor, avaliamos a área, a exposição solar, o isolamento e o uso de cada divisão.",
              "Com essa avaliação, recomendamos a solução mais adequada: um split por divisão, um multi-split com uma só unidade exterior, ou um sistema de condutas escondido no teto."]),
            ("Instalação limpa e bem acabada",
             ["Escolhemos com o cliente a posição das unidades, o percurso das tubagens e o escoamento da água. Fazemos o vácuo ao circuito, verificamos as ligações e deixamos o equipamento testado e a funcionar."]),
            ("Split, multi-split ou condutas?",
             ["O split é a solução mais simples e económica para uma divisão. O multi-split liga várias unidades interiores a uma só exterior, ideal quando há pouco espaço na fachada. As condutas distribuem o ar por grelhas discretas e são a opção mais elegante em obras e remodelações."]),
            ("Depois da instalação",
             ["Explicamos como utilizar o equipamento para poupar energia e recomendamos um plano de manutenção, que mantém a eficiência e prolonga a vida útil do aparelho."]),
        ],
        "sinais": ["A casa aquece demasiado no verão.", "Divisões frias e húmidas no inverno.", "Equipamento antigo que gasta muito.",
                   "Obra ou remodelação em curso.", "Loja ou escritório sem climatização.", "Alojamento local a preparar para hóspedes."],
        "faq": [
            ("Quanto tempo demora a instalação de um ar condicionado?",
             "Depende do número de unidades e do percurso das tubagens. Um split simples é mais rápido do que um multi-split ou condutas. Indicamos o prazo no orçamento."),
            ("Posso comprar o equipamento e a AMPLA só instala?",
             "Sim. Instalamos equipamento fornecido pelo cliente ou fornecemos nós o equipamento, conforme preferir."),
            ("Que potência preciso para a minha sala?",
             "Depende da área, da orientação solar, do isolamento e das janelas. Na avaliação calculamos a potência certa, para não gastar a mais nem ficar sem conforto."),
            ("O pedido de orçamento obriga a alguma coisa?",
             "Não, o pedido de orçamento é sem compromisso. Envie fotos do local e as medidas aproximadas para acelerar."),
        ],
        "fotos": ["1761330439671-a7f20c285c5e", "1700124113583-81aa99ea2aa2"],
    },
]
AREAS = [
    {"id": "climatizacao", "url": "/climatizacao/", "nome": "Climatização", "menu": "Climatização", "icone": "snow",
     "img": "1705579605238-24a90c8799c5", "alt": "Técnico junto a unidades de climatização na cobertura de um edifício",
     "desc": "Manutenção, reparação e instalação de ar condicionado e sistemas VRV/VRF.",
     "servicos": ["reparacao-ar-condicionado", "instalacao-ar-condicionado", "vrv-vrf"],
     "title": "Climatização em Lisboa: Ar Condicionado e VRV/VRF | AMPLA",
     "description": "Climatização para casas e empresas: reparação, manutenção e instalação de ar condicionado e sistemas VRV/VRF em Lisboa, Margem Sul, Santa Maria da Feira e Algarve.",
     "h1": "Climatização para casas, empresas e edifícios",
     "lead": "Instalamos, reparamos e mantemos ar condicionado e sistemas VRV/VRF. Explique o que se passa e indicamos o serviço certo.",
     "intro_t": "Tudo começa por medir bem",
     "intro": ["Um bom sistema de climatização começa no dimensionamento. A área, a exposição solar, o isolamento e o uso do espaço decidem a potência e o tipo de equipamento.",
               "Depois da instalação, a manutenção regular mantém o rendimento, controla o consumo e evita avarias nos dias de maior calor."],
     "guia": [("O ar condicionado não arrefece, pinga ou faz ruído", "reparacao-ar-condicionado"),
              ("Quero limpar ou rever o equipamento antes do verão", "reparacao-ar-condicionado"),
              ("Quero pôr ar condicionado em casa ou na loja", "instalacao-ar-condicionado"),
              ("Vou fazer obras e quero condutas no teto", "instalacao-ar-condicionado"),
              ("Tenho um escritório, hotel ou edifício com várias zonas", "vrv-vrf")],
     "faq": [("Compensa reparar ou trocar o ar condicionado?", "Depende da idade, do estado e do custo da avaria. Depois do diagnóstico explicamos as duas opções para poder decidir."),
             ("Split, multi-split ou VRV/VRF: qual escolher?", "O split serve uma divisão. O multi-split serve várias divisões com uma só unidade exterior. O VRV/VRF é indicado para edifícios e espaços com muitas zonas."),
             ("Fazem manutenção para empresas?", "Sim. Combinamos um plano de visitas de acordo com o número e o tipo de equipamentos.")]},
    {"id": "aquecimento", "url": "/aquecimento-aguas-quentes/", "nome": "Aquecimento e águas quentes", "menu": "Aquecimento", "icone": "flame",
     "img": "1776860150305-108ed577d7d4", "alt": "Bomba de calor instalada no jardim de uma moradia",
     "desc": "Manutenção, reparação e instalação de bombas de calor e caldeiras.",
     "servicos": ["bombas-de-calor", "caldeiras"],
     "title": "Aquecimento e Águas Quentes: Bombas de Calor e Caldeiras | AMPLA",
     "description": "Bombas de calor, caldeiras e aquecimento central: instalação, manutenção e reparação em Lisboa, Margem Sul, Santa Maria da Feira e Algarve.",
     "h1": "Aquecimento e águas quentes sem falhas",
     "lead": "Instalamos, reparamos e mantemos bombas de calor e caldeiras para casas, empresas e alojamentos.",
     "intro_t": "Água quente e conforto no inverno",
     "intro": ["A solução certa depende do consumo de água quente, do espaço disponível e do que já está instalado. Avaliamos estes pontos antes de recomendar um equipamento.",
               "Também prestamos assistência a equipamentos existentes: diagnóstico da avaria, reparação e revisão para manter a segurança e o rendimento."],
     "guia": [("Fiquei sem água quente", "caldeiras"),
              ("A caldeira não acende ou desliga-se sozinha", "caldeiras"),
              ("Os radiadores não aquecem por igual", "caldeiras"),
              ("Quero gastar menos energia a aquecer água", "bombas-de-calor"),
              ("A bomba de calor mostra um erro ou faz ruído", "bombas-de-calor")],
     "faq": [("Bomba de calor ou caldeira?", "A bomba de calor consome menos energia, mas precisa de espaço para a unidade exterior e o depósito. A caldeira adapta-se bem a instalações de aquecimento central já existentes. Ajudamos a comparar para o seu caso."),
             ("Quando devo fazer a revisão?", "Uma vez por ano, de preferência antes do inverno, tanto em caldeiras como em bombas de calor."),
             ("A bomba de calor também aquece a casa?", "Sim, os modelos ar-água podem alimentar radiadores, piso radiante ou ventiloconvetores, além da água quente.")]},
    {"id": "solar", "url": "/paineis-solares/", "nome": "Energia solar", "menu": "Energia solar", "icone": "sun",
     "img": "1624397640148-949b1732bb0a", "alt": "Técnico a colocar um painel solar num telhado",
     "desc": "Manutenção, reparação e instalação de painéis solares e termossifões.",
     "servicos": ["paineis-solares"]},
]
ORDEM = ["reparacao-ar-condicionado", "instalacao-ar-condicionado", "bombas-de-calor", "vrv-vrf", "paineis-solares", "caldeiras"]
SERVICOS.sort(key=lambda s: ORDEM.index(s["slug"]))
POR_SLUG = {s["slug"]: s for s in SERVICOS}
AREA_DE = {sl: a for a in AREAS for sl in a["servicos"]}


# ----------------------------------------------------------------- blocos comuns
def schema_empresa():
    def morada(m):
        return {"@type": "PostalAddress", "streetAddress": m["rua"], "postalCode": m["cp"],
                "addressLocality": m["cidade"], "addressRegion": m["regiao"], "addressCountry": "PT"}
    principal, feira = EMPRESA["moradas"]
    return {
        "@context": "https://schema.org",
        "@type": "HVACBusiness",
        "@id": f"{DOMINIO}/#empresa",
        "name": EMPRESA["nome"],
        "alternateName": EMPRESA["nome_completo"],
        "slogan": EMPRESA["slogan"],
        "url": f"{DOMINIO}/",
        "logo": f"{DOMINIO}/assets/ampla-logo.svg",
        "image": PUBLICADO + foto(SERVICOS[0]["hero"]),
        "telephone": EMPRESA["telefone"],
        "email": EMPRESA["email"],
        "address": morada(principal),
        "department": [{"@type": "HVACBusiness", "name": f"AMPLA {feira['local']}", "telephone": EMPRESA["telefone"],
                        "address": morada(feira)}],
        "areaServed": [{"@type": "Place", "name": z} for z in EMPRESA["zonas"]],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Serviços",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["nome"],
                                                 "url": f"{DOMINIO}/{s['slug']}/"}} for s in SERVICOS]},
    }


def schema_migalhas(itens):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{DOMINIO}{u}"}
                                for i, (n, u) in enumerate(itens)]}


def schema_faq(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


IDIOMAS = [("pt", "pt-PT", "PT", "Português", "f-pt", "Idioma"), ("en", "en", "EN", "English", "f-gb", "Language"), ("es", "es", "ES", "Español", "f-es", "Idioma")]


def url_idioma(caminho, lingua):
    """Endereço da mesma página noutro idioma (o português fica na raiz)."""
    if caminho == "/404.html":
        caminho = "/"
    return caminho if lingua == "pt" else f"/{lingua}{caminho}"


def seletor(caminho, lingua="pt"):
    atual = next(i for i in IDIOMAS if i[0] == lingua)
    opcoes = "".join(
        f'<li><a href="{url_idioma(caminho, c)}" hreflang="{h}" lang="{h}"{' aria-current="true"' if c == lingua else ''}>'
        f'<svg class="bandeira" aria-hidden="true"><use href="#{f}"/></svg>{nome}</a></li>'
        for c, h, _, nome, f, _ in IDIOMAS)
    return (f'<!--idioma--><div class="idioma"><button type="button" class="idioma-btn" aria-expanded="false" '
            f'aria-label="{atual[5]}: {atual[3]}"><svg class="bandeira" aria-hidden="true"><use href="#{atual[4]}"/></svg>'
            f'<span>{atual[2]}</span>{ic("chev", " class=" + chr(34) + "chev" + chr(34))}</button>'
            f'<ul class="idioma-lista">{opcoes}</ul></div><!--/idioma-->')


def alternativas(caminho):
    if caminho == "/404.html":
        return ""
    ls = [f'<link rel="alternate" hreflang="{h}" href="{DOMINIO}{url_idioma(caminho, c)}">' for c, h, *_ in IDIOMAS]
    return "\n".join(ls + [f'<link rel="alternate" hreflang="x-default" href="{DOMINIO}{caminho}">'])


def cabecalho(atual, caminho="/"):
    area_atual = next((a["id"] for a in AREAS if atual == a["id"] or atual in a["servicos"]), "")

    def item(nome, url, chave, classe=""):
        cur = CUR if atual == chave else ""
        return f'<li{classe}><a href="{url}"{cur}>{nome}</a></li>'

    def item_area(a):
        marca = CUR if atual == a["id"] or a["url"] == f"/{atual}/" else (' class="ativa"' if area_atual == a["id"] else "")
        ligacao = f'<a href="{a["url"]}"{marca}>{a["menu"]}</a>'
        if len(a["servicos"]) == 1:
            return f"<li>{ligacao}</li>"
        sub = "".join(f'<a href="/{sl}/"{CUR if atual == sl else ""}>{POR_SLUG[sl]["nome"]}</a>' for sl in a["servicos"])
        return (f'<li class="has-sub">{ligacao}<button type="button" aria-expanded="false" aria-label="Ver serviços de {a["nome"].lower()}">'
                f'{ic("chev", chr(32) + "class=" + chr(34) + "chev" + chr(34))}</button><div class="sub">{sub}</div></li>')
    return f"""<a class="skip" href="#conteudo">Saltar para o conteúdo</a>
<header class="site-header">
<div class="wrap topo-marca">
  <div class="topo-lado">
    <a href="tel:{EMPRESA['tel_link']}">{ic('phone')}<span><b>{EMPRESA['telefone']}</b><small>Chamada para rede móvel nacional</small></span></a>
    <a href="mailto:{EMPRESA['email']}">{ic('mail')}<span><b>{EMPRESA['email']}</b><small>Envie-nos o seu pedido</small></span></a>
  </div>
  <a href="/" class="marca" aria-label="Ampla, página inicial"><img src="/assets/ampla-logo.svg" alt="AMPLA, Climatização e Tecnologia" width="176" height="176"></a>
  <div class="topo-lado topo-dir">
    {''.join(f"<a href='/contactos/'>{ic('pin')}<span><b>{m['local']}</b><small>{m['rua'].split(',')[0]}</small></span></a>" for m in EMPRESA['moradas'])}
  </div>
</div>
<div class="wrap nav">
  <ul class="menu" id="menu">
    {item('Início', '/', 'inicio', ' class="so-movel"')}
    {''.join(item_area(a) for a in AREAS)}
    {item('Sobre', '/sobre/', 'sobre')}
    {item('Contactos', '/contactos/', 'contactos')}
  </ul>
  <div class="nav-cta">{seletor(caminho)}<a class="nav-tel" href="tel:{EMPRESA['tel_link']}">{EMPRESA['telefone'].replace('+351 ', '')}</a><a class="btn btn-blue" href="/contactos/">Pedir orçamento</a>
  <button class="burger" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu">{ic('menu')}</button></div>
</div></header>"""


def rodape():
    def coluna(a):
        outros = "".join(f'<li><a href="/{sl}/">{POR_SLUG[sl]["nome"]}</a></li>' for sl in a["servicos"])
        return f'<h3><a href="{a["url"]}">{a["nome"]}</a></h3><ul>{outros}</ul>'
    moradas = "".join(f'<li><b>{m["local"]}</b>{m["rua"]}, {m["cp"]} {m["cidade"]}</li>' for m in EMPRESA["moradas"])
    return f"""<footer class="site-footer"><div class="wrap">
  <div class="foot">
    <div>{coluna(AREAS[0])}</div>
    <div>{coluna(AREAS[1])}</div>
    <div>{coluna(AREAS[2])}</div>
    <div class="foot-contactos"><h3>Contactos</h3><ul>
      <li><a href="tel:{EMPRESA['tel_link']}">{EMPRESA['telefone']}</a> <small>(rede móvel nacional)</small></li>
      <li><a href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a></li></ul></div>
    <div class="foot-moradas"><h3>Moradas</h3><ul>{moradas}</ul></div>
  </div>
  <div class="foot-bottom"><span>{EMPRESA['nome_completo']}. Todos os direitos reservados.</span><span class="foot-links"><a href="/sobre/">Sobre</a><a href="/contactos/">Contactos</a><a href="/politica-de-privacidade/">Política de Privacidade</a><a href="https://www.livroreclamacoes.pt/" target="_blank" rel="noopener">Livro de Reclamações</a></span></div>
</div></footer>
<a class="float-wa" href="{wa('Olá AMPLA, preciso de assistência técnica.')}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">{ic('wa')}</a>
<nav class="mbar" aria-label="Contacto rápido"><a href="tel:{EMPRESA['tel_link']}">{ic('phone')}Ligar</a><a href="{wa('Olá AMPLA, preciso de assistência técnica.')}" target="_blank" rel="noopener">{ic('wa')}WhatsApp</a></nav>"""


def pagina(caminho, title, description, corpo, atual, schemas=(), imagem=None, tipo="website", preload=None):
    url = f"{DOMINIO}{caminho}"
    imagem = imagem or foto(SERVICOS[0]["hero"], 1200)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in [schema_empresa(), *schemas])
    pre = f'<link rel="preload" as="image" href="{preload}" fetchpriority="high">' if preload else ""
    return f"""<!DOCTYPE html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
{alternativas(caminho)}
<meta name="theme-color" content="#0A0A0A">
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="pt_PT">
<meta property="og:site_name" content="{EMPRESA['nome_completo']}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{PUBLICADO}{imagem}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
{pre}
<script>document.documentElement.className="js"</script>
<link rel="stylesheet" href="/assets/site.css?v={VERSAO}">
{ld}
</head>
<body{' class="inicio"' if atual == "inicio" else ""}>
{ICONES}
{cabecalho(atual, caminho)}
<main id="conteudo">
{corpo}
</main>
{rodape()}
<script src="/assets/site.js?v={VERSAO}" defer></script>
</body>
</html>
"""


def cartoes_servicos(excluir=None):
    out = []
    lista = SERVICOS
    if excluir:
        area = AREA_DE[excluir]["id"]
        lista = sorted((s for s in SERVICOS if s["slug"] != excluir), key=lambda s: AREA_DE[s["slug"]]["id"] != area)[:3]
    for s in lista:
        out.append(f"""<a class="card reveal" href="/{s['slug']}/">
  <div class="card-img"><span class="tag">{s['tag']}</span><img loading="lazy" src="{foto(s['card'], 800)}" alt="{escape(s['nome'])}" width="800" height="500"></div>
  <div class="card-body"><h3>{s['nome']}</h3><p>{s['resumo']}</p><span class="more">Ver serviço {ic('arrow')}</span></div>
</a>""")
    return "\n".join(out)


def bloco_zonas(h="Onde trabalhamos"):
    zonas = "".join(f"<span>{ic('pin')}{z}</span>" for z in EMPRESA["zonas"])
    mor = "".join(f"""<div class="office"><h3>{ic('pin')}{m['local']}</h3><p>{m['rua']}<br>{m['cp']} {m['cidade']}</p>
<a href="https://www.google.com/maps/search/?api=1&query={escape(m['rua'] + ', ' + m['cp'] + ' ' + m['cidade'])}" target="_blank" rel="noopener">Ver no mapa</a></div>""" for m in EMPRESA["moradas"])
    return f"""<section class="section grey"><div class="wrap">
  <div class="head reveal"><h2>{h}</h2>
  <p>Temos morada em Lisboa e em Santa Maria da Feira, e fazemos serviço nestas zonas.</p></div>
  <div class="zones reveal">{zonas}</div>
  <div class="offices reveal">{mor}</div>
</div></section>"""


def bloco_cta(titulo="Precisa de ajuda técnica?", texto="Diga-nos a zona, o equipamento e o problema. Respondemos com o próximo passo."):
    return f"""<section class="section tight"><div class="wrap"><div class="cta reveal">
  <div><h2>{titulo}</h2><p>{texto}</p></div>
  <div class="btns"><a class="btn btn-blue" href="{wa('Olá AMPLA, preciso de assistência técnica.')}" target="_blank" rel="noopener">{ic('wa')}WhatsApp</a>
  <a class="btn btn-line" href="tel:{EMPRESA['tel_link']}">{ic('phone')}{EMPRESA['telefone']}</a></div>
</div></div></section>"""


def bloco_faq(faq, titulo="Perguntas frequentes"):
    itens = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in faq)
    return f"""<section class="section"><div class="wrap">
  <div class="head reveal"><h2>{titulo}</h2></div>
  <div class="faq reveal">{itens}</div>
</div></section>"""


def formulario(servico_pre=None, compacto=False):
    chips = "".join(f'<label><input type="checkbox" name="servico" value="{s["nome"]}"{" checked" if s["slug"] == servico_pre else ""}><span>{s["nome"]}</span></label>' for s in SERVICOS)
    zonas = "".join(f"<option>{z}</option>" for z in EMPRESA["zonas"])
    email = "" if compacto else '<div class="field"><label for="f-email">Email (opcional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>'
    return f"""<form class="form js-pedido reveal" novalidate>
  <h2>Pedido de assistência</h2>
  <p class="hint">Preencha e envie por WhatsApp ou email. Indique a marca, o modelo e os sintomas para acelerar o atendimento.</p>
  <div class="row">
    <div class="field"><label for="f-nome">Nome</label><input id="f-nome" name="nome" autocomplete="name" required></div>
    <div class="field"><label for="f-tel">Telefone</label><input id="f-tel" name="telefone" type="tel" inputmode="tel" autocomplete="tel" required></div>
  </div>
  {email}
  <div class="field"><label for="f-local">Localidade</label><input id="f-local" name="localidade" list="zonas-l" placeholder="Ex.: Almada"><datalist id="zonas-l">{zonas}</datalist></div>
  <div class="field"><span class="label" id="lbl-s">Serviço pretendido</span><div class="chips" role="group" aria-labelledby="lbl-s">{chips}</div></div>
  <div class="field"><span class="label" id="lbl-p">Tipo de pedido</span><div class="chips" role="radiogroup" aria-labelledby="lbl-p">
    <label><input type="radio" name="pedido" value="Reparação" checked><span>Reparação</span></label>
    <label><input type="radio" name="pedido" value="Instalação"><span>Instalação</span></label>
    <label><input type="radio" name="pedido" value="Manutenção"><span>Manutenção</span></label>
    <label><input type="radio" name="pedido" value="Orçamento"><span>Orçamento</span></label>
  </div></div>
  <div class="field"><label for="f-msg">Mensagem</label><textarea id="f-msg" name="mensagem" placeholder="Ex.: ar condicionado Daikin na sala não arrefece e pinga água."></textarea></div>
  <div class="btns"><button type="submit" class="btn btn-blue" data-via="wa">{ic('wa')}Enviar por WhatsApp</button>
  <button type="submit" class="btn btn-black" data-via="mail">{ic('mail')}Enviar por email</button></div>
  <p class="err" role="alert">Indique o seu nome e telefone para podermos responder.</p>
  <p class="note">Os seus dados servem apenas para responder a este pedido. Saiba mais na <a href="/politica-de-privacidade/">Política de Privacidade</a>.</p>
</form>"""


def hero_interior(h1, lead, img, migalhas, eyebrow, ctas=True):
    crumbs = "".join(f'<li><a href="{u}">{n}</a></li>' if i < len(migalhas) - 1 else f'<li aria-current="page">{n}</li>'
                     for i, (n, u) in enumerate(migalhas))
    botoes = f"""<div class="btns"><a class="btn btn-blue" href="{wa('Olá AMPLA, preciso de assistência: ' + h1)}" target="_blank" rel="noopener">{ic('wa')}Pedir assistência</a>
<a class="btn btn-line" href="tel:{EMPRESA['tel_link']}">{ic('phone')}Ligar {EMPRESA['telefone']}</a></div>""" if ctas else ""
    return f"""<section class="page-hero"><div class="hero-bg" style="background-image:url('{foto(img, 1800, 65)}')"></div>
<div class="wrap"><nav aria-label="Migalhas"><ol class="crumbs">{crumbs}</ol></nav>
<h1>{h1}</h1><p class="lead">{lead}</p>{botoes}</div></section>"""


def aside(atual=None):
    links = "".join(f'<li><a href="/{s["slug"]}/"{CUR if s["slug"] == atual else ""}>{s["nome"]}{ic("arrow")}</a></li>' for s in SERVICOS)
    mor = "".join(f'<div class="contact-line">{ic("pin")}<span><small>{m["local"]}</small><b>{m["rua"]}, {m["cp"]} {m["cidade"]}</b></span></div>' for m in EMPRESA["moradas"])
    return f"""<aside class="aside">
  <div class="box black"><h3>Contacto rápido</h3>
    <div class="contact-line">{ic('phone')}<span><small>Telefone (rede móvel nacional)</small><b>{EMPRESA['telefone']}</b></span></div>
    <div class="contact-line">{ic('mail')}<span><small>Email</small><b>{EMPRESA['email']}</b></span></div>
    {mor}
    <a class="btn btn-blue" href="{wa('Olá AMPLA, preciso de assistência técnica.')}" target="_blank" rel="noopener">{ic('wa')}WhatsApp</a>
    <a class="btn btn-line" href="tel:{EMPRESA['tel_link']}">{ic('phone')}Ligar agora</a>
  </div>
  <div class="box"><h3>Serviços</h3><ul class="mini">{links}</ul></div>
</aside>"""


def grelha_areas():
    out = []
    for a in AREAS:
        links = "".join(f'<li><a href="/{sl}/">{POR_SLUG[sl]["nome"]}{ic("arrow")}</a></li>' for sl in a["servicos"])
        out.append(f"""<article class="area reveal">
  <a class="area-foto" href="{a['url']}" tabindex="-1" aria-hidden="true"><img loading="lazy" src="{foto(a['img'], 900)}" alt="" width="900" height="675"></a>
  <h3><a href="{a['url']}">{a['nome']}</a></h3><p>{a['desc']}</p>
  <ul class="area-links">{links}</ul>
</article>""")
    return "\n".join(out)


def faixa_palavras():
    palavras = ["Reparação de ar condicionado", "Instalação de ar condicionado", "Bombas de calor", "VRV / VRF",
                "Painéis solares", "Caldeiras", "Águas quentes", "Manutenção preventiva"]
    linha = "".join(f"<span>{p}</span>" for p in palavras)
    return f'<div class="marquee" aria-hidden="true"><div class="marquee-in">{linha}{linha}</div></div>'


def form_rapido():
    opcoes = "".join(f"<option>{s['nome']}</option>" for s in SERVICOS)
    return f"""<form class="pedido js-pedido" novalidate aria-labelledby="pedido-t">
  <div class="pedido-txt"><h2 id="pedido-t">Peça o seu orçamento</h2><p>Escolha o serviço, deixe o telefone e siga para o WhatsApp.</p></div>
  <div class="campo"><label for="q-serv">Serviço</label><select id="q-serv" name="servico">{opcoes}</select></div>
  <div class="campo"><label for="q-tel">Telefone</label><input id="q-tel" name="telefone" type="tel" inputmode="tel" autocomplete="tel" required></div>
  <button type="submit" class="btn btn-blue" data-via="wa">{ic('wa')}Enviar pedido</button>
  <p class="err" role="alert">Falta o telefone.</p>
</form>"""


def segmentos():
    seg = [("Em casa", "Quartos frescos para dormir, sala quente no inverno e água quente sempre pronta.", "1765274993134-0cd145a53485", "Sala de estar clara e confortável"),
           ("No seu negócio", "Clientes e equipa confortáveis, do abrir ao fechar da porta.", "1776860150250-757406c52438", "Unidades exteriores na fachada de um edifício"),
           ("No edifício inteiro", "Cada piso com a sua temperatura, tudo ligado ao mesmo sistema.", "1776860154052-d91c90b25c59", "Fila de unidades exteriores junto a um edifício")]
    return "".join(f"""<div class="seg reveal"><img loading="lazy" src="{foto(i, 800)}" alt="{alt}" width="800" height="600">
<h3>{n}</h3><p>{d}</p></div>""" for n, d, i, alt in seg)


# ----------------------------------------------------------------- páginas
FAQ_INICIO = [
    ("Quanto custa instalar ar condicionado?", "Depende da área, do número de divisões e do percurso das tubagens. Envie fotografias do espaço e preparamos uma proposta, sem compromisso."),
    ("O meu equipamento avariou. O que devo enviar?", "A marca, o modelo e uma fotografia da unidade ou do código de erro. Com isso percebemos mais depressa o que se passa."),
    ("Vale a pena reparar um equipamento antigo?", "Nem sempre. Depois do diagnóstico, dizemos quanto custa reparar e quanto custa trocar, e a decisão é sua."),
    ("Chegam à minha zona?", "Trabalhamos em Lisboa, Margem Sul, Setúbal, Sintra, Cascais, Santa Maria da Feira e Algarve. Se está perto de uma destas zonas, pergunte-nos."),
]
HERO_INICIO = "1761330440311-16e160cad236"


def gerar_inicio():
    corpo = f"""
<section class="abre"><div class="abre-txt">
    <h1>Conforto, eficiência e tecnologia para o seu espaço</h1>
    <p>Climatização e soluções técnicas para casas, empresas e espaços comerciais.</p>
    <div class="btns"><a class="btn btn-blue" href="#pedido">Pedir orçamento</a>
    <a class="btn btn-claro" href="{wa('Olá Ampla, pretendo informações.')}" target="_blank" rel="noopener">{ic('wa')}Falar no WhatsApp</a></div>
  </div>
  <div class="abre-foto"><img src="{foto(HERO_INICIO, 1400, 75)}" alt="Sala com ar condicionado instalado na parede" width="1400" height="1100" fetchpriority="high"></div>
</section>
<section class="faixa-pedido" id="pedido"><div class="wrap">{form_rapido()}</div></section>
{faixa_palavras()}

<section class="section" id="areas"><div class="wrap">
  <div class="topo reveal"><h2>Escolha por onde começar</h2><p>Três áreas, cada uma com a sua página e os seus serviços.</p></div>
  <div class="areas">{grelha_areas()}</div>
</div></section>

<section class="section grey"><div class="wrap">
  <div class="topo reveal"><h2>Pensado para o sítio onde está</h2><p>Uma casa, uma loja e um edifício não precisam do mesmo. Começamos por perceber como usa o espaço.</p></div>
  <div class="segs">{segmentos()}</div>
</div></section>

<section class="section dark"><div class="wrap">
  <div class="topo reveal"><h2>Quatro passos, sem complicações</h2><p>Sabe sempre em que ponto está o seu pedido.</p></div>
  <ol class="passos">
    <li class="reveal"><h3>Fale connosco</h3><p>Diga-nos onde está e o que precisa. Uma fotografia ajuda muito.</p></li>
    <li class="reveal"><h3>Vemos o caso</h3><p>À distância, quando chega, ou com uma visita ao local.</p></li>
    <li class="reveal"><h3>Recebe o preço</h3><p>Antes de começarmos. Só avança se quiser.</p></li>
    <li class="reveal"><h3>Fica a funcionar</h3><p>Testamos tudo consigo e explicamos como tirar partido do equipamento.</p></li>
  </ol>
</div></section>

{bloco_zonas()}
{bloco_faq(FAQ_INICIO, "Antes de nos ligar")}
{bloco_cta("Vamos tratar disso?", "Conte-nos o que precisa. Uma mensagem chega para começar.")}
"""
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": EMPRESA["nome_completo"], "url": f"{DOMINIO}/", "inLanguage": "pt-PT"}
    return pagina("/", "AMPLA | Climatização, Ar Condicionado e Bombas de Calor em Lisboa",
                  "AMPLA — Climatização e Tecnologia: reparação e instalação de ar condicionado, bombas de calor, VRV/VRF, painéis solares e caldeiras em Lisboa, Margem Sul, Santa Maria da Feira e Algarve.",
                  corpo, "inicio", [site, schema_faq(FAQ_INICIO)], preload=foto(HERO_INICIO, 1400, 75))


def gerar_area(a):
    migalhas = [("Início", "/"), (a["nome"], a["url"])]
    linhas = []
    for sl in a["servicos"]:
        s = POR_SLUG[sl]
        itens = "".join(f"<li>{x}</li>" for x in s["fazemos"][:4])
        linhas.append(f"""<article class="linha reveal">
  <a class="linha-foto" href="/{sl}/" tabindex="-1" aria-hidden="true"><img loading="lazy" src="{foto(s['card'], 1000)}" alt="" width="1000" height="700"></a>
  <div><h3><a href="/{sl}/">{s['nome']}</a></h3><p>{s['resumo']}</p><ul>{itens}</ul>
  <a class="btn btn-black" href="/{sl}/">Ver {s['nome'] if s['nome'].startswith('VRV') else s['nome'][0].lower() + s['nome'][1:]}</a></div>
</article>""")
    guia = "".join(f'<li><a href="/{sl}/"><span>{q}</span><b>{POR_SLUG[sl]["nome"]}{ic("arrow")}</b></a></li>' for q, sl in a["guia"])
    corpo = f"""
{hero_interior(a['h1'], a['lead'], a['img'], migalhas, "")}
<section class="section tight"><div class="wrap intro reveal"><h2 class="h2">{a['intro_t']}</h2><div>{''.join(f'<p>{x}</p>' for x in a['intro'])}</div></div></section>
<section class="section sem-topo"><div class="wrap linhas">{''.join(linhas)}</div></section>
<section class="section grey"><div class="wrap guia-grid">
  <div class="reveal"><h2 class="h2">Não sabe que serviço pedir?</h2><p class="lead-sm">Escolha a frase que mais se parece com o seu caso.</p></div>
  <ul class="guia reveal">{guia}</ul>
</div></section>
{bloco_faq(a['faq'])}
{bloco_zonas(a['nome'] + ' em Lisboa, Santa Maria da Feira e Algarve')}
{bloco_cta()}
"""
    servico = {"@context": "https://schema.org", "@type": "Service", "name": a["nome"], "serviceType": a["nome"],
               "description": a["description"], "url": f"{DOMINIO}{a['url']}", "provider": {"@id": f"{DOMINIO}/#empresa"},
               "areaServed": [{"@type": "Place", "name": z} for z in EMPRESA["zonas"]]}
    return pagina(a["url"], a["title"], a["description"], corpo, a["id"],
                  [servico, schema_faq(a["faq"]), schema_migalhas(migalhas)], imagem=foto(a["img"], 1200), preload=foto(a["img"], 1800, 65))


def gerar_servico(s):
    migalhas = [("Início", "/"), (AREA_DE[s["slug"]]["nome"], AREA_DE[s["slug"]]["url"]), (s["nome"], f"/{s['slug']}/")]
    if AREA_DE[s["slug"]]["url"] == f"/{s['slug']}/":
        migalhas.pop(1)
    seccoes = []
    for i, (h, ps) in enumerate(s["seccoes"]):
        seccoes.append(f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps))
        if i == 0:
            seccoes.append(f'<figure><img loading="lazy" src="{foto(s["fotos"][0], 1200)}" alt="{escape(s["nome"])}: trabalho técnico" width="1200" height="675"></figure>')
            seccoes.append(f"""<div class="callout"><h3>Precisa de assistência?</h3><p>Envie a localidade, a marca, o modelo e o problema. Também pode enviar fotografias do equipamento.</p>
<div class="btns"><a class="btn btn-blue" href="{wa('Olá AMPLA, preciso de assistência: ' + s['nome'])}" target="_blank" rel="noopener">{ic('wa')}Pedir pelo WhatsApp</a></div></div>""")
        if i == 1 and len(s["fotos"]) > 1:
            seccoes.append(f'<figure><img loading="lazy" src="{foto(s["fotos"][1], 1200)}" alt="{escape(s["nome"])}: equipamentos" width="1200" height="675"></figure>')
    fazemos = "".join(f"<li>{f}</li>" for f in s["fazemos"])
    sinais = "".join(f'<div class="sign reveal"><span class="n">{i + 1:02d}</span><p>{x}</p></div>' for i, x in enumerate(s["sinais"]))
    corpo = f"""
{hero_interior(s['h1'], s['lead'], s['hero'], migalhas, AREA_DE[s['slug']]['nome'])}
<section class="section"><div class="wrap content-grid">
  <article class="prose reveal">
    <h2>O que fazemos</h2><ul>{fazemos}</ul>
    <p><b>Equipamentos:</b> {s['equipamentos']}</p>
    {''.join(seccoes)}
  </article>
  {aside(s['slug'])}
</div></section>
<section class="section grey"><div class="wrap">
  <div class="head reveal"><h2>Sinais de que precisa de assistência</h2></div>
  <div class="signs">{sinais}</div>
</div></section>
{bloco_faq(s['faq'])}
{bloco_zonas(s['nome'] + ' em Lisboa, Santa Maria da Feira e Algarve')}
<section class="section"><div class="wrap">
  <div class="head reveal"><h2>Também o podemos ajudar com</h2></div>
  <div class="cards">{cartoes_servicos(excluir=s['slug'])}</div>
</div></section>
<section class="section grey" id="pedido"><div class="wrap contact-grid">
  <div class="reveal"><h2 class="h2">Peça já a sua avaliação.</h2>
  <p class="lead-sm">Indique a zona, o tipo de imóvel e o que precisa: reparação, manutenção, instalação ou avaliação técnica. Respondemos com o próximo passo.</p>
  <ul class="checks"><li>{ic('check')}<div><b>Sem compromisso</b><span>Pedir orçamento não o obriga a avançar.</span></div></li>
  <li>{ic('check')}<div><b>Contacto direto</b><span>Por WhatsApp, telefone ou email.</span></div></li>
  <li>{ic('check')}<div><b>Envie fotografias</b><span>Ajudam a preparar a visita com o material certo.</span></div></li></ul></div>
  {formulario(s['slug'])}
</div></section>
"""
    servico = {"@context": "https://schema.org", "@type": "Service", "name": s["nome"], "serviceType": s["nome"],
               "description": s["description"], "url": f"{DOMINIO}/{s['slug']}/",
               "provider": {"@id": f"{DOMINIO}/#empresa"},
               "areaServed": [{"@type": "Place", "name": z} for z in EMPRESA["zonas"]]}
    return pagina(f"/{s['slug']}/", s["title"], s["description"], corpo, s["slug"],
                  [servico, schema_faq(s["faq"]), schema_migalhas(migalhas)], imagem=foto(s["hero"], 1200), preload=foto(s["hero"], 1800, 65))


def gerar_sobre():
    migalhas = [("Início", "/"), ("Sobre", "/sobre/")]
    corpo = f"""
{hero_interior('Sobre a AMPLA', 'Uma equipa técnica que trata do frio, do calor e da água quente.', '1642749776312-aa42ce20c9f5', migalhas, 'Quem somos')}
<section class="section"><div class="wrap split">
  <div class="split-media reveal"><img loading="lazy" src="{foto('1792799888905-8696bd32a11a', 1000)}" alt="Técnico a reparar uma unidade exterior de ar condicionado" width="1000" height="800"></div>
  <div class="reveal"><h2 class="h2">Gostamos de deixar as coisas a funcionar.</h2>
    <p class="lead-sm">Instalamos e reparamos ar condicionado, bombas de calor, sistemas VRV/VRF, painéis solares e caldeiras.</p>
    <p class="lead-sm" style="margin-top:14px">Tanto vamos a um apartamento com uma só unidade como a um edifício com dezenas. Em todos começamos da mesma forma: ouvir, medir e só depois propor.</p>
  </div>
</div></section>
<section class="section dark"><div class="wrap">
  <div class="head reveal"><h2>Como trabalhamos</h2></div>
  <div class="steps">
    <div class="step reveal"><h3>Diagnóstico honesto</h3><p>Explicamos o problema e as opções, sem trabalhos desnecessários.</p></div>
    <div class="step reveal"><h3>Soluções à medida</h3><p>O equipamento certo para o espaço, o uso e o orçamento.</p></div>
    <div class="step reveal"><h3>Eficiência energética</h3><p>Sistemas bem instalados e mantidos gastam menos e duram mais.</p></div>
    <div class="step reveal"><h3>Proximidade</h3><p>Moradas em Lisboa e Santa Maria da Feira e atendimento no Algarve.</p></div>
  </div>
</div></section>
<section class="section"><div class="wrap">
  <div class="head reveal"><h2>Os nossos serviços</h2></div>
  <div class="cards">{cartoes_servicos()}</div>
</div></section>
{bloco_zonas()}
{bloco_cta('Peça o seu orçamento', 'Conte-nos o que precisa para avaliarmos o projeto e apresentarmos uma proposta ajustada.')}
"""
    sobre = {"@context": "https://schema.org", "@type": "AboutPage", "name": "Sobre a AMPLA", "url": f"{DOMINIO}/sobre/",
             "about": {"@id": f"{DOMINIO}/#empresa"}}
    return pagina("/sobre/", "Sobre a AMPLA | Climatização e Tecnologia",
                  "Conheça a AMPLA, empresa especializada em ar condicionado, bombas de calor, VRV/VRF, painéis solares e aquecimento de águas para casas e empresas.",
                  corpo, "sobre", [sobre, schema_migalhas(migalhas)])


def gerar_contactos():
    migalhas = [("Início", "/"), ("Contactos", "/contactos/")]
    mapas = "".join(f"""<div class="reveal"><h3 style="margin-bottom:10px">{m['local']}</h3>
<iframe class="map" loading="lazy" title="Mapa: AMPLA {m['local']}" referrerpolicy="no-referrer-when-downgrade"
src="https://www.google.com/maps?q={escape(m['rua'] + ', ' + m['cp'] + ' ' + m['cidade'])}&output=embed"></iframe>
<p style="color:var(--muted);margin-top:8px">{m['rua']}, {m['cp']} {m['cidade']}</p></div>""" for m in EMPRESA["moradas"])
    corpo = f"""
{hero_interior('Fale com a AMPLA', 'Peça assistência técnica, instalação, manutenção ou orçamento. Respondemos com o próximo passo.', '1709691928225-ce7874fbdcc6', migalhas, 'Contactos', ctas=False)}
<section class="section"><div class="wrap contact-grid">
  {formulario()}
  <div class="ccards reveal">
    <a class="ccard" href="tel:{EMPRESA['tel_link']}"><span class="ico">{ic('phone')}</span><span><small>Telefone · rede móvel nacional</small><b>{EMPRESA['telefone']}</b></span></a>
    <a class="ccard" href="{wa('Olá AMPLA, pretendo assistência técnica.')}" target="_blank" rel="noopener"><span class="ico">{ic('wa')}</span><span><small>WhatsApp</small><b>Enviar mensagem</b></span></a>
    <a class="ccard" href="mailto:{EMPRESA['email']}"><span class="ico">{ic('mail')}</span><span><small>Email</small><b>{EMPRESA['email']}</b></span></a>
    {''.join(f'<div class="ccard"><span class="ico">{ic("pin")}</span><span><small>{m["local"]}</small><b>{m["rua"]}, {m["cp"]} {m["cidade"]}</b></span></div>' for m in EMPRESA['moradas'])}
    <div class="box"><h3>Como agilizar o atendimento</h3><p style="color:var(--muted);font-size:.95rem">Indique a localidade, o serviço, a marca, o modelo e os sintomas do equipamento. Se possível, diga também a urgência e envie fotografias.</p></div>
  </div>
</div></section>
<section class="section grey"><div class="wrap">
  <div class="head reveal"><h2>Onde estamos</h2><p>Atendimento em Lisboa, Margem Sul, Setúbal, Sintra, Cascais, Santa Maria da Feira e região, Algarve e zonas próximas.</p></div>
  <div class="offices" style="gap:28px">{mapas}</div>
</div></section>
"""
    contacto = {"@context": "https://schema.org", "@type": "ContactPage", "name": "Contactos AMPLA", "url": f"{DOMINIO}/contactos/",
                "about": {"@id": f"{DOMINIO}/#empresa"}}
    return pagina("/contactos/", "Contactos | AMPLA — Climatização e Tecnologia",
                  f"Contacte a AMPLA: {EMPRESA['telefone']}, {EMPRESA['email']}. Moradas em Lisboa e Santa Maria da Feira. Peça assistência técnica, instalação ou orçamento.",
                  corpo, "contactos", [contacto, schema_migalhas(migalhas)])


def gerar_privacidade():
    migalhas = [("Início", "/"), ("Política de Privacidade", "/politica-de-privacidade/")]
    m0 = EMPRESA["moradas"][0]
    sec = [
        ("Quem é o responsável pelos dados",
         [f"O responsável pelo tratamento dos dados pessoais recolhidos neste site é a {EMPRESA['nome_completo']}, com morada em {m0['rua']}, {m0['cp']} {m0['cidade']}. Para qualquer questão sobre privacidade, contacte-nos por email para {EMPRESA['email']} ou pelo telefone {EMPRESA['telefone']}."]),
        ("Que dados recolhemos",
         ["Só recolhemos os dados que nos envia quando pede assistência ou orçamento: nome, telefone, email (opcional), localidade, serviço pretendido e a descrição do pedido. Também podem chegar-nos as fotografias e informações que partilhar por WhatsApp ou email."]),
        ("Como funcionam os formulários",
         ["Os formulários deste site não guardam dados num servidor. Ao carregar em «Enviar», a mensagem é aberta já preenchida na sua aplicação de WhatsApp ou de email, e só é enviada se a confirmar. A partir daí, a conversa fica sujeita também às políticas de privacidade do WhatsApp ou do seu fornecedor de email."]),
        ("Para que usamos os dados",
         ["Usamos os seus dados apenas para responder ao seu pedido, marcar visitas técnicas, preparar orçamentos, prestar o serviço contratado e cumprir obrigações legais, como a faturação. Não vendemos nem cedemos os seus dados a terceiros para fins de marketing."]),
        ("Fundamento legal",
         ["O tratamento baseia-se em diligências pré-contratuais a seu pedido (orçamento e assistência), na execução do contrato de prestação de serviços e no cumprimento de obrigações legais, nos termos do Regulamento Geral sobre a Proteção de Dados (RGPD)."]),
        ("Durante quanto tempo guardamos os dados",
         ["Guardamos os dados enquanto forem necessários para responder ao pedido e prestar o serviço. Os dados de faturação são guardados pelo prazo exigido pela lei fiscal. Os pedidos que não deem origem a serviço são apagados quando deixarem de ser necessários."]),
        ("Serviços de terceiros usados no site",
         ["Para mostrar o site usamos serviços externos que podem receber o seu endereço IP: tipos de letra do Google Fonts e mapas do Google Maps na página de contactos. O site não usa cookies próprios nem ferramentas de publicidade. O Google Maps pode usar cookies próprios quando o mapa é carregado."]),
        ("Os seus direitos",
         [f"Pode, a qualquer momento, pedir acesso, retificação, apagamento ou limitação dos seus dados, opor-se ao tratamento e pedir a portabilidade, enviando um email para {EMPRESA['email']}. Tem também o direito de apresentar reclamação à Comissão Nacional de Proteção de Dados (CNPD), em www.cnpd.pt."]),
        ("Segurança",
         ["Adotamos medidas técnicas e organizativas adequadas para proteger os seus dados contra perda, acesso não autorizado ou divulgação indevida."]),
        ("Alterações a esta política",
         ["Podemos atualizar esta política sempre que necessário."]),
    ]
    corpo_txt = "".join(f"<h2>{h}</h2>" + "".join(f"<p>{x}</p>" for x in ps) for h, ps in sec)
    corpo = f"""
{hero_interior('Política de Privacidade', 'Como a AMPLA trata os dados pessoais que nos envia através deste site, de acordo com o RGPD.', '1698479603408-1a66a6d9e80f', migalhas, 'Privacidade', ctas=False)}
<section class="section"><div class="wrap content-grid">
  <article class="prose">{corpo_txt}</article>
  {aside()}
</div></section>
"""
    return pagina("/politica-de-privacidade/", "Política de Privacidade | AMPLA",
                  "Política de privacidade da AMPLA — Climatização e Tecnologia: que dados recolhemos, para que os usamos e como exercer os seus direitos (RGPD).",
                  corpo, "privacidade", [schema_migalhas(migalhas)])


def data_pt(iso):
    meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
    a, m, d = iso.split("-")
    return f"{int(d)} de {meses[int(m) - 1]} de {a}"


def gerar_404():
    corpo = f"""<section class="section" style="min-height:60vh;display:flex;align-items:center"><div class="wrap center" style="text-align:center">
<h1 class="h2" style="font-size:clamp(2rem,4vw,3rem)">Página não encontrada</h1>
<p class="lead-sm" style="margin:12px auto 28px;max-width:520px">A página que procura não existe ou mudou de endereço.</p>
<div class="btns" style="justify-content:center"><a class="btn btn-blue" href="/">Ir para o início</a><a class="btn btn-black" href="/contactos/">Contactos</a></div>
</div></section>"""
    html = pagina("/404.html", "Página não encontrada | AMPLA", "A página que procura não existe.", corpo, "")
    return html.replace('content="index,follow,max-image-preview:large"', 'content="noindex"')




def escrever(caminho, conteudo):
    destino = RAIZ / caminho
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(conteudo, encoding="utf-8")


def main():
    urls = []
    escrever("index.html", gerar_inicio()); urls.append(("/", "1.0", "weekly"))
    for a in AREAS:
        if "h1" in a:
            escrever(a["url"].strip("/") + "/index.html", gerar_area(a)); urls.append((a["url"], "0.9", "monthly"))
    for s in SERVICOS:
        escrever(f"{s['slug']}/index.html", gerar_servico(s)); urls.append((f"/{s['slug']}/", "0.9", "monthly"))
    escrever("sobre/index.html", gerar_sobre()); urls.append(("/sobre/", "0.6", "yearly"))
    escrever("contactos/index.html", gerar_contactos()); urls.append(("/contactos/", "0.8", "yearly"))
    escrever("politica-de-privacidade/index.html", gerar_privacidade()); urls.append(("/politica-de-privacidade/", "0.2", "yearly"))
    escrever("404.html", gerar_404())
    # Versões em inglês e espanhol, criadas a partir das páginas portuguesas acima.
    import sys
    sys.path.insert(0, str(RAIZ))
    import idiomas
    traduzidas = idiomas.gerar(RAIZ, DOMINIO, [u for u, _, _ in urls], seletor)
    linguas = ["pt"] + sorted({c.split("/")[1] for c in traduzidas})

    def entrada(u, p, f, lingua):
        alt = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{DOMINIO}{url_idioma(u, c)}"/>'
                      for c, h, *_ in IDIOMAS if c in linguas)
        return (f"  <url><loc>{DOMINIO}{url_idioma(u, lingua)}</loc>{alt}<lastmod>{HOJE}</lastmod>"
                f"<changefreq>{f}</changefreq><priority>{p}</priority></url>")
    sitemap = "\n".join(entrada(u, p, f, lingua) for lingua in linguas for u, p, f in urls)
    escrever("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
             f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{sitemap}\n</urlset>\n')
    escrever("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMINIO}/sitemap.xml\n")
    print(f"{len(urls)} páginas em português + {len(traduzidas)} traduzidas + 404, sitemap.xml e robots.txt")


if __name__ == "__main__":
    main()
