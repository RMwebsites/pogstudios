# Builds the 5 static pages from shared parts. Run: python _build.py
# The output (*.html) is what GitHub Pages serves; there is no other build step.
from pathlib import Path

ROOT = Path(__file__).parent
V = "18"  # bump to bust the CSS/JS cache

def t(pt, en):
    return f'<span class="pt">{pt}</span><span class="en">{en}</span>'

IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r=".9" fill="currentColor" stroke="none"/></svg>'
MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 9h14M5 15h14"/></svg>'
CLOSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6 6l12 12M18 6L6 18"/></svg>'
CHEV = '<svg viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M1 1.5l5 5 5-5"/></svg>'
LEFT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M15 4l-8 8 8 8"/></svg>'
RIGHT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M9 4l8 8-8 8"/></svg>'
CURL = '<svg viewBox="0 0 60 30" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" class="draw"><path d="M58 22C44 4 22 2 4 14"/><path d="M4 14l11-1M4 14l4 10"/></svg>'

IG_CO = "https://instagram.com/pogstudios"
IG_RAFA = "https://instagram.com/rafa"
IG_MIGUEL = "https://instagram.com/miguel"
MAIL = "ola@pogstudios.pt"
PHONE = "+351 9XX XXX XXX"

PAGES = [
    ("index.html", t("Início", "Home")),
    ("trabalho.html", t("Trabalho", "Work")),
    ("servicos.html", t("Serviços", "Services")),
    ("estudio.html", t("Estúdio", "Studio")),
    ("contacto.html", t("Contacto", "Contact")),
]

# ---- six fictional concepts (placeholders until real clients exist) ----
PROJECTS = [
    dict(cls="m-tasca", slug="tasca-do-largo", cards=[('Bacalhau à Brás', '14 €'), ('Polvo à lagareiro', '19 €'), ('Pastel de nata', '2 €')], tagline="Aberto hoje", name="Tasca do Largo", url="tascadolargo.pt",
         nav=["Menu", "Reservas", "Contacto"], h="Tasca do Largo", p="Cozinha portuguesa, petiscos ao balcão e reservas online.", b="Reservar mesa",
         cat=t("Restaurante", "Restaurant"), scope=t("Site + reservas", "Site + bookings"),
         desc=t("Site de uma página com menu, horário e reservas.", "One-page site with menu, opening hours and bookings.")),
    dict(cls="m-clinica", slug="clinica-aurora", cards=[('Nutrição', 'Seg a Sex'), ('Psicologia', 'Online'), ('Fisioterapia', 'Sábados')], tagline="Marcações online", name="Clínica Aurora", url="clinicaaurora.pt",
         nav=["Equipa", "Especialidades", "Marcar"], h="Cuidar com tempo", p="Consultas de nutrição, psicologia e fisioterapia em Lisboa.", b="Marcar consulta",
         cat=t("Saúde", "Health"), scope=t("Site + marcações", "Site + appointments"),
         desc=t("Equipa, especialidades e marcações sem chamadas.", "Team, specialties and booking without phone calls.")),
    dict(cls="m-forno", slug="forno-da-graca", cards=[('Pão de Mafra', '1,80 €'), ('Broa de milho', '2,50 €'), ('Bolo de arroz', '1,20 €')], tagline="Fornada das 7h", name="Forno da Graça", url="fornodagraca.pt",
         nav=["Pão", "Bolos", "Encomendas"], h="Pão quente às 7h", p="Padaria de bairro com encomendas para levantar.", b="Encomendar",
         cat=t("Padaria", "Bakery"), scope=t("Site + encomendas", "Site + orders"),
         desc=t("Montra do dia e encomendas para levantar.", "Daily showcase and pick-up orders.")),
    dict(cls="m-ginasio", slug="ginasio-ferro", cards=[('Cross 07:00', '12 vagas'), ('Boxe 19:00', '5 vagas'), ('Yoga 20:30', '8 vagas')], tagline="Aula às 19h", name="Ginásio Ferro", url="ginasioferro.pt",
         nav=["Aulas", "Planos", "Aderir"], h="Treina forte", p="Aulas de grupo, treino livre e planos sem fidelização.", b="Aderir já",
         cat=t("Fitness", "Fitness"), scope=t("Site + horários", "Site + timetable"),
         desc=t("Horário de aulas vivo e adesão em dois passos.", "Live class timetable and two-step sign-up.")),
    dict(cls="m-atelier", slug="atelier-norte", cards=[('Casa Lapa', '2025'), ('Loft Bonfim', '2024'), ('Casa Foz', '2023')], tagline="12 projetos", name="Atelier Norte", url="ateliernorte.pt",
         nav=["Projetos", "Atelier", "Contacto"], h="Casas com luz", p="Arquitetura residencial e reabilitação no Porto.", b="Ver projetos",
         cat=t("Arquitetura", "Architecture"), scope=t("Portefólio", "Portfolio"),
         desc=t("Portefólio de projetos com fichas técnicas.", "Project portfolio with technical sheets.")),
    dict(cls="m-loja", slug="loja-mare", cards=[('Hoodie Maré', '49 €'), ('T-shirt Onda', '25 €'), ('Gorro Norte', '19 €')], tagline="Envios grátis", name="Loja Maré", url="lojamare.pt",
         nav=["Loja", "Coleções", "Carrinho"], h="Feito para o mar", p="Roupa de surf desenhada na Ericeira.", b="Comprar",
         cat=t("Loja online", "Online shop"), scope=t("Loja online", "Online shop"),
         desc=t("Loja com catálogo, carrinho e pagamentos.", "Store with catalogue, cart and payments.")),
]

