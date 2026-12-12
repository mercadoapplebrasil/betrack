# BetTrack

Site independente que conta os dias da proibição das bets no Brasil (MP 1.394/2026).

Publicado em https://betrack.com.br pelo GitHub Pages (ramo `main`).

- `index.html`: o site inteiro, num arquivo só. O conteúdo fica no bloco de dados no começo do script.
- `EDICAO.md`: o padrão de edição, com o passo a passo de cada atualização.
- `CNAME`: o domínio betrack.com.br.
- `ROADMAP.md`: o que já foi feito e o que vem a seguir.
- `404.html` e `privacidade/index.html`: páginas de apoio, geradas por `tools/paginas.py`.
- `tools/aplicar-padrao.py`: devolve ao `index.html` o padrão dos sites (ícones, tema, link de pular, `<main>`, JSON-LD) se ele for regravado.
- `robots.txt`, `sitemap.xml`, `og.png`, ícones e `manifest.webmanifest`: SEO e instalação na Tela de Início. `google5dd4744fd3b29297.html` verifica o Search Console (não apagar).
- `_config.yml`: deixa a documentação fora do site publicado.

Sem dados pessoais e sem links para sites de apostas.

## Logo (12/12/2026)

- O símbolo é o tigre atrás das grades (escolha do Vila entre várias ideias): fundo laranja com listras, dois olhos e as grades em azul-marinho. É um tigre genérico, desenhado para o site.
- Fica em `favicon.svg`, no `<svg class="marca-s">` do topo do `index.html`, nos ícones PNG (`icon-192`, `icon-512`, `icon-maskable-512`, `apple-touch-icon`, `favicon-32`, `favicon.ico`) e no `og.png`.
- O símbolo antigo (duas plaquinhas de contador com eixo laranja) saiu.
