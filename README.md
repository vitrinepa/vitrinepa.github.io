# Vitrine PA: site

Site de página única da Vitrine PA, feito em HTML e CSS puros: sem framework, sem etapa de build e sem JavaScript.
O manual da marca (cores, fontes, regras de uso) está em [BRAND.md](BRAND.md).

## O que tem aqui

```
index.html            a página
css/marca.css         cores, fontes e medidas (é o que muda de um site para outro)
css/base.css          componentes reaproveitáveis: botão, lista, perguntas, rodapé, botão do WhatsApp
css/vitrine.css       o que é só desta página
fonts/                fontes do site (woff2, só com os caracteres do português)
img/mapa.svg          ilustração da abertura
brand/                logos, símbolo, foto de perfil, imagem de compartilhamento, fontes completas
brand/opcoes/         as 3 direções de logo que foram avaliadas
ferramentas/          script que recria os arquivos da marca
favicon.*, apple-touch-icon.png, icon-*.png, site.webmanifest   ícones
.nojekyll             avisa o GitHub Pages para publicar os arquivos como estão
```

## Ver no computador

Na pasta do projeto:

```bash
python3 -m http.server 8000
```

Abra <http://localhost:8000>.

## Testar no celular (mesma rede Wi-Fi)

1. No computador, sirva o site para a rede:

   ```bash
   python3 -m http.server 8000 --bind 0.0.0.0
   ```

2. Descubra o IP do computador na rede:

   ```bash
   ip -4 -o addr show scope global | awk '{print $2, $4}'
   ```

   Use o endereço da placa de rede ou do Wi-Fi (algo como `192.168.x.x`), não o do `docker0`.

3. No celular, conectado **ao mesmo Wi-Fi** (não no 4G), abra `http://192.168.x.x:8000`.

Se não abrir:
- confira se o celular está mesmo no Wi-Fi da casa, e não numa rede de convidados (redes de convidados costumam isolar os aparelhos);
- se você ligar um firewall (ufw, firewalld), libere a porta 8000.

Para parar o servidor, aperte `Ctrl+C` no terminal.

## Antes de publicar: textos que são decisão sua

Escrevi estes trechos com base no que foi combinado. Confira se valem para o seu negócio:

- **Preço:** "Pagamento único, só depois que você aprovar a página" e "Ajustes até a página ficar do seu jeito" (seção Preço).
- **Prazo:** "A página fica pronta em poucos dias" (Perguntas frequentes). Se quiser prometer um prazo fixo, troque aqui.
- **Endereço:** "Sua página já vem com um endereço pronto para compartilhar, sem custo a mais" e "o registro [do domínio] é pago à parte, uma vez por ano" (Perguntas frequentes).

## Publicar no GitHub Pages

O GitHub Pages é gratuito para repositórios **públicos**. Tudo nesta pasta ficará visível (o telefone e o e-mail já estão no site de qualquer forma).

### 1. Primeiro commit

```bash
cd ~/vitrine-pa
git add -A
git commit -m "Site e marca da Vitrine PA"
```

### 2. Criar o repositório e enviar

Escolha **um** dos caminhos.

**Pelo site do GitHub:**

1. Entre em <https://github.com/new>.
2. Dono: a organização `vitrinepa`. Nome: `vitrinepa.github.io`. Marque **Public**. **Não** marque README, .gitignore nem licença.
3. Clique em **Create repository** e rode:

   ```bash
   git remote add origin https://github.com/vitrinepa/vitrinepa.github.io.git
   git push -u origin main
   ```

**Pelo terminal (gh, logado numa conta admin da organização `vitrinepa`):**

```bash
gh repo create vitrinepa/vitrinepa.github.io --public --source=. --remote=origin --push
```

### 3. Ligar o GitHub Pages

No repositório: **Settings → Pages → Build and deployment**.

- **Source:** Deploy from a branch
- **Branch:** `main`, pasta `/ (root)`, depois **Save**

Ou pelo terminal:

```bash
gh api -X POST repos/vitrinepa/vitrinepa.github.io/pages -f "source[branch]=main" -f "source[path]=/"
```

Depois de um ou dois minutos, o site fica em **<https://vitrinepa.github.io/>**.
O andamento aparece na aba **Actions** do repositório.

### 4. Testar a pré-visualização no WhatsApp

Mande o link para você mesmo no WhatsApp. Deve aparecer a imagem `brand/og-image.png` com o título.

