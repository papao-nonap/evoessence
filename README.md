# Evoessence — Planejamento Anual 2026/2027

Site de apresentação do projeto de planejamento anual da Evoessence, cobrindo:

- **Campanhas** — Planejamento mensal de campanhas e ativações (Maio 2026 a Abril 2027)
- **Eventos** — Plano de presença nos eventos Evoessence × Método EVO
- **Embaixadores** — Programa completo de embaixadores
- **Investimentos** — Budget anual de marketing detalhado

## Estrutura

Site estático single-page em HTML/CSS/JS puro, totalmente autocontido em `index.html`.
Nenhuma dependência de build — apenas Google Fonts via CDN.

## Deploy

### Vercel

```bash
# Via CLI
npm i -g vercel
vercel

# Ou via interface web
# 1. Importar o repositório em https://vercel.com/new
# 2. Framework Preset: "Other"
# 3. Build Command: (vazio)
# 4. Output Directory: (vazio — usa a raiz)
# 5. Deploy
```

Vercel detecta automaticamente como site estático e serve `index.html`.

### Local

Abra `index.html` diretamente no navegador, ou rode um servidor local:

```bash
python -m http.server 8090
# Acesse http://localhost:8090
```
