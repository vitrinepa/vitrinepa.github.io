# Vitrine PA: manual da marca

Este arquivo vale para tudo que leva o nome da Vitrine PA: o site, os posts, os stories e a assinatura nos sites dos clientes.

## A ideia

O símbolo é um **pino de mapa com uma janela de loja**, e uma das folhas da janela está **acesa**.

- O pino é o endereço: a página mostra onde fica a loja, e o cliente toca para ver o caminho.
- A janela é a vitrine: a loja mostrando o que vende.
- A folha acesa diz "loja aberta" e lembra, sem clichê, a Capital da Energia.
- As cores vêm do lugar: o verde do São Francisco, o laranja dos cânions, a areia e a rocha.

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `brand/logo.svg` / `brand/logo.png` | Logo horizontal para fundo claro (site, documentos) |
| `brand/logo-negativo.svg` / `brand/logo-negativo.png` | Logo horizontal para fundo escuro (Rocha) |
| `brand/logo-vertical.svg` / `brand/logo-vertical-negativo.svg` | Símbolo em cima, nome embaixo (posts quadrados, capas de destaque) |
| `brand/simbolo.svg` | Só o pino (selo, marca-d'água, ícones) |
| `brand/perfil-instagram.png` | Foto de perfil 1080 × 1080, já com folga para o corte em círculo |
| `brand/og-image.png` | Imagem que aparece quando o link é compartilhado no WhatsApp (1200 × 630) |
| `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | Ícones da aba do navegador e da tela inicial do celular |
| `brand/fontes/` | Fontes completas (TTF) para instalar no computador e usar nos posts |
| `ferramentas/gerar_marca.py` | Recria todos os arquivos acima a partir do código |

Os SVGs têm o texto convertido em curvas, então abrem certo em qualquer programa, mesmo sem as fontes instaladas.

## Cores

### Principais

| Nome | Hex | RGB | Uso |
|---|---|---|---|
| **Rio** | `#0E6B66` | 14, 107, 102 | Estrutura: faixas de seção, links, ícones de confirmação |
| **Cânion** | `#B04F22` | 176, 79, 34 | Ação: botões, o pino, etiquetas. Use pouco, só onde se clica ou onde se quer chamar o olho |
| **Areia** | `#F7F0E6` | 247, 240, 230 | Fundo principal |
| **Rocha** | `#1A2627` | 26, 38, 39 | Texto e fundos escuros |

### De apoio

| Nome | Hex | Uso |
|---|---|---|
| Cânion claro | `#E58A55` | Botões e destaques **sobre fundo Rocha** (o Cânion normal fica apagado no escuro) |
| Rio claro | `#DCEBE7` | Fundo suave para separar uma seção |
| Areia escura | `#ECE2D2` | Quadras do mapa, áreas de apoio |
| Texto suave | `#4A5657` | Textos secundários sobre Areia |
| Margem do mapa | `#DDA27C` | Só na ilustração do mapa, nunca em texto |

### Combinações de texto que passam no WCAG AA (contraste mínimo de 4,5:1)

| Texto | Fundo | Contraste |
|---|---|---|
| Rocha | Areia | 13,7:1 |
| Areia | Rocha | 13,7:1 |
| Rocha | Rio claro | 12,7:1 |
| Texto suave | Areia | 6,7:1 |
| Branco | Rio | 6,3:1 |
| Cânion claro | Rocha | 6,0:1 |
| Rocha | Cânion claro | 6,0:1 |
| Rio | Areia | 5,6:1 |
| Areia | Rio | 5,6:1 |
| Branco | Cânion | 5,3:1 |
| Rio | Rio claro | 5,2:1 |
| Cânion | Areia | 4,65:1 |
| Areia | Cânion | 4,65:1 |

### Combinações proibidas para texto

| Texto | Fundo | Contraste |
|---|---|---|
| Rio | Rocha | 2,5:1 |
| Cânion | Rocha | 2,9:1 (no escuro, use Cânion claro) |
| Cânion claro | Rio | 2,4:1 |
| Cânion | Rio | 1,2:1 |

## Tipografia

As duas fontes são gratuitas, do Google Fonts, com licença OFL (pode usar em trabalho comercial).

| Papel | Fonte | Pesos | Regras |
|---|---|---|---|
| Títulos e o nome da marca | [Unbounded](https://fonts.google.com/specimen/Unbounded) | 600 e 700 | Só em títulos curtos (até umas 8 palavras). Espaçamento entre letras de −0,02em. Nunca em parágrafos. |
| Textos, botões e preços pequenos | [Atkinson Hyperlegible Next](https://fonts.google.com/specimen/Atkinson+Hyperlegible+Next) | 400 e 700 | Foi desenhada para ser fácil de ler, e por isso foi escolhida para um público que lê no celular, às vezes no sol. Mínimo de 16 px; no site, 18 px. |

O zero da Atkinson é cortado (0 com um traço) de propósito, para não confundir com a letra O. Em preço grande, como o "R$ 200", use a Unbounded.

Se a fonte não carregar, as alternativas são Arial Black para títulos e a fonte do sistema para textos.

### Escala (site, celular → computador)

| Elemento | Tamanho | Altura da linha |
|---|---|---|
| Título principal (h1) | 30 → 56 px | 1,08 |
| Título de seção (h2) | 24 → 38 px | 1,15 |
| Subtítulo (h3) | 19 → 21 px | 1,3 |
| Texto | 18 px | 1,55 |
| Texto pequeno | 16 px | 1,5 |

Linha de texto com no máximo uns 65 caracteres (no site, `max-width: 38rem`).

### Escala para posts (1080 px de largura)

| Elemento | Tamanho |
|---|---|
| Título | Unbounded 700, 72–96 px |
| Texto | Atkinson 400, 36–44 px |
| Rodapé do post (@vitrine.pa) | Atkinson 700, 28–32 px |

## Espaçamentos e formas

Base de 4 px. Use só estes valores:

| Token | Valor | Uso típico |
|---|---|---|
| `--e-1` | 4 px | Entre ícone e texto colado |
| `--e-2` | 8 px | Dentro de etiquetas |
| `--e-3` | 12 px | Entre itens de lista |
| `--e-4` | 16 px | Entre parágrafos; margem lateral no celular (20 px no site) |
| `--e-5` | 24 px | Dentro de blocos |
| `--e-6` | 32 px | Entre título e conteúdo |
| `--e-7` | 48 px | Entre blocos de uma seção |
| `--e-8` | 64 px | Entre seções no celular |
| `--e-9` | 96 px | Entre seções no computador |

Cantos arredondados, cada um com um papel:

| Forma | Raio |
|---|---|
| Botões e etiquetas | totalmente redondos (pílula) |
| Balões de conversa | 18 px |
| Blocos de destaque (preço) | 22 px |
| Mapa da abertura | 32 px |

## O logo

### Área de proteção

Deixe em volta do logo um espaço livre igual à **altura do "V" de Vitrine** (40% da altura do logo). Nada de texto, borda ou foto dentro dessa área.

### Tamanho mínimo

- Logo horizontal: 32 px de altura na tela, 12 mm impresso.
- Símbolo sozinho: 24 px (o favicon de 16 px é a única exceção).

### Fundos

- **Areia, branco ou fundos claros:** `logo.svg`.
- **Rocha ou fundos escuros:** `logo-negativo.svg`.
- **Rio:** `logo-negativo.svg` funciona, mas prefira Areia ou Rocha.
- **Cânion:** não use o logo sobre o laranja, porque o pino some.
- **Fotos:** só sobre uma faixa ou caixa de cor sólida (Areia ou Rocha), nunca direto na foto.

### Não faça

- Não estique, não achate, não gire.
- Não troque as cores do pino nem mude a folha acesa de lugar.
- Não ponha contorno, sombra, brilho ou degradê.
- Não reescreva "Vitrine PA" em outra fonte. Use sempre o arquivo.
- Não separe o selo "PA" do nome.

### Foto de perfil

Use `brand/perfil-instagram.png`. O pino ocupa cerca de 68% do raio do círculo, então nada é cortado no recorte nem atrapalhado pelo anel dos stories.

## Posts e stories

- **Formatos:** feed retrato 1080 × 1350, feed quadrado 1080 × 1080, stories 1080 × 1920.
- **Margem:** 80 px em volta no feed. Nos stories, deixe livres os 250 px de cima e os 340 px de baixo, que ficam embaixo dos botões do app.
- **Fundos:** Areia (padrão), Rocha (para contraste) ou Rio (para variar). Cânion só em detalhes: etiquetas, setas, o botão desenhado.
- **Assinatura:** `@vitrine.pa` no rodapé, ou o símbolo pequeno num canto.
- **Sem invenção:** nada de loja fictícia apresentada como cliente, depoimento, número de clientes, logo de cliente ou estatística que não seja real. Enquanto não houver clientes, a amostra do trabalho é o próprio site da Vitrine PA.

## Jeito de escrever

- Fale como no balcão: "a gente", "sua loja", "você vê pronta".
- Frases curtas. Um assunto por frase.
- Troque o termo técnico pelo que o dono da loja entende:

| Em vez de | Diga |
|---|---|
| landing page, site institucional | página da sua loja |
| SEO, indexação | aparecer no Google |
| domínio | endereço do site (ex.: sualoja.com.br) |
| responsivo | funciona no celular |
| CTA | botão |
| hospedagem | deixar a página no ar |

- Nos botões, diga o que acontece: "Chamar no WhatsApp", "Ver o preço".

## Nos sites dos clientes

O site da Vitrine PA foi organizado para servir de base:

- `css/marca.css` guarda **só** as cores, fontes e medidas. Para um cliente, copie esse arquivo e troque os valores pelas cores da loja.
- `css/base.css` guarda os componentes reaproveitáveis (botão, lista, perguntas, rodapé, botão flutuante do WhatsApp). Não precisa mexer.
- `css/vitrine.css` é só da página da Vitrine PA. Num site de cliente, ele vira um `css/loja.css` com o que for próprio daquela loja.

Ao escolher as cores de um cliente, confira o contraste do texto (mínimo de 4,5:1; dá para testar em <https://webaim.org/resources/contrastchecker/>).

Se quiser, assine o rodapé dos clientes com uma linha discreta: "Página feita pela Vitrine PA", com link para o Instagram.

## Recriar os arquivos da marca

```bash
python3 -m venv .venv
.venv/bin/pip install -r ferramentas/requirements.txt
.venv/bin/python ferramentas/gerar_marca.py
```

Precisa do `rsvg-convert` (pacote `librsvg`) e do `magick` (pacote `imagemagick`). As cores e medidas ficam no começo do `ferramentas/gerar_marca.py`.