def mock(pr, deco=False):
    nav = "".join(f"<b>{n}</b>" for n in pr["nav"])
    return f'''<div class="mock {pr["cls"]}" aria-hidden="true"><div class="bar"><i></i><i></i><i></i><span>{pr["url"]}</span></div>
<div class="pg"><div class="nav"><span>{pr["name"]}</span><u>{nav}</u></div>
<div class="big"><span class="tag">{pr["tagline"]}</span><h3>{pr["h"]}</h3><p>{pr["p"]}</p><span class="btn">{pr["b"]}</span></div>
<div class="row">{"".join(f"<div><em></em><b>{a}</b><small>{b}</small></div>" for a, b in pr["cards"])}</div>{'<i class="deco"></i>' if deco else ''}</div></div>'''

def head(title_pt, title_en, desc):
    return f'''<!DOCTYPE html>
<html lang="pt-PT" data-lang="pt" data-title-en="{title_en}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_pt}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#EDEDED">
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png?v={V}">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png?v={V}">
<meta property="og:image" content="https://rmwebsites.github.io/pogstudios/assets/icon-512.png?v={V}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Caveat:wght@500..700&family=Instrument+Serif&family=Six+Caps&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v={V}">
</head>
<body>'''

def header(cur):
    links = "".join(
        f'<a href="{f}"{" aria-current=page" if f == cur else ""}>{label}</a>' for f, label in PAGES)
    return f'''
<header class="top">
  <div class="top-l">
    <button class="pill lang" data-lang-toggle data-lang-label aria-label="Mudar língua / Switch language">PT {CHEV}</button>
    <a class="pill cta" href="contacto.html">{t("Pedir orçamento", "Get a quote")}</a>
  </div>
  <a class="logo" href="index.html" aria-label="POG Studios, início">POG<span class="lda" aria-hidden="true">studios</span></a>
  <div class="top-r">
    <a class="icon ig" href="{IG_CO}" target="_blank" rel="noopener" aria-label="Instagram @pogstudios">{IG}</a>
    <button class="icon" data-menu aria-expanded="false" aria-label="Menu">{MENU}</button>
  </div>
</header>
<div class="menu" aria-hidden="false">
  <div class="menu-top"><button class="icon" data-menu aria-label="Fechar menu">{CLOSE}</button></div>
  <nav>{links}</nav>
  <div class="menu-foot"><a href="mailto:{MAIL}">{MAIL}</a><a href="{IG_CO}" target="_blank" rel="noopener">@pogstudios</a></div>
</div>
<main>'''

def footer():
    links = "".join(f'<li><a href="{f}">{label}</a></li>' for f, label in PAGES)
    return f'''</main>
<footer class="foot">
  <div class="foot-grid">
    <div><span class="tall">POG Studios</span><span class="foot-mean">Power of Graphics</span></div>
    <div><h4>{t("Páginas", "Pages")}</h4><ul>{links}</ul></div>
    <div><h4>{t("Fala connosco", "Say hello")}</h4><ul>
      <li><a href="mailto:{MAIL}">{MAIL}</a></li>
      <li>{PHONE}</li>
      <li><a href="{IG_CO}" target="_blank" rel="noopener">@pogstudios</a></li>
      <li><a href="{IG_RAFA}" target="_blank" rel="noopener">@rafa</a> · <a href="{IG_MIGUEL}" target="_blank" rel="noopener">@miguel</a></li>
    </ul></div>
  </div>
  <div class="foot-bot"><span>© 2026 POG Studios. {t("Lisboa, Portugal.", "Lisbon, Portugal.")}</span><span>{t("Feito à mão, sem templates.", "Handmade, no templates.")}</span></div>
</footer>
<script src="assets/site.js?v={V}" defer></script>
</body>
</html>
'''

