# Roadmap · BetTrack · betrack.com.br

Site independente que conta os dias da proibição das bets no Brasil (MP 1.394/2026). Sem dados pessoais e sem links para sites de apostas. Passo a passo de cada atualização: EDICAO.md. Padrões dos sites: PADRAO.md no repositório Bolaoloteca.

Atualizado em 09/12/2026.

## Feito
- [x] Notificações (10/12): sino no topo; nova linha com fonte em "O que mudou" vira notificação sozinha (ação "Notificar novidades", 8h às 22h)
- [x] Placa "o Brasil está há N dias sem bets" e contagem do prazo da MP
- [x] Linha do tempo clicável, com filtros por tema e a fonte de cada marco
- [x] O que mudou, em que pé estão o Congresso e o STF, cenários, os dois lados, números, todos os marcos e ajuda
- [x] Modo claro como padrão e escuro por botão; botão de atualizar
- [x] Domínio betrack.com.br no GitHub Pages
- [x] Padrão dos sites (09/12): ícones completos (ico, svg, png e Tela de Início), manifest, link de pular para o conteúdo, cor da barra do navegador por tema, imagem de compartilhamento, 404, Privacidade, robots e sitemap
- [x] Acessibilidade conferida (axe) nos dois modos de cor, em celular e computador
- [x] Search Console verificado pelo arquivo HTML e sitemap processado (09/12)
- [x] HTTPS obrigatório ligado no GitHub Pages (09/12)
- [x] Identidade visual (09/12): símbolo novo (placar de virar com a linha laranja do "track") no topo do site e em todos os ícones; logo, guia em PDF e arquivos no Drive › DESENVOLVEDOR › SITES › BetTrack
- [x] Rodapé menor (09/12): fontes, aviso e Privacidade em três linhas curtas
- [x] **Versão 1.0 (10/12/2026): lançamento público.** O número da versão fica no rodapé; mudança grande daqui pra frente vira 1.1, 1.2…

## Próximos (em ordem)
- [ ] Atualizar os marcos conforme o Congresso e o STF andarem (EDICAO.md); datas para vigiar: recesso de 23/12 a 01/02 e fim da MP em 04/03/2027
- [ ] Hospedar as fontes no próprio site (hoje vêm do Google Fonts): mais rápido e sem enviar o IP do visitante ao Google

## Depois
- [ ] Medição de acessos sem cookies
- [ ] Aviso por notificação quando a MP for votada ou o STF julgar
- [ ] Contagem equivalente para outras datas do setor, se fizer sentido

## Checklist de toda mudança
- git pull --rebase antes de editar e antes de publicar.
- Desde 10/12/2026 o index.html deste repositório é a fonte do site. A página antiga no Claude não é mais atualizada. Se alguém regravar o arquivo inteiro, rodar `python3 tools/aplicar-padrao.py` para devolver o padrão.
- Atualização automática: tarefa agendada "BetTrack: atualizar site", todo dia às 7h35 e às 19h35 (horário de Brasília). O texto da tarefa está em ROTINA.md.
- 404.html e privacidade/index.html saem de `python3 tools/paginas.py`; mudar o texto lá.
- Conferir em tela de celular, nos dois modos de cor, e sem erro no console ("BetTrack, confira os dados" aponta marco sem fonte).
- Marcar aqui o que foi feito.
