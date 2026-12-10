# Como editar o BetTrack

Tudo o que muda no site fica num bloco só, no começo do `<script>` do `index.html`, entre as linhas
`DADOS: edite só este bloco` e `FIM DOS DADOS`. Numa atualização normal, o resto do arquivo (visual e código) não é tocado.

A atualização de rotina é feita pela tarefa agendada descrita em ROTINA.md. Este guia vale para ela e para qualquer edição à mão.

Os campos dos marcos são os mesmos da Folhinha do Brasil (`d`, `e`, `h`, `t`, `l`, `c`, `x`, `m`). O BetTrack só acrescenta a fonte (`f`) e o número em destaque (`n` e `nl`).

## Passo a passo de uma atualização

1. `CONFERIDO`: troque a data e a hora da conferência. Elas aparecem em "O que mudou", em "Números" e no rodapé.
2. `FONTES`: se a notícia é nova, cadastre a fonte com uma chave curta, por exemplo `g1_1215`.
3. `LOG`: escreva a novidade no topo da lista. Mantenha de 6 a 8 itens e apague os mais antigos.
4. `EV`: se a novidade é um marco da linha do tempo, inclua no lugar certo da ordem de datas.
5. `FRENTES`: se o Congresso ou o STF mudaram de etapa, atualize `at` e o texto `s`.
6. `NUM`: troque os números que mudaram.
7. Rode `python3 tools/aplicar-padrao.py`: ele devolve o padrão dos sites (ícones, tema claro/escuro, link de pular, `<main>`, link de Privacidade) se a página tiver vindo sem ele.
8. Abra o site no celular e confira (veja "Conferência", no fim).
9. Faça o commit com a mensagem `Atualiza AAAA-MM-DD: o que mudou`.

## Os blocos

### CONFERIDO
- `d`: data da conferência, `AAAA-MM-DD`.
- `h`: hora, escrita como `20h` ou `9h30`.

### PRAZO
As datas da medida provisória. Só mudam se a regra mudar, por exemplo se o Congresso votar a MP.
- `pub`: dia da publicação, que é o dia 1 do prazo.
- `fora`: dia em que os sites saíram do ar. A placa do topo conta a partir dele.
- `fim`: último dia da MP.
- `recesso`: primeiro e último dia do recesso do Congresso, quando o prazo para.
- `dias`: tamanho do prazo, 120.

### TEMAS
Os filtros da linha do tempo, na ordem em que aparecem. Cada marco usa um deles no campo `c`.
Hoje: Governo, Congresso, Justiça, Futebol, Setor, Apostadores e Ilegais.

### FONTES
Uma linha por notícia ou documento:
- a chave, curta e sem espaço, como `bnl1207`;
- `n`: o nome que aparece no link, como `BNLData`;
- `s`: o assunto, em poucas palavras, para a lista de fontes do rodapé;
- `u`: o endereço completo, começando com `https://`.

O rodapé monta sozinho a lista com as fontes usadas.

### LOG (O que mudou)
- `d`: data, `AAAA-MM-DD`.
- `h`: hora, opcional, como `20h`.
- `t`: a novidade, em uma ou duas frases.
- `f`: lista de chaves de FONTES, opcional só para avisos do próprio site.

A mais recente fica em cima.

### EV (marcos da linha do tempo)
- `d`: data, `AAAA-MM-DD`.
- `e`: data final, só quando o marco dura mais de um dia.
- `h`: hora, opcional, no formato `18:30`.
- `l`: rótulo curto que aparece na faixa, com até 22 caracteres.
- `t`: título.
- `c`: tema, igual a um dos TEMAS.
- `x`: o texto do marco.
- `m`: `1` para marco principal (ponto maior e rótulo em negrito).
- `n` e `nl`: número em destaque e o que ele mede, opcionais. Exemplo: `n:"42 de 52"`, `nl:"vagas preenchidas na comissão mista"`.
- `f`: lista de chaves de FONTES. Obrigatório.

Mantenha a lista em ordem de data. Marcos do mesmo dia ficam juntos num ponto só da faixa.

### FRENTES (Em que pé está)
- `n`: nome da frente.
- `o`: a linha de baixo do título.
- `steps`: as etapas, em ordem.
- `at`: a etapa atual, contando do zero.
- `s`: o texto.
- `f`: fontes.

O quadro do prazo é calculado sozinho a partir de PRAZO.

### NUM (Números)
- `v`: o número, como aparece: `5.209`, `R$ 62,5 bi`, `−10%`.
- `l`: o que é.
- `s`: o detalhe.
- `f`: fontes.

## Regras de escrita
- Frases curtas, no presente: "Fux suspende os processos".
- Tom neutro: o que aconteceu e quem disse, sem opinião.
- Todo marco, novidade e número tem fonte.
- Números com ponto de milhar e vírgula decimal: 5.209 e R$ 62,5 bi.
- Datas sempre no formato `AAAA-MM-DD`.
- Sem links para sites de apostas e sem dados pessoais.

## Conferência
- Abra o console do navegador: se aparecer "BetTrack, confira os dados", a mensagem diz qual marco está sem fonte, com tema errado, fora da ordem ou com data inválida.
- No celular: a placa, a linha do tempo (toque num ponto, use Anterior e Próximo), os filtros e "Todos os marcos".
- Teste o tema escuro pelo botão da lua.