def page(name, title_pt, title_en, desc, body):
    (ROOT / name).write_text(head(title_pt, title_en, desc) + header(name) + body + footer(), encoding="utf-8")

# ------------------------------------------------------------------ index
slides = "".join(
    f'<div class="slide">{mock(p)}<p class="slide-cap"><b>{p["name"]}</b>{p["cat"]} · {t("conceito", "concept")}</p></div>'
    for p in (PROJECTS[0], PROJECTS[3], PROJECTS[5], PROJECTS[1]))

list_items = "".join(
    f'''<a class="list-item" href="trabalho.html#{p["slug"]}"><span class="caps">{t("Conceito", "Concept")} · {p["cat"]}<br>{p["scope"]} · 2026</span><span class="cond">{p["name"]}</span></a>'''
    for p in PROJECTS)

index = f'''
<section class="hero">
  <h1 class="stack fitbox" aria-label="Sites POG Studios, à medida. Power of Graphics.">
    <span class="ln"><span><span class="fit tall l1">{t("Sites", "Sites")}</span></span></span>
    <span class="ln"><span><span class="fit wide l2">POG</span></span></span>
    <span class="ln"><span><span class="fit serif l3">{t("À medida", "Made to fit")}</span></span></span>
    <span class="ln"><span><span class="fit cond thin l4">Power of Graphics</span></span></span>
    <svg class="mark" viewBox="0 0 560 200" aria-hidden="true"><text x="14" y="150" font-size="170">studios</text></svg>
  </h1>
  <div class="hero-media" data-carousel data-auto>
    <div class="slides" data-track>{slides}</div>
    <button class="arrow prev" data-prev aria-label="Anterior">{LEFT}</button>
    <button class="arrow next" data-next aria-label="Seguinte">{RIGHT}</button>
    <div class="dots"></div>
  </div>
</section>

<section class="band" id="s02">
  <div class="framed rv">{mock(PROJECTS[3])}<i class="tape a"></i><i class="tape b"></i></div>
  <div class="band-txt fitbox rv">
    <h2><span class="fit serif">{t("Landing pages, lojas e", "Landing pages, shops and")}</span>
    <span class="fit tall">Websites</span></h2>
    <div class="band-cta">
      <a class="pill" href="contacto.html">{t("Pedir orçamento", "Get a quote")}</a>
      <p class="note hand">{CURL}{t("respondemos no próprio dia, palavra!", "we answer the same day, promise!")}</p>
    </div>
  </div>
</section>
<hr class="rule">

<section class="list" id="s03" data-carousel>
  <button class="round prev" data-prev aria-label="Anterior">{LEFT}</button>
  <div class="list-track"><div class="list-row" data-track>{list_items}</div></div>
  <button class="round next" data-next aria-label="Seguinte">{RIGHT}</button>
  <div class="center"><a class="pill" href="trabalho.html">{t("Ver todo o trabalho", "See all the work")}</a></div>
</section>
<hr class="rule">

<section class="split">
  <div class="split-txt rv">
    <p class="caps">{t("Na POG Studios fazemos sites à mão, linha a linha, para negócios que querem parecer tão bons online como são ao vivo. Rápidos, bonitos, fáceis de encontrar no Google e feitos para trazer clientes. Sem templates repetidos, sem letras pequenas.",
                        "At POG Studios we build websites by hand, line by line, for businesses that want to look as good online as they are in person. Fast, good-looking, easy to find on Google and built to bring in customers. No recycled templates, no small print.")}</p>
    <h2 class="cond">{t("Fala connosco", "Talk to us")}</h2>
    <p class="small">{t("Conta-nos a ideia. Mandamos uma proposta<br>sem compromisso.", "Tell us the idea. We send a proposal,<br>no strings attached.")}</p>
    <a class="pill" href="contacto.html">{t("Escrever-nos", "Write to us")}</a>
  </div>
  <a class="checker rv" href="estudio.html"><span><b>{t("O estúdio", "The studio")}</b><small>Rafa &amp; Miguel · @rafa · @miguel</small></span></a>
</section>
'''
page("index.html", "POG Studios · Websites à medida", "POG Studios · Websites made to fit",
     "POG Studios: estúdio de websites em Lisboa. Sites feitos à mão para negócios locais.", index)

