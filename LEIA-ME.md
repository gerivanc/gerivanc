# gerivan.me · edição 2027 — "Neon Chamfer"

Site pessoal de Gerivan Costa. Gerador estático próprio em Python (sem dependências, Python 3.8+).
O GitHub Pages publica **somente a pasta `docs/`** deste repositório em https://gerivan.me/.

## Estrutura

```
gerivanc/
├── build_site.py        ← gera index.html, index-de.html, index-fr.html, index-pt.html, 404.html, robots.txt, sitemap.xml, .well-known/security.txt
├── langs.py             ← idiomas da página principal (DE · EN · FR · PT, em ordem alfabética)
├── build_legal.py       ← gera privacy.html, terms.html, code-of-conduct.html (EN + PT na mesma página)
├── legal_content.py     ← textos jurídicos (EN e PT) e datas de atualização
├── sitekit.py           ← funções comuns: versão por hash, verificação de CSP, selos locais
├── check_build.py       ← confere se docs/ é exatamente o que as fontes geram (usado no CI)
├── tests/test_site.py   ← testes de conteúdo e segurança (unittest, sem instalar nada)
├── content/
│   ├── de · en · fr · pt (.json)  ← TODOS os textos do site, um arquivo por idioma
│   ├── xmas-en.json · xmas-pt.json← textos da edição de Natal
│   ├── pwa.json                   ← card de instalação (4 idiomas)
│   └── gh-snapshot.json           ← números do GitHub gravados na página
└── docs/                ← o site publicado (nunca edite os .html gerados à mão)
```

## Gerar o site

Ordem completa (rode na raiz do repositório):

```
python3 build_legal.py                 # páginas jurídicas → docs/
python3 build_site.py                  # edição regular (janeiro em diante) → docs/
python3 build_site.py --natal          # edição de Natal → docs-natal/ (cópia de docs/ + páginas natalinas)
python3 -m unittest discover -s tests  # testes
python3 check_build.py                 # confere docs/ × fontes, CSP e links locais
```

Opções do `build_site.py`:

| Opção | Para quê |
|---|---|
| `--natal` | gera a edição de Natal |
| `--offline` | não consulta a API do GitHub; usa `content/gh-snapshot.json` (build reprodutível) |
| `--out PASTA` | grava as páginas em outra pasta, que já precisa ter os assets |

> ⚠️ **Em dezembro, a pasta `docs/` do repositório está com a edição de Natal.** Para regenerá-la sem
> trocar de edição use: `python3 build_site.py --natal --out docs`. Rodar `python3 build_site.py`
> sem opções grava a edição de janeiro em `docs/`.

## Publicar

- **Natal (dezembro/2026):** `docs/` já está com a edição natalina — commit + push.
- **Janeiro/2027 (automático):** o workflow `.github/workflows/publish-2027.yml` (PR #5, branch `publish-2027`)
  troca o site para a edição regular em **01/01/2027 às 12:00 (Cuiabá)**: gera `docs/` a partir de `content/`
  da `main`, roda os testes e o `check_build.py`, faz o commit e pede o build do Pages.
  ⚠️ **O PR #5 precisa estar mesclado na `main` antes de 01/01/2027**, porque workflows agendados só rodam
  a partir do branch padrão. Plano B manual: `python3 build_site.py` + commit + push.
- A antiga branch `janeiro-2027` foi **apagada em 09/12/2026**: tinha parado em 04/12 e não tinha o TXT.MAG.
  Não recrie a edição de janeiro a partir dela.
- O workflow **build-check** roda em todo push e pull request: testes + `check_build.py`.
  Ele só lê o repositório; não publica nem altera nada.

## Editar textos

Nunca edite `index.html` / `index-pt.html` direto. Edite `content/en.json`, `content/pt.json`, `content/de.json` ou `content/fr.json` e gere de novo.

- Mudou um texto em um idioma? Mude nos quatro: os testes conferem se todos têm a mesma estrutura.
- Alemão usa "du"; francês usa "vous". As páginas jurídicas continuam em EN e PT.
- A seção `"lab"` (só em `de.json` e `fr.json`) é o laboratório de cifras: Enigma na página alemã e Vigenère na
  francesa (`docs/assets/js/cipher.js` e `docs/assets/css/cipher.css`).
- Novo idioma: `langs.py`, `content/<código>.json`, `content/pwa.json` e `docs/site-<código>.webmanifest`.

- Novo projeto: adicione um objeto em `"projects"` e o `id` dele na órbita certa em `"orbits"`.
- Nova entrada na linha do tempo: adicione em `"timeline"`.
- Visual ao vivo de um projeto novo: crie um `if pid == "..."` na função `hud()` do `build_site.py`.

## Segurança

- **CSP estrita em todas as páginas**, inclusive `matrix.html`, `typing-animation.html` e `status.html`:
  nenhum script ou estilo inline. O `sitekit.check_csp_clean()` impede o build se encontrar `<script>` inline
  (em qualquer forma), bloco `<style>`, atributo `style=`, manipulador `on*=` ou URL `javascript:`.
- O Matrix da edição de Natal abre num **iframe com `sandbox="allow-scripts"`**: roda isolado, sem acesso
  à página principal nem ao `localStorage`.
- **Versão dos arquivos por hash:** cada `?v=` é o início do SHA-256 do arquivo — muda só quando o arquivo muda.
- **`/.well-known/security.txt`** (RFC 9116): vence em `SECURITY_TXT_EXPIRES` no `build_site.py`.
  Os testes falham 30 dias antes, como lembrete para renovar.
- As GitHub Actions estão fixadas por SHA; o Dependabot abre PRs semanais para atualizá-las.

## Privacidade (selos e estatísticas)

- **Selos de texto fixo** (ex.: “Protocol · MTA-STS”) são desenhados pelo `sitekit.py` e servidos pelo próprio
  site (`docs/assets/img/badges/`), sem requisição a terceiros.
- **Selos ao vivo** (CI, PyPI, status/uptime) e os **cartões de estatísticas** continuam vindo de
  shields.io, komarev.com, vercel.app e demolab.com — estão declarados na Política de Privacidade,
  seção “Coleta de dados”. Se acrescentar um serviço novo, inclua-o lá e no `CSP` do `build_site.py`.

## PWA e offline

- `site.webmanifest` (EN) e `site-pt.webmanifest` (PT); card de instalação em `content/pwa.json`.
- `docs/sw.js` guarda os arquivos do próprio site para uso offline: páginas sempre pela rede primeiro
  (atualização imediata), CSS/JS/fontes do cache com atualização em segundo plano. Nada de terceiros é guardado.
  Para limpar o cache de todos os visitantes, mude `VERSION` no topo do `sw.js`.

## Acessibilidade

- Corpo em **Atkinson Hyperlegible**, 18 px; botão **Aa** (tecla `A`) com tamanho, animação, tema e contraste.
- Primeira visita segue o tema do sistema (`prefers-color-scheme`); respeita `prefers-reduced-motion` e `prefers-contrast`.
- Todas as imagens têm `width` e `height` (sem saltos de layout).
- Atalhos: `T` tema · `L` idioma · `A` opções de exibição.
