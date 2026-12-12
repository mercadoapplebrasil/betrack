#!/usr/bin/env python3
"""Gera as páginas de apoio do BetTrack: 404.html e privacidade/index.html (mesmo visual do index.html).
Uso: python3 tools/paginas.py     (rode na raiz do repositório)
O index.html NÃO é gerado aqui: ele vem da página original (ver EDICAO.md e tools/aplicar-padrao.py)."""
import json, os

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SITE = 'https://betrack.com.br/'

CSS = '''
:root{color-scheme:light;--bg:#f3f4f7;--card:#fff;--ink:#131a2b;--mute:#56607a;--line:#d7dce6;--tint:#e8ecf4;--board:#16223f;--board-ink:#f5f6f9;--sig:#d94f08;--sig-txt:#b8430a;--sig-ink:#fff;--disp:"Big Shoulders Display","Arial Narrow",Impact,sans-serif;--text:"IBM Plex Sans","Segoe UI",Arial,sans-serif}
:root[data-theme="dark"]{color-scheme:dark;--bg:#0c111e;--card:#151c2e;--ink:#e8ecf5;--mute:#9ba6c0;--line:#28324b;--tint:#1a2338;--board:#1b2a52;--sig:#ff7a33;--sig-txt:#ff8a4c;--sig-ink:#1a0d04}
*{box-sizing:border-box;min-width:0}
html{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 var(--text);overflow-x:clip;min-height:100vh;display:flex;flex-direction:column}
a{color:inherit}
a:focus-visible,button:focus-visible{outline:3px solid var(--sig);outline-offset:2px}
.wrap{max-width:760px;margin:0 auto;width:100%;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-block:18px 14px}
.marca{font:800 34px/1 var(--disp);letter-spacing:.01em;text-transform:uppercase;text-decoration:none;color:var(--ink)}
.marca i{font-style:normal;color:var(--sig-txt)}
.tools button{width:44px;height:44px;border-radius:12px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);display:grid;place-items:center;cursor:pointer;padding:0}
.tools svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
#bt-tema .sol{display:none}:root[data-theme="dark"] #bt-tema .lua{display:none}:root[data-theme="dark"] #bt-tema .sol{display:block}
.pular{position:absolute;left:12px;top:-80px;z-index:99999;background:#fff;color:#111;padding:10px 16px;border-radius:10px;font:600 15px/1.2 var(--text);text-decoration:none;box-shadow:0 4px 18px rgba(0,0,0,.35)}.pular:focus{top:12px;outline:3px solid #1a73e8}
main{flex:1;padding-block:8px 40px}
h1{font:800 clamp(38px,9vw,56px)/1.02 var(--disp);text-transform:uppercase;margin:12px 0 10px}
h2{font:700 21px/1.25 var(--text);margin:30px 0 8px}
.lead{font-size:18px;margin:0 0 6px}
p,li{max-width:68ch}
ul{padding-left:1.15em}li{margin:7px 0}
.card{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:18px 18px 20px;margin-top:18px}
.btn{display:inline-flex;align-items:center;min-height:48px;padding:0 20px;border-radius:999px;background:var(--sig-txt);color:var(--sig-ink);font-weight:700;text-decoration:none;margin-top:10px}
.mute{color:var(--mute);font-size:14px}
footer{background:var(--board);color:var(--board-ink);padding-block:14px 18px}
footer p{margin:0 0 6px;font-size:13px;line-height:1.5;max-width:82ch}
footer a{font-weight:600}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important;animation:none!important}}
'''

SOL = '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'
LUA = '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z"/>'

INI = '''try{var t=localStorage.getItem("bettrack-tema");if(t==="dark"||t==="light")document.documentElement.setAttribute("data-theme",t);var m=document.querySelector('meta[name="theme-color"]');if(m)m.content=t==="dark"?"#0c111e":"#f3f4f7"}catch(e){}'''
JS = '''(function(){var b=document.getElementById("bt-tema"),r=document.documentElement,m=document.querySelector('meta[name="theme-color"]');function rot(){var e=r.getAttribute("data-theme")==="dark";b.setAttribute("aria-label",e?"Mudar para o modo claro":"Mudar para o modo escuro");b.setAttribute("aria-pressed",e?"true":"false");if(m)m.content=e?"#0c111e":"#f3f4f7"}b.addEventListener("click",function(){var n=r.getAttribute("data-theme")==="dark"?"light":"dark";r.setAttribute("data-theme",n);try{localStorage.setItem("bettrack-tema",n)}catch(e){}rot()});rot()})();'''