# ------------------------------------------------------------------ trabalho
cards = "".join(f'''
  <a class="card rv" id="{p["slug"]}" href="contacto.html">
    <div class="shot">{mock(p)}</div>
    <div class="meta"><span class="cond">{p["name"]}</span><span class="caps">{t("Conceito", "Concept")}<br>{p["cat"]}</span></div>
    <p>{p["desc"]}</p>
  </a>''' for p in PROJECTS)
trabalho = f'''
<section class="ph">
  <h1 class="tall">{t("Trabalho", "Work")}</h1>
  <div><p class="serif">{t("Seis conceitos.<br>Os próximos podem ser teus.", "Six concepts.<br>The next ones could be yours.")}</p>
  <span class="hand">{t("os nomes são inventados, o trabalho não", "the names are made up, the craft is not")}</span></div>
</section>
<section class="grid">{cards}
</section>
<p class="disclaim">{t("Todos os projetos desta página são conceitos com nomes fictícios, feitos para mostrar o nosso trabalho.", "Every project on this page is a concept with a made-up name, built to show our work.")}</p>
'''
page("trabalho.html", "Trabalho · POG Studios", "Work · POG Studios", "Portefólio da POG Studios.", trabalho)

# ------------------------------------------------------------------ servicos
SVCS = [
    (t("Landing page", "Landing page"), t("Uma página que explica o negócio em segundos e leva o cliente a ligar, reservar ou comprar.", "One page that explains the business in seconds and gets people to call, book or buy."), ["SEO", "Mobile", t("Domínio", "Domain"), "Analytics"]),
    (t("Site completo", "Full website"), t("Várias páginas, conteúdos organizados e um design feito só para a tua marca.", "Several pages, organised content and a design made only for your brand."), [t("Até 6 páginas", "Up to 6 pages"), "PT / EN", "Google Maps", t("Formulários", "Forms")]),
    (t("Loja online", "Online shop"), t("Catálogo, carrinho e pagamentos. Vende enquanto dormes.", "Catalogue, cart and payments. Sell while you sleep."), [t("Pagamentos", "Payments"), "MB Way", t("Stock", "Stock"), t("Envios", "Shipping")]),
    (t("Manutenção", "Care plan"), t("Atualizamos textos, fotos e horários sempre que precisares.", "We update copy, photos and hours whenever you need."), [t("Mensal", "Monthly"), t("Alojamento", "Hosting"), t("Backups", "Backups"), t("Suporte", "Support")]),
]
svc_html = "".join(f'''
<article class="svc rv"><h2 class="tall">{n}</h2><div><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in tags)}</ul></div></article>''' for n, d, tags in SVCS)
STEPS = [
    (t("Conversa", "Talk"), t("Um café ou uma chamada. Percebemos o negócio e o que tem de mudar.", "A coffee or a call. We learn the business and what needs to change."), t("sem compromisso", "no strings")),
    (t("Desenho", "Design"), t("Mostramos o site desenhado antes de escrever código.", "We show you the designed site before writing code."), t("tu aprovas", "you approve")),
    (t("Construção", "Build"), t("Fazemos tudo à mão: rápido, leve e bem posicionado no Google.", "We build it by hand: fast, light and well placed on Google."), t("feito à medida", "made to fit")),
    (t("Lançamento", "Launch"), t("Pomos o site no ar e ensinamos-te a usá-lo.", "We put the site live and show you how to use it."), t("e depois apoio", "then support")),
]
steps_html = "".join(f'<div class="step rv"><h3 class="cond">{n}</h3><p>{d}</p><span class="hand">{h}</span></div>' for n, d, h in STEPS)
servicos = f'''
<section class="band">
  <div class="framed rv">{mock(PROJECTS[4])}<i class="tape a"></i><i class="tape b"></i></div>
  <div class="band-txt fitbox rv">
    <h1><span class="fit serif">{t("Sites, lojas, cuidados e", "Sites, shops, care and")}</span>
    <span class="fit tall">{t("Serviços", "Services")}</span></h1>
    <div class="band-cta">
      <a class="pill" href="contacto.html">{t("Pedir orçamento", "Get a quote")}</a>
      <p class="note hand">{CURL}{t("preço fechado antes de começar", "fixed price before we start")}</p>
    </div>
  </div>
</section>
<hr class="rule">
{svc_html}
<h2 class="tall sec-h rv">{t("Como trabalhamos", "How we work")}</h2>
<section class="steps">{steps_html}</section>
'''
page("servicos.html", "Serviços · POG Studios", "Services · POG Studios", "Serviços da POG Studios: landing pages, sites, lojas online e manutenção.", servicos)

