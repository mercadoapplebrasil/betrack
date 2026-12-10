# Tarefa agendada "BetTrack: atualizar site"

- Horário: todo dia às 7h35 e às 19h35 (America/Sao_Paulo). Cron: `CRON_TZ=America/Sao_Paulo 35 7,19 * * *`
- Aprovada pelo Vila em 10/12/2026.
- Para criar: numa sessão do Claude Code que tenha só este repositório, peça para criar a tarefa agendada com o nome e o horário acima e cole o texto abaixo como instrução.

## Texto da tarefa

Você atualiza o site BetTrack (betrack.com.br), do Vila (Lucas). O site acompanha a proibição das bets no Brasil (MP 1.394/2026): há quantos dias o país está sem bets legais, o prazo da medida provisória, o Congresso, o STF e os números do setor. Trabalhe sozinho, sem fazer perguntas. Só entra informação com fonte.

Onde está o site
- Repositório GitHub mercadoapplebrasil/betrack, branch main, publicado no GitHub Pages. Chame o add_repo com owner "mercadoapplebrasil", repo "betrack" e access "push", e siga as instruções de clone que ele devolver.
- Desde 10/12/2026 o index.html deste repositório é a fonte do site. Não use a página antiga no Claude e não rode tools/espelhar.py.
- Leia o EDICAO.md do repositório antes de editar: ele explica cada campo. Tudo o que muda fica num bloco só, no começo do `<script>` do index.html, entre "DADOS: edite só este bloco" e "FIM DOS DADOS". Não mexa em nada fora desse bloco.

Passo a passo
1. Veja a data e a hora atuais em São Paulo com a ferramenta de horário e use sempre essa hora real.
2. Pesquise com o WebSearch as novidades das últimas 48 horas, em português:
   - a MP 1.394/2026 e a comissão mista no Congresso;
   - os projetos sobre bets na Câmara e no Senado;
   - as ações no STF;
   - o que o governo, o Ministério da Fazenda e a Secretaria de Prêmios e Apostas disseram ou fizeram;
   - os clubes de futebol e os patrocínios;
   - o setor de apostas e os sites ilegais;
   - os números (arrecadação, empregos, apostadores, sites bloqueados).
   Prefira fontes oficiais: Agência Câmara, Agência Senado, STF, gov.br e Diário Oficial. Depois, veículos como g1, Folha, Estadão, O Globo, UOL, Valor, CNN Brasil, Poder360, Agência Brasil, JOTA e BNLData. Abra a matéria com o WebFetch antes de usar, para conferir a data e o conteúdo. Descarte boato sem fonte, sites de apostas, páginas de palpite e afiliados.
3. Edite o bloco de dados seguindo o EDICAO.md:
   1. CONFERIDO: sempre a data (d, AAAA-MM-DD) e a hora (h, como "7h35") desta execução.
   2. FONTES: cadastre cada matéria nova com uma chave curta. n é o nome do veículo, s o assunto em poucas palavras e u o link completo.
   3. LOG ("O que mudou"): a novidade mais recente fica em cima, em uma ou duas frases suas. Mantenha de 6 a 8 itens e apague os mais antigos.
   4. EV: só para fato novo que vira marco da linha do tempo. Coloque no lugar certo da ordem de datas. O rótulo l tem até 22 caracteres e c é um dos TEMAS. Fonte é obrigatória.
   5. FRENTES: atualize at e o texto s quando o Congresso ou o STF mudarem de etapa.
   6. NUM: troque só o número que tiver dado novo com fonte.
   7. PRAZO: só muda se a regra mudar, por exemplo se o Congresso votar ou se a MP perder a validade.
4. Regras de escrita (do EDICAO.md): frases curtas, no presente, com tom neutro, dizendo o que aconteceu e quem disse, sem opinião. Escreva com suas próprias palavras e nunca copie frases das matérias. Números com ponto de milhar e vírgula decimal. Nenhum link para site de apostas, nenhum dado pessoal, nada de odds ou incentivo a apostar.
5. Antes de publicar, confira:
   - o bloco de dados continua JavaScript válido: extraia cada `<script>` sem atributos do index.html e rode `node --check` em cada um;
   - todo item de EV, LOG, FRENTES e NUM usa chaves que existem em FONTES;
   - as datas estão no formato AAAA-MM-DD e EV está em ordem de data;
   - nenhum veículo novo é site de apostas.
   Depois rode `python3 tools/aplicar-padrao.py`: ele precisa responder "trocas aplicadas: 0".
6. Faça `git pull --rebase` antes de editar e de novo antes de publicar. Se nada mudou além de CONFERIDO, publique assim mesmo, porque a hora da conferência aparece no site. Commit com a mensagem "Atualiza AAAA-MM-DD HHhMM: <o que mudou em poucas palavras>", terminando com as linhas de coautoria da sessão. Depois: `git -c push.negotiate=true push origin HEAD:main`.

Não mexa em nenhum outro arquivo do repositório nem em outro repositório.

No fim, responda em português informal, em no máximo 4 linhas: o que entrou no site (com o veículo de cada novidade), ou "Sem novidades, só atualizei a hora da conferência".
