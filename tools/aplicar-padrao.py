#!/usr/bin/env python3
"""Aplica o padrão dos sites do Vila (09/12/2026) no index.html do BetTrack. Idempotente.

Por que existe: o index.html é espelho da página no Claude. Quando uma atualização regrava o arquivo
inteiro, este script devolve o padrão (ícones completos, tema claro por padrão com cor da barra por tema,
link de pular, <main>, JSON-LD, link de Privacidade). Também serve para gerar as mesmas trocas para a página original:
  python3 tools/aplicar-padrao.py            aplica no index.html
  python3 tools/aplicar-padrao.py --json     imprime as trocas (antigo/novo) em JSON, para o edit_version
Use sempre as mesmas trocas nos dois lugares.
"""
import json, re, sys, os

SITE = 'https://betrack.com.br/'
DESC = 'A proibição das bets contada dia a dia: a linha do tempo desde o anúncio, o prazo da medida provisória, o Congresso e o STF.'
LD = json.dumps({
    '@context': 'https://schema.org', '@type': 'WebSite', 'name': 'BetTrack', 'url': SITE, 'inLanguage': 'pt-BR',
    'description': 'A proibição das bets no Brasil contada dia a dia: o prazo da medida provisória, o Congresso, o STF e a linha do tempo, com a fonte de cada marco.',
}, ensure_ascii=False, separators=(',', ':'))

HEAD_NOVO = f'''<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="BetTrack: há quantos dias o Brasil está sem bets">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{SITE}og.png">
<meta property="og:image" content="{SITE}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="BetTrack: a contagem de dias da proibição das bets no Brasil">
<meta name="apple-mobile-web-app-title" content="BetTrack">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="icon" href="{SITE}favicon.ico" sizes="any">
<link rel="icon" href="{SITE}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{SITE}favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{SITE}apple-touch-icon.png" sizes="180x180">
<link rel="manifest" href="{SITE}manifest.webmanifest">
<script type="application/ld+json">{LD}</script>
<script>try{{var t=localStorage.getItem("bettrack-tema");if(t==="dark"||t==="light")document.documentElement.setAttribute("data-theme",t);var m=document.querySelector('meta[name="theme-color"]');if(m)m.content=t==="dark"?"#0c111e":"#f3f4f7"}}catch(e){{}}</script>'''

CSS_NOVO = '''.pular{position:absolute;left:12px;top:-80px;z-index:99999;background:#fff;color:#111;padding:10px 16px;border-radius:10px;font:600 15px/1.2 var(--text);text-decoration:none;box-shadow:0 4px 18px rgba(0,0,0,.35)}.pular:focus{top:12px;outline:3px solid #1a73e8}
#bt-tema .sol{display:none}:root[data-theme="dark"] #bt-tema .lua{display:none}:root[data-theme="dark"] #bt-tema .sol{display:block}'''

BOTAO_NOVO = ('<button type="button" id="bt-tema" aria-label="Mudar para o modo escuro" aria-pressed="false" title="Modo claro ou escuro">'
 '<svg class="lua" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z"/></svg>'
 '<svg class="sol" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>')

JS_NOVO = '''{const bt=$("bt-tema"),rz=document.documentElement,mt=document.querySelector('meta[name="theme-color"]');
const rotulo=()=>{const e=rz.getAttribute("data-theme")==="dark";bt.setAttribute("aria-label",e?"Mudar para o modo claro":"Mudar para o modo escuro");bt.setAttribute("aria-pressed",e?"true":"false");if(mt)mt.content=e?"#0c111e":"#f3f4f7"};
bt.addEventListener("click",()=>{const nx=rz.getAttribute("data-theme")==="dark"?"light":"dark";rz.setAttribute("data-theme",nx);try{localStorage.setItem("bettrack-tema",nx)}catch(e){}rotulo()});
rotulo()}'''


AVISOS = []   # trechos que não foram achados: o resto do padrão é aplicado mesmo assim


SECOES_CFG = '#mudou,#agora,#cenarios:fechada,#lados:fechada,#numeros,#marcos:fechada,#outros'
SECOES_ANCORA = 'privacidade/">Privacidade</a></p>\n</div></footer>'


def secoes_tag():
    js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'secoes.js'), encoding='utf-8').read()
    js = js[js.index('(function'):].strip()
    return '<script data-chave="inicio" data-secoes="%s">\n%s\n</script>' % (SECOES_CFG, js)


