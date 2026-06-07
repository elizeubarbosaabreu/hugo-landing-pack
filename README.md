# Hugo Landing Pack

**50 modelos de landing pages de alta conversão para o [Hugo](https://gohugo.io/)**

Cada template é um tema Hugo completo e independente com design responsivo, paleta de cores exclusiva e layout otimizado para conversão. Perfeito para criar páginas profissionais para qualquer nicho — SaaS, portfólio, restaurante, clínica, academia, igreja, e muito mais.

## Índice

- [Pré-requisitos](#pré-requisitos)
- [Instalação do Hugo](#instalação-do-hugo)
  - [Linux](#linux)
  - [macOS](#macos)
  - [Windows](#windows)
- [Como usar um template](#como-usar-um-template)
  - [1. Escolha um template](#1-escolha-um-template)
  - [2. Crie um novo site Hugo](#2-crie-um-novo-site-hugo)
  - [3. Copie o template como tema](#3-copie-o-template-como-tema)
  - [4. Configure o site](#4-configure-o-site)
  - [5. Personalize o conteúdo](#5-personalize-o-conteúdo)
  - [6. Teste localmente](#6-teste-localmente)
- [Personalização](#personalização)
  - [Cores](#cores)
  - [Conteúdo dos cards](#conteúdo-dos-cards)
  - [Tipografia](#tipografia)
- [Lista de templates](#lista-de-templates)
- [Publicação](#publicação)
  - [Vercel](#vercel)
  - [Netlify](#netlify)
  - [GitHub Pages](#github-pages)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Licença](#licença)

---

## Pré-requisitos

- Git
- Hugo (**versão 0.110.0** ou superior)

---

## Instalação do Hugo

### Linux

**Ubuntu/Debian:**

```bash
sudo apt update && sudo apt install hugo
```

**Ou baixe o binário direto do GitHub:**

```bash
# Substitua pela versão mais recente em https://github.com/gohugoio/hugo/releases
wget https://github.com/gohugoio/hugo/releases/download/v0.145.0/hugo_extended_0.145.0_linux-amd64.deb
sudo dpkg -i hugo_extended_0.145.0_linux-amd64.deb
```

**Arch Linux:**

```bash
sudo pacman -S hugo
```

**Fedora:**

```bash
sudo dnf install hugo
```

### macOS

**Com Homebrew:**

```bash
brew install hugo
```

### Windows

**Com Chocolatey:**

```powershell
choco install hugo-extended -confirm
```

**Com Scoop:**

```powershell
scoop install hugo-extended
```

**Ou baixe o instalador em:** https://github.com/gohugoio/hugo/releases

### Verifique a instalação

```bash
hugo version
```

---

## Como usar um template

### 1. Escolha um template

Navegue até a pasta `templates/` e escolha o template desejado. Exemplo:

```bash
ls templates/
```

### 2. Crie um novo site Hugo

```bash
hugo new site meu-site
cd meu-site
```

### 3. Copie o template como tema

```bash
# Copie o template escolhido para a pasta themes
cp -r ../templates/landing-saas themes/landing-saas

# Ou copie todos os templates de uma vez
cp -r ../templates/* themes/
```

### 4. Configure o site

Edite o arquivo `hugo.toml` na raiz do seu site:

```toml
baseURL = 'https://seudominio.com/'
languageCode = 'pt-BR'
title = 'Meu Site'
theme = 'landing-saas'

[params]
  author = 'Seu Nome'
  description = 'Descrição do seu negócio'
  heroTitle = 'Sua mensagem principal aqui'
  heroSubtitle = 'Uma descrição convincente do seu produto ou serviço'
  phone = '(11) 99999-8888'
  email = 'contato@seudominio.com'
```

> **Nota:** Substitua `landing-saas` pelo nome do template que você escolheu.

### 5. Personalize o conteúdo

Os templates usam `params` no `hugo.toml` para configurar:

| Parâmetro | Descrição | Exemplo |
|-----------|-----------|---------|
| `author` | Seu nome ou empresa | `'Maria Silva'` |
| `description` | Meta description da página | `'Descrição do SEO'` |
| `heroTitle` | Título principal do hero | `'Transforme seus resultados'` |
| `heroSubtitle` | Subtítulo do hero | `'Solução completa para você'` |
| `phone` | Telefone de contato | `'(11) 99999-8888'` |
| `email` | Email de contato | `'contato@exemplo.com'` |
| `address` | Endereço | `'São Paulo, SP'` |

**Personalizando os serviços (cards):**

Adicione no `hugo.toml`:

```toml
[[params.services]]
  icon = "fas fa-star"
  title = "Qualidade"
  text = "Serviço com excelência e padrão de qualidade internacional."

[[params.services]]
  icon = "fas fa-clock"
  title = "Agilidade"
  text = "Entregas rápidas sem comprometer a qualidade."

[[params.services]]
  icon = "fas fa-headset"
  title = "Suporte"
  text = "Suporte dedicado 24 horas por dia, 7 dias por semana."
```

**Personalizando os depoimentos:**

```toml
[[params.testimonials]]
  name = "Maria Silva"
  text = "Excelente serviço! Superou todas as minhas expectativas."

[[params.testimonials]]
  name = "João Santos"
  text = "Resultado incrível. Profissionais muito competentes."
```

### 6. Teste localmente

```bash
hugo server -D
```

Acesse `http://localhost:1313` no navegador.

---

## Personalização

### Cores

Edite `themes/seu-template/static/css/style.css`. As cores principais são definidas no `body` e em classes específicas. Procure pelos valores hexa (`#6C63FF`, etc.) e substitua pelas cores da sua marca.

### Conteúdo dos cards

Os cards de serviços, depoimentos e benefícios usam listas no `hugo.toml` (veja a seção [Personalize o conteúdo](#5-personalize-o-conteúdo)).

### Tipografia

Cada template usa uma fonte do Google Fonts diferente. Para alterar:

1. Edite `layouts/_default/baseof.html` e substitua o link da fonte
2. Atualize o `font-family` no `style.css`

---

## Lista de templates

| # | Template | Nicho | Layout | Cor de destaque |
|---|----------|-------|--------|-----------------|
| 1 | `landing-saas` | SaaS / Startup | Split Hero | `#FF6584` |
| 2 | `landing-portfolio` | Portfólio / Dev | Cards Grid | `#e94560` |
| 3 | `landing-restaurant` | Restaurante / Chef | Hero Overlay | `#D4A574` |
| 4 | `landing-app` | App Mobile | Phone Mockup | `#58A6FF` |
| 5 | `landing-ebook` | E-book / Lead Magnet | Split Form | `#E94560` |
| 6 | `landing-event` | Eventos | Countdown | `#f9813a` |
| 7 | `landing-fitness` | Academia | Hero Full | `#FF4500` |
| 8 | `landing-consulting` | Consultoria | Split Hero | `#d1495b` |
| 9 | `landing-course` | Curso Online | Cards Grid | `#FFD700` |
| 10 | `landing-photography` | Fotografia | Masonry | `#C9A96E` |
| 11 | `landing-realestate` | Imobiliária | Cards Grid | `#FFB347` |
| 12 | `landing-wedding` | Casamento | Hero Overlay | `#E8C4D8` |
| 13 | `landing-dentist` | Dentista | Split Hero | `#0077B6` |
| 14 | `landing-lawyer` | Advogado | Hero Full | `#C5A55A` |
| 15 | `landing-music` | Músico | Hero Full | `#1DB954` |
| 16 | `landing-podcast` | Podcast | Cards Grid | `#E94560` |
| 17 | `landing-coaching` | Coaching | Split Form | `#F39C12` |
| 18 | `landing-nonprofit` | ONG | Hero Overlay | `#FF6B35` |
| 19 | `landing-ecommerce` | E-commerce | Split Hero | `#FF4136` |
| 20 | `landing-travel` | Viagem | Cards Grid | `#F4A261` |
| 21 | `landing-freelancer` | Freelancer | Split Hero | `#7dcfff` |
| 22 | `landing-construction` | Construção | Masonry | `#F7C948` |
| 23 | `landing-beauty` | Beleza / Estética | Hero Overlay | `#FF69B4` |
| 24 | `landing-pet` | Pet Shop | Cards Grid | `#FFB703` |
| 25 | `landing-tech-startup` | Tech Startup | Split Hero | `#00FF88` |
| 26 | `landing-newsletter` | Newsletter | Split Form | `#FF8906` |
| 27 | `landing-webinar` | Webinar | Countdown | `#FF6B6B` |
| 28 | `landing-church` | Igreja | Hero Full | `#D4AF37` |
| 29 | `landing-creator` | Criador de Conteúdo | Cards Grid | `#CDD6F4` |
| 30 | `landing-agency` | Agência Digital | Split Hero | `#FF3366` |
| 31 | `landing-medical` | Médico | Split Hero | `#028090` |
| 32 | `landing-therapist` | Terapeuta | Hero Overlay | `#E8C4A0` |
| 33 | `landing-gym` | Crossfit | Hero Full | `#E63946` |
| 34 | `landing-yoga` | Yoga | Split Hero | `#D4A373` |
| 35 | `landing-nutrition` | Nutrição | Cards Grid | `#F4A261` |
| 36 | `landing-barber` | Barbearia | Hero Overlay | `#C0A060` |
| 37 | `landing-hotel` | Hotel / Pousada | Hero Overlay | `#E8D5B7` |
| 38 | `landing-car-wash` | Lava-jato | Cards Grid | `#48CAE4` |
| 39 | `landing-landscape` | Paisagismo | Masonry | `#90BE6D` |
| 40 | `landing-catering` | Buffet | Hero Overlay | `#FFB300` |
| 41 | `landing-coffee` | Cafeteria | Split Hero | `#D4A574` |
| 42 | `landing-fashion` | Moda | Masonry | `#FFD700` |
| 43 | `landing-artist` | Artista Plástico | Masonry | `#E6E6E6` |
| 44 | `landing-tattoo` | Tatuagem | Hero Full | `#FF4444` |
| 45 | `landing-mechanic` | Mecânica | Cards Grid | `#E63946` |
| 46 | `landing-electrical` | Eletricista | Split Hero | `#FFD166` |
| 47 | `landing-plumber` | Encanador | Cards Grid | `#4ECDC4` |
| 48 | `landing-cleaning` | Limpeza | Split Hero | `#2EC4B6` |
| 49 | `landing-security` | Segurança | Split Hero | `#00B4D8` |
| 50 | `landing-driver` | Motorista | Split Hero | `#4CC9F0` |

---

## Publicação

### Vercel

1. Crie uma conta em [vercel.com](https://vercel.com)
2. Conecte seu repositório do GitHub
3. Selecione **Hugo** como Framework Preset
4. Clique em **Deploy**

### Netlify

1. Crie uma conta em [netlify.com](https://netlify.com)
2. Conecte seu repositório
3. Configure o comando de build como `hugo`
4. Diretório de publish: `public`
5. Clique em **Deploy**

### GitHub Pages

No `hugo.toml`, defina:

```toml
baseURL = 'https://seuusuario.github.io/meu-site/'
```

Gere o site:

```bash
hugo
```

Faça o deploy da pasta `public/` para a branch `gh-pages`.

---

## Estrutura do projeto

```
hugo-landing-pack/
├── README.md                    # Este arquivo
├── generate_templates.py        # Script gerador dos templates
└── templates/
    ├── landing-saas/            # Template 1: SaaS
    │   ├── archetypes/
    │   │   └── default.md
    │   ├── layouts/
    │   │   └── _default/
    │   │       ├── baseof.html  # HTML base (head, meta, fonts)
    │   │       └── index.html   # Página principal
    │   ├── static/
    │   │   └── css/
    │   │       └── style.css    # Estilos exclusivos
    │   ├── hugo.toml            # Configuração de exemplo
    │   └── theme.toml           # Metadados do tema Hugo
    ├── landing-portfolio/       # Template 2: Portfólio
    ├── landing-restaurant/      # Template 3: Restaurante
    └── ... (50 templates)
```

Cada template segue a estrutura de um tema Hugo padrão e pode ser usado independentemente.

---

## Licença

MIT — use, modifique e compartilhe à vontade.
