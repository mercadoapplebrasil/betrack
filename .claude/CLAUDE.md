# BetTrack (betrack.com.br)

Conta os dias da proibição das bets no Brasil. Site estático no GitHub Pages, branch `main`, pasta raiz. Detalhes: `README.md` e `ROADMAP.md`.

## Aqui
- Como editar: `EDICAO.md`. Rotina diária: `ROTINA.md`. Tudo o que muda fica entre `DADOS: edite só este bloco` e `FIM DOS DADOS`, no `index.html`.
- Depois de editar, rode `python3 tools/aplicar-padrao.py`.
- Todo marco, novidade e número tem fonte. Sem link para casa de aposta, sem odds, sem dado pessoal, tom neutro.
- `404.html` e `privacidade/` saem de `tools/paginas.py`.
- Mudança no `index.html` pode disparar notificação (`avisar.yml` compara o `LOG`).

## Regras de todos os sites
- Textos em português do Brasil. Na tela, escreva "notificação", nunca "aviso".
- `git pull --rebase` antes de editar e antes do push: há robôs e tarefas publicando nos repositórios. Nada de comando destrutivo no git.
- Só entra informação com fonte. Nada de segredo, senha ou dado de cliente aqui: o repositório é público.
- Mudou visual ou código: abrir em 375 e 414 px, no claro e no escuro, sem rolagem lateral, sem erro de JavaScript e sem imagem quebrada. Depois do push, conferir se o GitHub Pages publicou.
- Não apagar `CNAME`, `google5dd4744fd3b29297.html` (Search Console) nem os ícones da raiz.
- Padrão completo: `.github/PADRAO-SITES.md` no repositório lotoavenida e `PADRAO.md` no Bolaoloteca (é de lá, em `fonte/`, que sai o `extras.js` de todos).