# ------------------------------------------------------------------ estudio
estudio = f'''
<section class="ph">
  <h1 class="tall">{t("Estúdio", "Studio")}</h1>
  <div><p class="serif">{t("Dois amigos,<br>um estúdio de websites.", "Two friends,<br>one website studio.")}</p>
  <span class="hand">{t("POG quer dizer Power of Graphics", "POG stands for Power of Graphics")}</span></div>
</section>
<section class="people">
  <div class="person rv"><span class="init" aria-hidden="true">R</span><div><h2 class="cond">Rafa</h2><p>{t("Design e desenvolvimento.", "Design and development.")}</p><a class="pill ig" href="{IG_RAFA}" target="_blank" rel="noopener">@rafa</a></div></div>
  <div class="person rv"><span class="init" aria-hidden="true">M</span><div><h2 class="cond">Miguel</h2><p>{t("Clientes, conteúdo e desenvolvimento.", "Clients, content and development.")}</p><a class="pill ig" href="{IG_MIGUEL}" target="_blank" rel="noopener">@miguel</a></div></div>
</section>
<section class="about">
  <h2 class="serif rv">{t("Sites que parecem<br>o teu negócio,<br>não um template.", "Sites that look like<br>your business,<br>not a template.")}</h2>
  <div class="rv">
    <p class="mean">{t("<b>POG = Power of Graphics.</b> Acreditamos que um bom design muda a forma como as pessoas veem um negócio.", "<b>POG = Power of Graphics.</b> We believe good design changes how people see a business.")}</p>
    <p>{t("Começámos o POG Studios porque vimos demasiados negócios bons escondidos atrás de sites maus, ou sem site nenhum.", "We started POG Studios because we saw too many good businesses hidden behind bad websites, or no website at all.")}</p>
    <p>{t("Cada projeto é desenhado de raiz: cores, letras e textos escolhidos para aquela marca. Escrevemos o código à mão, por isso os sites são leves, rápidos e fáceis de mudar.", "Every project is designed from scratch: colours, type and copy chosen for that brand. We write the code by hand, so the sites are light, fast and easy to change.")}</p>
    <p>{t("Somos dois. Falas sempre connosco, do primeiro café ao dia do lançamento.", "We are two people. You always talk to us, from the first coffee to launch day.")}</p>
    <a class="pill solid" href="contacto.html">{t("Vamos falar", "Let's talk")}</a>
  </div>
</section>
'''
page("estudio.html", "Estúdio · POG Studios", "Studio · POG Studios", "Quem somos: Rafa e Miguel, POG Studios.", estudio)

# ------------------------------------------------------------------ contacto
contacto = f'''
<section class="ph">
  <h1 class="tall">{t("Contacto", "Contact")}</h1>
  <div><p class="serif">{t("Tens um negócio?<br>Nós fazemos-lhe o site.", "Got a business?<br>We'll build its site.")}</p>
  <span class="hand">{t("resposta no próprio dia", "same-day reply")}</span></div>
</section>
<section class="contact">
  <div class="c-lines rv">
    <a href="mailto:{MAIL}"><small>Email</small>{MAIL}</a>
    <a href="tel:+351900000000"><small>{t("Telefone", "Phone")}</small>{PHONE}</a>
    <a href="{IG_CO}" target="_blank" rel="noopener"><small>Instagram</small>@pogstudios</a>
    <a href="{IG_RAFA}" target="_blank" rel="noopener"><small>Rafa</small>@rafa</a>
    <a href="{IG_MIGUEL}" target="_blank" rel="noopener"><small>Miguel</small>@miguel</a>
  </div>
  <form class="rv" data-mail="{MAIL}">
    <label>{t("Nome", "Name")}<input name="name" required data-ph-pt="O teu nome" data-ph-en="Your name"></label>
    <label>Email<input name="email" type="email" required data-ph-pt="nome@exemplo.pt" data-ph-en="name@example.com"></label>
    <label>{t("Tipo de projeto", "Project type")}<select name="type"><option>Landing page</option><option>Site completo / Full website</option><option>Loja online / Online shop</option><option>Manutenção / Care plan</option></select></label>
    <label>{t("Mensagem", "Message")}<textarea name="msg" data-ph-pt="Conta-nos sobre o teu negócio" data-ph-en="Tell us about your business"></textarea></label>
    <button class="pill solid" type="submit">{t("Enviar", "Send")}</button>
  </form>
</section>
'''
page("contacto.html", "Contacto · POG Studios", "Contact · POG Studios", "Fala com a POG Studios.", contacto)
print("built", [f for f, _ in PAGES])