def pagina(titulo, descricao, canonico, corpo):
    indexar = ('<link rel="canonical" href="%s">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="BetTrack">\n<meta property="og:locale" content="pt_BR">\n'
               '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:url" content="%s">\n'
               '<meta property="og:image" content="%sog.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
               '<meta property="og:image:alt" content="BetTrack: a contagem de dias da proibição das bets no Brasil">\n<meta name="twitter:card" content="summary_large_image">\n'
               '<meta name="twitter:title" content="%s">\n<meta name="twitter:description" content="%s">\n<meta name="twitter:image" content="%sog.png">'
               % (canonico, titulo, descricao, canonico, SITE, titulo, descricao, SITE)) if canonico else '<meta name="robots" content="noindex">'
    if canonico:
        indexar += '\n<script type="application/ld+json">%s</script>' % json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': titulo, 'description': descricao, 'url': canonico, 'inLanguage': 'pt-BR', 'isPartOf': {'@type': 'WebSite', 'name': 'BetTrack', 'url': SITE}}, ensure_ascii=False, separators=(',', ':'))
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titulo}</title>
<meta name="description" content="{descricao}">
<meta name="theme-color" content="#f3f4f7">
{indexar}
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="BetTrack">
<script>{INI}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">
<style>{CSS}</style>
</head>
<body>
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
<header class="wrap top">
  <a class="marca" href="/" aria-label="BetTrack, página inicial">Bet<i>Track</i></a>
  <div class="tools"><button type="button" id="bt-tema" aria-label="Mudar para o modo escuro" aria-pressed="false" title="Modo claro ou escuro"><svg class="lua" viewBox="0 0 24 24" aria-hidden="true">{LUA}</svg><svg class="sol" viewBox="0 0 24 24" aria-hidden="true">{SOL}</svg></button></div>
</header>
<main id="conteudo"><div class="wrap">
{corpo}
</div></main>
<footer><div class="wrap">
  <p>O BetTrack é um site independente, sem ligação com governo, partidos ou empresas de apostas, e não tem links para sites de apostas.</p>
  <p><a href="/">Página inicial</a> · <a href="/privacidade/">Privacidade</a></p>
</div></footer>
<script>{JS}</script>
</body>
</html>
'''


PRIV = '''<h1>Privacidade</h1>
<p class="lead">O BetTrack não pede cadastro, não tem formulário, não usa cookies de rastreamento nem anúncios. O site não guarda dados pessoais de ninguém.</p>
<div class="card">
<h2 style="margin-top:0">O que fica no seu navegador</h2>
<p>Só preferências, guardadas no seu aparelho: o tema (claro ou escuro) que você escolheu no botão do topo, o assunto escolhido no filtro e quais seções você deixou abertas ou fechadas. Elas não são enviadas para ninguém. Para apagar, limpe os dados do site nas configurações do navegador.</p>
<p>A contagem de dias usa o calendário de Brasília, calculado no seu aparelho. Nada disso sai dele.</p>
</div>
<div class="card">
<h2 style="margin-top:0">Notificações (opcional)</h2>
<p>Só começam se você tocar em ativar, em Menu › Notificações. Elas avisam sobre o que mudou na proibição: MP, Congresso, STF e números. Para entregar, o seu navegador manda ao serviço do site (um script do Google Apps Script) o endereço de entrega do aparelho e os tipos que você escolheu; as escolhas ficam guardadas também no seu aparelho. Não guardamos nome, telefone, e-mail nem localização. Para parar, toque em Desligar neste aparelho, no mesmo lugar.</p>
</div>
<div class="card">
<h2 style="margin-top:0">Serviços de terceiros</h2>
<ul>
<li><b>Hospedagem:</b> o site fica no GitHub Pages. Como em qualquer hospedagem, o GitHub recebe seu endereço IP e dados técnicos do acesso (a página pedida e o navegador).</li><li><b>Contagem de visitas:</b> o site usa o Cloudflare Web Analytics para contar visitas, páginas abertas e de onde o acesso veio. Ele não usa cookies e não identifica quem você é; a Cloudflare recebe seu endereço IP e dados técnicos do acesso.</li>
<li><b>Fontes de letra:</b> vêm do Google Fonts, então o Google recebe seu endereço IP quando a fonte é carregada.</li>
<li><b>Links:</b> a fonte de cada marco leva a sites de notícias e do governo, que têm regras próprias. O BetTrack não tem links para sites de apostas.</li>
</ul>
</div>
<div class="card">
<h2 style="margin-top:0">Seus dados</h2>
<p>Como o site não coleta dados pessoais, não há dados seus guardados aqui para consultar, corrigir ou apagar. O que existe fica no seu navegador, e você controla.</p>
<p class="mute">Texto atualizado em dezembro de 2026.</p>
</div>'''

E404 = '''<h1>Página não encontrada</h1>
<p class="lead">Esse endereço não existe no BetTrack. Ele pode ter mudado ou ter sido digitado errado.</p>
<a class="btn" href="/">Ver a contagem de dias</a>'''

if __name__ == '__main__':
    os.makedirs(os.path.join(RAIZ, 'privacidade'), exist_ok=True)
    open(os.path.join(RAIZ, 'privacidade', 'index.html'), 'w', encoding='utf-8').write(
        pagina('Privacidade | BetTrack', 'O que o BetTrack guarda no seu navegador, quais serviços de terceiros ele usa e o que muda para você.', SITE + 'privacidade/', PRIV))
    open(os.path.join(RAIZ, '404.html'), 'w', encoding='utf-8').write(
        pagina('Página não encontrada | BetTrack', 'Página não encontrada no BetTrack.', None, E404))
    print('privacidade/index.html e 404.html gerados')