- O WhatsApp guarda a pré-visualização antiga. Para forçar uma nova, mande o link com algo no fim, como `https://vitrinepa.github.io/?v=2`.
- Para conferir o que o Facebook e o Instagram enxergam, use <https://developers.facebook.com/tools/debug/>.

### Se mudar o endereço

O endereço do site aparece em 3 linhas do `index.html` marcadas com `<!-- URL -->` (`canonical`, `og:url` e `og:image`).
Se o endereço mudar (com domínio próprio), troque nessas 3 linhas. A imagem de pré-visualização precisa de endereço completo, com `https://`.

### Atualizar o site depois

```bash
git add -A
git commit -m "O que mudou"
git push
```

O GitHub Pages publica de novo em um ou dois minutos.

### Domínio próprio (opcional)

1. Registre o domínio (domínios .br são registrados no <https://registro.br>).
2. Crie na raiz do projeto um arquivo `CNAME` contendo só o domínio, como `vitrinepa.com.br`.
3. No painel de DNS do domínio, crie:
   - quatro registros `A` para `@`, apontando para `185.199.108.153`, `185.199.109.153`, `185.199.110.153` e `185.199.111.153`;
   - um registro `CNAME` para `www`, apontando para `vitrinepa.github.io`.
4. Em **Settings → Pages**, preencha **Custom domain** e marque **Enforce HTTPS** quando liberar.
5. Troque as 3 linhas `<!-- URL -->` do `index.html`.

## Usar como base para o site de um cliente

1. Copie a pasta sem o histórico e sem as coisas da marca Vitrine PA:

   ```bash
   rsync -a --exclude .git --exclude .venv --exclude brand --exclude ferramentas --exclude img \
     --exclude BRAND.md --exclude README.md ~/vitrine-pa/ ~/clientes/nome-da-loja/
   ```

   Os ícones (`favicon.*`, `apple-touch-icon.png`, `icon-*.png`) e o `site.webmanifest` vêm junto, mas são da Vitrine PA: troque pelos da loja.

2. **`css/marca.css`**: troque as cores e as fontes pelas da loja. O resto do CSS só usa as variáveis da parte "Papéis", então muda tudo junto. Confira o contraste do texto (mínimo de 4,5:1) em <https://webaim.org/resources/contrastchecker/>.
3. **`css/base.css`**: mantenha como está.
4. **`css/vitrine.css`**: apague e crie um `css/loja.css` com o que for próprio da loja. Troque o nome no `<link>` do `index.html`.
5. **`index.html`**: reaproveite o `<head>` (troque título, descrição, URLs e imagem), os ícones, o botão de WhatsApp, as perguntas e o rodapé.
6. **Fontes:** para trocar, baixe a fonte do Google Fonts e gere uma versão leve (rode na pasta da Vitrine PA, onde fica o `.venv`):

   ```bash
   python3 -m venv .venv && .venv/bin/pip install -r ferramentas/requirements.txt
   .venv/bin/pyftsubset Fonte.ttf --flavor=woff2 --output-file=fonts/fonte-latin.woff2 \
     --unicodes="U+0000-00FF,U+0131,U+0152-0153,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212"
   ```

   Ou, mais simples, use o `<link>` que o próprio Google Fonts oferece.

Trechos úteis para as páginas de clientes:

```html
<!-- Botão de WhatsApp com mensagem pronta (espaço vira %20, ! vira %21, á vira %C3%A1) -->
<a class="botao botao--grande" href="https://wa.me/5575999999999?text=Oi%21%20Vi%20a%20p%C3%A1gina%20da%20loja.">
  Chamar no WhatsApp
</a>

<!-- Abrir o endereço no app de mapas do celular (leve, sem carregar mapa na página) -->
<a href="https://www.google.com/maps/search/?api=1&query=Nome+da+Loja+Paulo+Afonso+BA">Ver no mapa</a>
```

Para transformar qualquer mensagem no formato do link:

```bash
python3 -c "import urllib.parse; print(urllib.parse.quote('Oi! Vi a página da loja.', safe=''))"
```

## Recriar os arquivos da marca

```bash
python3 -m venv .venv
.venv/bin/pip install -r ferramentas/requirements.txt
.venv/bin/python ferramentas/gerar_marca.py
```

Precisa do `rsvg-convert` (pacote `librsvg`) e do `magick` (pacote `imagemagick`), que já estão instalados nesta máquina.