def trocas(h):
    """Devolve a lista de (antigo, novo) que faltam aplicar em h (cada antigo aparece uma vez)."""
    out = []
    AVISOS.clear()

    def add(antigo, novo, marca):
        if marca in h:
            return
        if h.count(antigo) != 1:
            AVISOS.append('trecho não achado exatamente uma vez (%d): %s' % (h.count(antigo), antigo[:80]))
            return
        out.append((antigo, novo))

    # 1) cabeçalho: ícones completos, og/twitter, JSON-LD, tema inicial com cor da barra
    m = re.search(r'<meta name="twitter:card" content="summary">\n<meta name="apple-mobile-web-app-title" content="BetTrack">\n<link rel="icon" href="data:image/svg\+xml[^\n]*\n<script>try\{var t=localStorage\.getItem\("bettrack-tema"\);[^\n]*</script>', h)
    if 'rel="manifest"' not in h:
        if not m:
            AVISOS.append('bloco do cabeçalho não achado')
        else:
            out.append((m.group(0), HEAD_NOVO))
    # 2) CSS: tira o escuro pelo sistema, entra o link de pular e a troca de ícone do tema
    m = re.search(r'@media \(prefers-color-scheme:dark\)\{:root:not\(\[data-theme="light"\]\)\{\n[^\n]*\n[^\n]*color-scheme:dark\}\}\n', h)
    if '.pular{' not in h:
        if not m:
            AVISOS.append('bloco prefers-color-scheme do CSS não achado')
        else:
            out.append((m.group(0), CSS_NOVO + '\n'))
    # 3) topo com <header>, link de pular e <main>
    add('<div class="wrap top">', '<a class="pular" href="#conteudo">Ir para o conteúdo</a>\n\n<header class="wrap top">', '<header class="wrap top">')
    m = re.search(r'<button type="button" id="bt-tema"[^\n]*</button>', h)
    if 'class="lua"' not in h and m:
        out.append((m.group(0), BOTAO_NOVO))
    add('  </div>\n</div>\n\n<div class="wrap">\n  <div class="hero">', '  </div>\n</header>\n\n<main id="conteudo">\n<div class="wrap">\n  <div class="hero">', '<main id="conteudo">')
    add('<footer><div class="wrap">', '</main>\n\n<footer><div class="wrap">', '</main>')
    add('<details><summary id="fontesum">Todas as fontes</summary><ul id="fontes"></ul></details>',
        '<details><summary id="fontesum">Todas as fontes</summary><ul id="fontes"></ul></details>\n  <p><a href="%sprivacidade/">Privacidade</a></p>' % SITE, 'privacidade/">Privacidade')
    # 3b) contraste: o passo atual (texto branco no laranja) ficava em 4,14:1; com o laranja de texto passa de 5:1
    add('.steps li.cur{background:var(--sig);border-color:var(--sig);color:var(--sig-ink)}',
        '.steps li.cur{background:var(--sig-txt);border-color:var(--sig-txt);color:var(--sig-ink)}', '.steps li.cur{background:var(--sig-txt)')
    # 4) botão de tema: rótulo dinâmico, aria-pressed e cor da barra do navegador; sem prefers-color-scheme
    m = re.search(r'\$\("bt-tema"\)\.addEventListener\("click",\(\)=>\{\n[^\n]*prefers-color-scheme[^\n]*\n[^\n]*\n\}\);', h)
    if 'const rotulo=' not in h:
        if not m:
            AVISOS.append('script do botão de tema não achado')
        else:
            out.append((m.group(0), JS_NOVO))
    # 7) seções que abrem e fecham (09/12/2026)
    add(SECOES_ANCORA, SECOES_ANCORA + '\n' + secoes_tag(), 'data-secoes=')
    # 10) cartões padrão dos outros sites em "Acompanhe também" (10/12/2026); bloco em tools/cartoes.html (gerado pelo cartoes_sites.py)
    if '<!--sc-->' not in h:
        try:
            cart = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cartoes.html'), encoding='utf-8').read()
            i = h.find('id="outros"')
            m = re.compile(r'<div class="sites">.*?</div>', re.S).search(h, i) if i >= 0 else None
            if m:
                out.append((m.group(0), cart))
            else:
                AVISOS.append('cartões de Acompanhe também não achados')
        except OSError:
            AVISOS.append('tools/cartoes.html não achado')
    # 11) hora de Brasília no topo (10/12/2026); bloco em tools/hora.html (gerado pelo hora_br.py)
    try:
        hb = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hora.html'), encoding='utf-8').read()
        add('</body>', hb + '</body>', '<!--hora-->')
    except OSError:
        AVISOS.append('tools/hora.html não achado')
    # 14) menu ☰ igual ao da Lotérica (10/12/2026); bloco em tools/menu.html (gerado pelo menu_lateral.py). Vem antes das notificações:
    #     o item "Notificações" entra na gaveta quando o painel monta
    try:
        mn = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'menu.html'), encoding='utf-8').read()
        anc = '<!--ntfcfg-->' if '<!--ntfcfg-->' in h else '</body>'
        add(anc, mn + anc, '<!--mnl-->')
    except OSError:
        AVISOS.append('tools/menu.html não achado')
    # 15) frase de missão logo no topo (10/12/2026): quem abre o site entende para que ele serve. Texto em tools/missao.html (gerado pelo missao.py)
    try:
        mi = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'missao.html'), encoding='utf-8').read()
        add('<main id="conteudo">\n<div class="wrap">\n', '<main id="conteudo">\n<div class="wrap">\n' + mi, '<!--missao-->')
    except OSError:
        AVISOS.append('tools/missao.html não achado')
    # 16) extras.js (10/12/2026): sons curtos, "Compartilhar o site" no menu e página sempre nova no web app
    add('</body>', '<!--xtr--><script src="/extras.js?v=2" defer></script>' + '\n</body>', '/extras.js')
    # 8) notificações (10/12/2026): sino no topo e painel; o bloco fica em tools/notificacoes.html (gerado pelo ntfcfg.py)
    try:
        bloco = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'notificacoes.html'), encoding='utf-8').read()
        add('</body>', bloco + '</body>', '<!--ntfcfg-->')
    except OSError:
        AVISOS.append('tools/notificacoes.html não achado')
    return out


if __name__ == '__main__':
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html')
    h = open(p, encoding='utf-8').read()
    t = trocas(h)
    for a in AVISOS:
        print('aviso:', a, file=sys.stderr)
    if '--json' in sys.argv:
        print(json.dumps([{'old_text': a, 'new_text': b} for a, b in t], ensure_ascii=False))
        sys.exit(0)
    for a, b in t:
        h = h.replace(a, b, 1)
    open(p, 'w', encoding='utf-8').write(h)
    print('trocas aplicadas: %d%s' % (len(t), '' if t else ' (já estava no padrão)'))
