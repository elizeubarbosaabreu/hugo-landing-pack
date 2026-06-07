#!/usr/bin/env python3
"""Generate 50 Hugo landing page templates for the hugo-landing-pack."""

import os
import json

TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "templates")

templates = [
    {
        "id": "landing-saas",
        "name": "Landing SaaS",
        "desc": "Template de alta conversão para SaaS, startups e produtos digitais com seção de features, depoimentos e CTA.",
        "tags": ["saas", "startup", "produto-digital", "conversao"],
        "features": ["features", "depoimentos", "cta", "hero-com-imagem"],
        "color1": "#6C63FF",
        "color2": "#3F3D9E",
        "accent": "#FF6584",
        "font": "Inter",
        "bg_type": "gradient",
        "layout": "split-hero"
    },
    {
        "id": "landing-portfolio",
        "name": "Landing Portfolio",
        "desc": "Portfólio profissional para designers, desenvolvedores e criativos com grid de projetos.",
        "tags": ["portfolio", "designer", "dev", "criativo"],
        "features": ["projetos", "grid", "sobre", "contato"],
        "color1": "#1a1a2e",
        "color2": "#16213e",
        "accent": "#e94560",
        "font": "Poppins",
        "bg_type": "solid",
        "layout": "cards-grid"
    },
    {
        "id": "landing-restaurant",
        "name": "Landing Restaurante",
        "desc": "Template para restaurantes, bares e chefs com cardápio, reservas e contato.",
        "tags": ["restaurante", "comida", "chef", "cardapio"],
        "features": ["cardapio", "reservas", "galeria", "localizacao"],
        "color1": "#2C1810",
        "color2": "#4A2C1A",
        "accent": "#D4A574",
        "font": "Playfair Display",
        "bg_type": "solid",
        "layout": "hero-overlay"
    },
    {
        "id": "landing-app",
        "name": "Landing App",
        "desc": "Página de lançamento para aplicativo mobile com previews, download e avaliações.",
        "tags": ["app", "mobile", "aplicativo", "download"],
        "features": ["screenshots", "download", "avaliacoes", "recursos"],
        "color1": "#0D1117",
        "color2": "#161B22",
        "accent": "#58A6FF",
        "font": "Inter",
        "bg_type": "gradient",
        "layout": "phone-mockup"
    },
    {
        "id": "landing-ebook",
        "name": "Landing E-book",
        "desc": "Página de captura para e-book, lead magnet e material gratuito com formulário de email.",
        "tags": ["ebook", "lead-magnet", "email", "captura"],
        "features": ["formulario", "beneficios", "depoimentos", "cta"],
        "color1": "#0F3460",
        "color2": "#16213E",
        "accent": "#E94560",
        "font": "Inter",
        "bg_type": "gradient",
        "layout": "split-form"
    },
    {
        "id": "landing-event",
        "name": "Landing Evento",
        "desc": "Página para conferências, workshops e eventos com contagem regressiva e programação.",
        "tags": ["evento", "conferencia", "workshop", "agenda"],
        "features": ["contagem", "programacao", "palestrantes", "ingressos"],
        "color1": "#1a1c20",
        "color2": "#2c2f36",
        "accent": "#f9813a",
        "font": "Montserrat",
        "bg_type": "solid",
        "layout": "countdown"
    },
    {
        "id": "landing-fitness",
        "name": "Landing Fitness",
        "desc": "Template para personal trainer, academia e crossfit com planos e resultados.",
        "tags": ["fitness", "academia", "personal", "saude"],
        "features": ["planos", "resultados", "horarios", "contato"],
        "color1": "#0a0a0a",
        "color2": "#1a1a1a",
        "accent": "#FF4500",
        "font": "Oswald",
        "bg_type": "solid",
        "layout": "hero-full"
    },
    {
        "id": "landing-consulting",
        "name": "Landing Consultoria",
        "desc": "Página profissional para consultores com serviços, cases e agendamento.",
        "tags": ["consultoria", "negocios", "profissional", "servicos"],
        "features": ["servicos", "cases", "agendamento", "depoimentos"],
        "color1": "#003d5c",
        "color2": "#005073",
        "accent": "#d1495b",
        "font": "Lato",
        "bg_type": "gradient",
        "layout": "split-hero"
    },
    {
        "id": "landing-course",
        "name": "Landing Curso",
        "desc": "Página de vendas para cursos online, mentorias e programas educacionais.",
        "tags": ["curso", "educacao", "mentoria", "online"],
        "features": ["curriculo", "instrutor", "depoimentos", "matricula"],
        "color1": "#0C0C1D",
        "color2": "#1A1A3E",
        "accent": "#FFD700",
        "font": "Raleway",
        "bg_type": "gradient",
        "layout": "cards-grid"
    },
    {
        "id": "landing-photography",
        "name": "Landing Fotografia",
        "desc": "Portfólio para fotógrafos com galeria em destaque e informações de serviço.",
        "tags": ["fotografia", "portfolio", "galeria", "visual"],
        "features": ["galeria", "servicos", "portfolio", "orcamento"],
        "color1": "#111111",
        "color2": "#1C1C1C",
        "accent": "#C9A96E",
        "font": "Cormorant Garamond",
        "bg_type": "solid",
        "layout": "masonry"
    },
    {
        "id": "landing-realestate",
        "name": "Landing Imobiliária",
        "desc": "Template para imobiliárias e corretores com vitrine de imóveis em destaque.",
        "tags": ["imobiliaria", "corretor", "imoveis", "vendas"],
        "features": ["imoveis", "destaques", "contato", "busca"],
        "color1": "#1B2A4A",
        "color2": "#243B6A",
        "accent": "#FFB347",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "cards-grid"
    },
    {
        "id": "landing-wedding",
        "name": "Landing Casamento",
        "desc": "Página romântica para cerimônias de casamento com cronograma e galeria.",
        "tags": ["casamento", "romantico", "cerimonia", "evento"],
        "features": ["historia", "galeria", "cronograma", "rsvp"],
        "color1": "#2D1B3D",
        "color2": "#4A2D5C",
        "accent": "#E8C4D8",
        "font": "Great Vibes",
        "bg_type": "gradient",
        "layout": "hero-overlay"
    },
    {
        "id": "landing-dentist",
        "name": "Landing Dentista",
        "desc": "Página profissional para dentistas e clínicas odontológicas com serviços e agendamento.",
        "tags": ["dentista", "odontologia", "clinica", "saude"],
        "features": ["servicos", "equipe", "agendamento", "depoimentos"],
        "color1": "#E8F4F8",
        "color2": "#B8E0F0",
        "accent": "#0077B6",
        "font": "Nunito",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-lawyer",
        "name": "Landing Advogado",
        "desc": "Página séria e profissional para advogados e escritórios de advocacia.",
        "tags": ["advogado", "juridico", "escritorio", "direito"],
        "features": ["areas", "equipe", "contato", "artigos"],
        "color1": "#0C1B33",
        "color2": "#1A2D4A",
        "accent": "#C5A55A",
        "font": "Merriweather",
        "bg_type": "solid",
        "layout": "hero-full"
    },
    {
        "id": "landing-music",
        "name": "Landing Músico",
        "desc": "Página para músicos e bandas com discografia, shows e streaming.",
        "tags": ["musica", "banda", "artista", "show"],
        "features": ["discografia", "shows", "streaming", "contato"],
        "color1": "#0D0D0D",
        "color2": "#1A1A1A",
        "accent": "#1DB954",
        "font": "Montserrat",
        "bg_type": "solid",
        "layout": "hero-full"
    },
    {
        "id": "landing-podcast",
        "name": "Landing Podcast",
        "desc": "Template para podcasters com episódios em destaque e links de inscrição.",
        "tags": ["podcast", "audio", "episodios", "streaming"],
        "features": ["episodios", "plataformas", "hosts", "contato"],
        "color1": "#1A1A2E",
        "color2": "#2D2D44",
        "accent": "#E94560",
        "font": "Inter",
        "bg_type": "gradient",
        "layout": "cards-grid"
    },
    {
        "id": "landing-coaching",
        "name": "Landing Coaching",
        "desc": "Página para coaches com sessões, depoimentos e agendamento online.",
        "tags": ["coaching", "desenvolvimento", "pessoal", "sessoes"],
        "features": ["sessoes", "depoimentos", "agendamento", "ebook"],
        "color1": "#2C3E50",
        "color2": "#34495E",
        "accent": "#F39C12",
        "font": "Poppins",
        "bg_type": "gradient",
        "layout": "split-form"
    },
    {
        "id": "landing-nonprofit",
        "name": "Landing ONG",
        "desc": "Template para organizações sem fins lucrativos com causas, doações e voluntariado.",
        "tags": ["ong", "ong", "causa-social", "doacao"],
        "features": ["causa", "impacto", "doacao", "voluntarios"],
        "color1": "#1B4D3E",
        "color2": "#2D6B4F",
        "accent": "#FF6B35",
        "font": "Inter",
        "bg_type": "gradient",
        "layout": "hero-overlay"
    },
    {
        "id": "landing-ecommerce",
        "name": "Landing E-commerce",
        "desc": "Página de lançamento de produto com vitrine, ofertas e chamada para compra.",
        "tags": ["ecommerce", "loja", "produto", "vendas"],
        "features": ["produto", "ofertas", "depoimentos", "garantia"],
        "color1": "#0A1628",
        "color2": "#152238",
        "accent": "#FF4136",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-travel",
        "name": "Landing Viagem",
        "desc": "Template para agências de viagem com destinos, pacotes e depoimentos.",
        "tags": ["viagem", "turismo", "destinos", "pacotes"],
        "features": ["destinos", "pacotes", "galeria", "contato"],
        "color1": "#0B3D5A",
        "color2": "#1A6D8A",
        "accent": "#F4A261",
        "font": "Poppins",
        "bg_type": "gradient",
        "layout": "cards-grid"
    },
    {
        "id": "landing-freelancer",
        "name": "Landing Freelancer",
        "desc": "Página pessoal para freelancers com serviços, portfólio e contato direto.",
        "tags": ["freelancer", "profissional", "servicos", "portfolio"],
        "features": ["servicos", "portfolio", "depoimentos", "orcamento"],
        "color1": "#1a1b26",
        "color2": "#24283b",
        "accent": "#7dcfff",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-construction",
        "name": "Landing Construção",
        "desc": "Página para construtoras e arquitetos com projetos realizados e orçamento.",
        "tags": ["construcao", "arquitetura", "engenharia", "projetos"],
        "features": ["projetos", "servicos", "orcamento", "depoimentos"],
        "color1": "#1C1E21",
        "color2": "#2C3038",
        "accent": "#F7C948",
        "font": "Roboto",
        "bg_type": "solid",
        "layout": "masonry"
    },
    {
        "id": "landing-beauty",
        "name": "Landing Beleza",
        "desc": "Template para salões de beleza e estética com serviços e agendamento.",
        "tags": ["beleza", "estetica", "salao", "cuidados"],
        "features": ["servicos", "galeria", "agendamento", "produtos"],
        "color1": "#1A0A1E",
        "color2": "#2D1535",
        "accent": "#FF69B4",
        "font": "Playfair Display",
        "bg_type": "gradient",
        "layout": "hero-overlay"
    },
    {
        "id": "landing-pet",
        "name": "Landing Pet",
        "desc": "Página para pet shops, veterinários e serviços pet com produtos e agendamento.",
        "tags": ["pet", "veterinario", "animais", "petshop"],
        "features": ["servicos", "produtos", "galeria", "contato"],
        "color1": "#1A3A2A",
        "color2": "#2D5A3E",
        "accent": "#FFB703",
        "font": "Nunito",
        "bg_type": "solid",
        "layout": "cards-grid"
    },
    {
        "id": "landing-tech-startup",
        "name": "Landing Tech Startup",
        "desc": "Template moderno para startups de tecnologia com pitch, métricas e investidores.",
        "tags": ["startup", "tecnologia", "tech", "inovacao"],
        "features": ["pitch", "metricas", "equipe", "investidores"],
        "color1": "#02040A",
        "color2": "#0A0E1A",
        "accent": "#00FF88",
        "font": "Space Grotesk",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-newsletter",
        "name": "Landing Newsletter",
        "desc": "Página de captura para newsletter com arquivo de edições e formulário simples.",
        "tags": ["newsletter", "email", "conteudo", "subscricao"],
        "features": ["formulario", "edicoes", "depoimentos", "beneficios"],
        "color1": "#0F0E17",
        "color2": "#1A1932",
        "accent": "#FF8906",
        "font": "Inter",
        "bg_type": "gradient",
        "layout": "split-form"
    },
    {
        "id": "landing-webinar",
        "name": "Landing Webinar",
        "desc": "Página de inscrição para webinars e lives com contagem regressiva e formulário.",
        "tags": ["webinar", "live", "online", "evento-digital"],
        "features": ["contagem", "formulario", "temas", "palestrante"],
        "color1": "#0A0A23",
        "color2": "#1A1A4E",
        "accent": "#FF6B6B",
        "font": "Poppins",
        "bg_type": "gradient",
        "layout": "countdown"
    },
    {
        "id": "landing-church",
        "name": "Landing Igreja",
        "desc": "Template para igrejas e ministérios com programação, sermões e doações.",
        "tags": ["igreja", "ministerio", "religiao", "comunidade"],
        "features": ["programacao", "sermoes", "eventos", "doacao"],
        "color1": "#1C0E2B",
        "color2": "#2D1B4E",
        "accent": "#D4AF37",
        "font": "Lora",
        "bg_type": "gradient",
        "layout": "hero-full"
    },
    {
        "id": "landing-creator",
        "name": "Landing Criador",
        "desc": "Página para criadores de conteúdo digital com links, produtos e redes sociais.",
        "tags": ["criador", "conteudo", "digital", "influencer"],
        "features": ["links", "produtos", "redes", "sobre"],
        "color1": "#1E1E2E",
        "color2": "#2E2E42",
        "accent": "#CDD6F4",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "cards-grid"
    },
    {
        "id": "landing-agency",
        "name": "Landing Agência",
        "desc": "Template para agências digitais com cases, serviços e proposta comercial.",
        "tags": ["agencia", "marketing", "digital", "publicidade"],
        "features": ["cases", "servicos", "equipe", "contato"],
        "color1": "#0D0D0D",
        "color2": "#1C1C1C",
        "accent": "#FF3366",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-medical",
        "name": "Landing Médico",
        "desc": "Página profissional para médicos com especialidades, convênios e agendamento.",
        "tags": ["medico", "saude", "clinica", "consultorio"],
        "features": ["especialidades", "convenios", "agendamento", "localizacao"],
        "color1": "#E8F4F8",
        "color2": "#D1E8F0",
        "accent": "#028090",
        "font": "Nunito",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-therapist",
        "name": "Landing Terapeuta",
        "desc": "Página para psicólogos e terapeutas com abordagens, sessões e agendamento.",
        "tags": ["terapia", "psicologia", "saude-mental", "bem-estar"],
        "features": ["abordagens", "sessoes", "sobre", "contato"],
        "color1": "#1B3B36",
        "color2": "#2D5A4E",
        "accent": "#E8C4A0",
        "font": "Quicksand",
        "bg_type": "gradient",
        "layout": "hero-overlay"
    },
    {
        "id": "landing-gym",
        "name": "Landing Crossfit",
        "desc": "Template intenso para crossfit e treinamento funcional com planos e resultados.",
        "tags": ["crossfit", "treino", "academia", "fitness"],
        "features": ["planos", "horarios", "resultados", "contato"],
        "color1": "#0B0B0B",
        "color2": "#1C1C1C",
        "accent": "#E63946",
        "font": "Bebas Neue",
        "bg_type": "solid",
        "layout": "hero-full"
    },
    {
        "id": "landing-yoga",
        "name": "Landing Yoga",
        "desc": "Página serena para estúdios de yoga e meditação com aulas e horários.",
        "tags": ["yoga", "meditacao", "bem-estar", "mindfulness"],
        "features": ["aulas", "horarios", "instrutores", "galeria"],
        "color1": "#1A2F2A",
        "color2": "#2D4A3E",
        "accent": "#D4A373",
        "font": "Lora",
        "bg_type": "gradient",
        "layout": "split-hero"
    },
    {
        "id": "landing-nutrition",
        "name": "Landing Nutrição",
        "desc": "Página para nutricionistas com planos alimentares, receitas e agendamento.",
        "tags": ["nutricao", "alimentacao", "saude", "dieta"],
        "features": ["planos", "receitas", "depoimentos", "agendamento"],
        "color1": "#1A3C28",
        "color2": "#2D5A3E",
        "accent": "#F4A261",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "cards-grid"
    },
    {
        "id": "landing-barber",
        "name": "Landing Barbearia",
        "desc": "Template para barbearias com serviços, galeria de cortes e agendamento online.",
        "tags": ["barbearia", "barbeiro", "cabelo", "estilo"],
        "features": ["servicos", "galeria", "agendamento", "localizacao"],
        "color1": "#1C110A",
        "color2": "#2D1A0E",
        "accent": "#C0A060",
        "font": "Oswald",
        "bg_type": "solid",
        "layout": "hero-overlay"
    },
    {
        "id": "landing-hotel",
        "name": "Landing Hotel",
        "desc": "Página para hotéis e pousadas com quartos, galeria e reservas.",
        "tags": ["hotel", "pousada", "hospedagem", "turismo"],
        "features": ["quartos", "galeria", "reservas", "localizacao"],
        "color1": "#0B2B36",
        "color2": "#1A4A5A",
        "accent": "#E8D5B7",
        "font": "Playfair Display",
        "bg_type": "gradient",
        "layout": "hero-overlay"
    },
    {
        "id": "landing-car-wash",
        "name": "Landing Lava-jato",
        "desc": "Template para lava-jato e serviços automotivos com pacotes e agendamento.",
        "tags": ["automotivo", "lava-jato", "carro", "servicos"],
        "features": ["pacotes", "servicos", "galeria", "agendamento"],
        "color1": "#0D1B2A",
        "color2": "#1B2D42",
        "accent": "#48CAE4",
        "font": "Roboto",
        "bg_type": "solid",
        "layout": "cards-grid"
    },
    {
        "id": "landing-landscape",
        "name": "Landing Paisagismo",
        "desc": "Página para paisagistas e jardineiros com portfólio de projetos e orçamento.",
        "tags": ["paisagismo", "jardinagem", "jardim", "natureza"],
        "features": ["projetos", "servicos", "galeria", "orcamento"],
        "color1": "#1B3A2D",
        "color2": "#2D5A3E",
        "accent": "#90BE6D",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "masonry"
    },
    {
        "id": "landing-catering",
        "name": "Landing Buffet",
        "desc": "Template para serviços de buffet e catering com cardápios e contratação.",
        "tags": ["buffet", "catering", "eventos", "gastronomia"],
        "features": ["cardapios", "eventos", "galeria", "orcamento"],
        "color1": "#2C1810",
        "color2": "#3E2723",
        "accent": "#FFB300",
        "font": "Playfair Display",
        "bg_type": "gradient",
        "layout": "hero-overlay"
    },
    {
        "id": "landing-coffee",
        "name": "Landing Cafeteria",
        "desc": "Página acolhedora para cafeterias com cardápio, ambiente e localização.",
        "tags": ["cafe", "cafeteria", "coffee", "gastronomia"],
        "features": ["cardapio", "ambiente", "eventos", "localizacao"],
        "color1": "#2D1B14",
        "color2": "#3E2723",
        "accent": "#D4A574",
        "font": "Cormorant Garamond",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-fashion",
        "name": "Landing Moda",
        "desc": "Template para marcas de moda e brechós com coleções e lookbook.",
        "tags": ["moda", "fashion", "roupas", "estilo"],
        "features": ["colecoes", "lookbook", "lancamentos", "contato"],
        "color1": "#0D0D0D",
        "color2": "#1A1A1A",
        "accent": "#FFD700",
        "font": "Bodoni Moda",
        "bg_type": "solid",
        "layout": "masonry"
    },
    {
        "id": "landing-artist",
        "name": "Landing Artista",
        "desc": "Página para artistas plásticos com galeria de obras e exposições.",
        "tags": ["arte", "artista", "galeria", "exposicao"],
        "features": ["obras", "exposicoes", "sobre", "contato"],
        "color1": "#1A1A1A",
        "color2": "#2A2A2A",
        "accent": "#E6E6E6",
        "font": "Cormorant Garamond",
        "bg_type": "solid",
        "layout": "masonry"
    },
    {
        "id": "landing-tattoo",
        "name": "Landing Tatuagem",
        "desc": "Template para estúdios de tatuagem com portfólio, artistas e agendamento.",
        "tags": ["tatuagem", "tattoo", "estudio", "arte"],
        "features": ["portfolio", "artistas", "servicos", "agendamento"],
        "color1": "#0A0A0A",
        "color2": "#141414",
        "accent": "#FF4444",
        "font": "Bebas Neue",
        "bg_type": "solid",
        "layout": "hero-full"
    },
    {
        "id": "landing-mechanic",
        "name": "Landing Mecânica",
        "desc": "Página para oficinas mecânicas com serviços, diagnóstico e agendamento.",
        "tags": ["mecanica", "oficina", "automotivo", "reparos"],
        "features": ["servicos", "diagnostico", "depoimentos", "agendamento"],
        "color1": "#1A1A1A",
        "color2": "#2D2D2D",
        "accent": "#E63946",
        "font": "Roboto",
        "bg_type": "solid",
        "layout": "cards-grid"
    },
    {
        "id": "landing-electrical",
        "name": "Landing Eletricista",
        "desc": "Template para eletricistas e serviços elétricos com serviços e orçamento.",
        "tags": ["eletricista", "eletrica", "servicos", "reparos"],
        "features": ["servicos", "orcamento", "depoimentos", "contato"],
        "color1": "#0D1B2A",
        "color2": "#1B2D42",
        "accent": "#FFD166",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-plumber",
        "name": "Landing Encanador",
        "desc": "Página para encanadores e serviços hidráulicos com soluções e orçamento.",
        "tags": ["encanador", "hidraulica", "servicos", "reparos"],
        "features": ["servicos", "solucoes", "depoimentos", "contato"],
        "color1": "#0A1628",
        "color2": "#152238",
        "accent": "#4ECDC4",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "cards-grid"
    },
    {
        "id": "landing-cleaning",
        "name": "Landing Limpeza",
        "desc": "Template para empresas de limpeza e dedetizadora com serviços e orçamento.",
        "tags": ["limpeza", "dedetizadora", "servicos", "higienizacao"],
        "features": ["servicos", "pacotes", "depoimentos", "orcamento"],
        "color1": "#0D2137",
        "color2": "#1A3552",
        "accent": "#2EC4B6",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-security",
        "name": "Landing Segurança",
        "desc": "Página para empresas de segurança patrimonial com serviços e monitoramento.",
        "tags": ["seguranca", "vigilancia", "monitoramento", "protecao"],
        "features": ["servicos", "monitoramento", "clientes", "orcamento"],
        "color1": "#0A0F1A",
        "color2": "#141C2A",
        "accent": "#00B4D8",
        "font": "Inter",
        "bg_type": "solid",
        "layout": "split-hero"
    },
    {
        "id": "landing-driver",
        "name": "Landing Motorista",
        "desc": "Template para motoristas de aplicativo e transporte com serviços e agendamento.",
        "tags": ["motorista", "transporte", "viagem", "servicos"],
        "features": ["servicos", "veiculos", "depoimentos", "contato"],
        "color1": "#1A1A2E",
        "color2": "#2D2D44",
        "accent": "#4CC9F0",
        "font": "Poppins",
        "bg_type": "gradient",
        "layout": "split-hero"
    },
]


def make_id(name):
    return name.lower().replace(" ", "-").replace("ç", "c").replace("ã", "a").replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u").replace("ê", "e").replace("ô", "o").replace("â", "a")


def generate_baseof(t):
    font = t["font"]
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{{{{ if .IsHome }}}}{{{{ .Site.Title }}}}{{{{ else }}}}{{{{ .Title }}}} | {{{{ .Site.Title }}}}{{{{ end }}}}</title>
  <meta name="description" content="{{{{ .Params.description | default .Site.Params.description }}}}">
  <link rel="stylesheet" href="/css/style.css">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family={font.replace(' ', '+')}:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
</head>
<body>
  {{{{ block "main" . }}}}{{{{ end }}}}
</body>
</html>'''


def generate_css(t):
    c1 = t["color1"]
    c2 = t["color2"]
    ac = t["accent"]
    font = t["font"]
    layout = t["layout"]

    base_styles = f'''/* Reset */
*, *::before, *::after {{ margin: 0; padding: 0; box-sizing: border-box; }}

html {{ scroll-behavior: smooth; }}

body {{
  font-family: '{font}', sans-serif;
  color: #ffffff;
  line-height: 1.6;
}}

/* Layout patterns */
.container {{
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
}}

/* Hero section */
.hero {{
  min-height: 100vh;
  display: flex;
  align-items: center;
  position: relative;
  overflow: hidden;
}}

/* CTA Button */
.btn {{
  display: inline-block;
  padding: 16px 40px;
  border-radius: 50px;
  background: {ac};
  color: #fff;
  text-decoration: none;
  font-weight: 600;
  font-size: 1.1rem;
  transition: transform 0.3s, box-shadow 0.3s;
  border: none;
  cursor: pointer;
}}

.btn:hover {{
  transform: translateY(-2px);
  box-shadow: 0 10px 30px {ac}44;
}}

/* Sections */
.section {{
  padding: 100px 0;
}}

.section-title {{
  font-size: 2.5rem;
  margin-bottom: 16px;
  text-align: center;
}}

.section-subtitle {{
  font-size: 1.1rem;
  color: #aaa;
  text-align: center;
  max-width: 600px;
  margin: 0 auto 60px;
}}

/* Cards grid */
.cards-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}}

.card {{
  background: rgba(255,255,255,0.05);
  border-radius: 16px;
  padding: 32px;
  transition: transform 0.3s, background 0.3s;
}}

.card:hover {{
  transform: translateY(-5px);
  background: rgba(255,255,255,0.08);
}}

.card-icon {{
  font-size: 2rem;
  color: {ac};
  margin-bottom: 16px;
}}

.card h3 {{
  font-size: 1.3rem;
  margin-bottom: 12px;
}}

.card p {{
  color: #aaa;
  font-size: 0.95rem;
}}

/* Testimonial */
.testimonial-card {{
  background: rgba(255,255,255,0.05);
  border-radius: 16px;
  padding: 32px;
  text-align: center;
  max-width: 600px;
  margin: 0 auto;
}}

.testimonial-text {{
  font-style: italic;
  font-size: 1.1rem;
  margin-bottom: 16px;
}}

.testimonial-author {{
  font-weight: 600;
  color: {ac};
}}

/* Footer */
.footer {{
  text-align: center;
  padding: 40px 0;
  color: #666;
  font-size: 0.9rem;
}}

/* Navigation */
.nav {{
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  padding: 20px 0;
  z-index: 1000;
  background: rgba({','.join(str(int(c1[i:i+2],16)) for i in (1,3,5))},0.9);
  backdrop-filter: blur(10px);
}}

.nav .container {{
  display: flex;
  justify-content: space-between;
  align-items: center;
}}

.nav-logo {{
  font-weight: 700;
  font-size: 1.5rem;
  color: #fff;
  text-decoration: none;
}}

.nav-links a {{
  color: #ccc;
  text-decoration: none;
  margin-left: 32px;
  font-size: 0.95rem;
  transition: color 0.3s;
}}

.nav-links a:hover {{ color: {ac}; }}'''

    layout_styles = {
        "split-hero": f'''
/* Split Hero Layout */
.split-hero {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 60px;
  align-items: center;
  min-height: 100vh;
  padding: 120px 0 80px;
}}

.hero-content h1 {{
  font-size: 3.5rem;
  line-height: 1.2;
  margin-bottom: 24px;
}}

.hero-content p {{
  font-size: 1.2rem;
  color: #ccc;
  margin-bottom: 40px;
  line-height: 1.8;
}}

.hero-image {{
  text-align: center;
}}

.hero-image img {{
  max-width: 100%;
  border-radius: 20px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.3);
}}

@media (max-width: 768px) {{
  .split-hero {{ grid-template-columns: 1fr; padding: 100px 0 40px; }}
  .hero-content h1 {{ font-size: 2.2rem; }}
  .hero-image {{ order: -1; }}
  .hero-image img {{ max-height: 300px; }}
}}''',
        "cards-grid": f'''
/* Hero Cards Grid */
.hero-cards {{
  padding: 120px 0 80px;
  text-align: center;
}}

.hero-cards h1 {{
  font-size: 3.5rem;
  margin-bottom: 16px;
}}

.hero-cards p {{
  font-size: 1.2rem;
  color: #aaa;
  max-width: 700px;
  margin: 0 auto 60px;
}}

.benefits-list {{
  list-style: none;
  margin: 40px 0;
}}

.benefits-list li {{
  padding: 12px 0;
  font-size: 1.1rem;
}}

.benefits-list li i {{
  color: {ac};
  margin-right: 12px;
}}

@media (max-width: 768px) {{
  .hero-cards h1 {{ font-size: 2.2rem; }}
  .cards-grid {{ grid-template-columns: 1fr; }}
}}''',
        "hero-overlay": f'''
/* Hero Overlay Layout */
.hero-overlay {{
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  position: relative;
}}

.hero-overlay::before {{
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: linear-gradient(135deg, {c1}dd, {c2}dd);
}}

.hero-overlay-content {{
  position: relative;
  z-index: 1;
  max-width: 800px;
  padding: 0 24px;
}}

.hero-overlay-content h1 {{
  font-size: 4rem;
  margin-bottom: 20px;
  line-height: 1.2;
}}

.hero-overlay-content p {{
  font-size: 1.3rem;
  color: #ddd;
  margin-bottom: 40px;
}}

@media (max-width: 768px) {{
  .hero-overlay-content h1 {{ font-size: 2.5rem; }}
}}''',
        "phone-mockup": f'''
/* Phone Mockup Layout */
.phone-layout {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 60px;
  align-items: center;
  min-height: 100vh;
  padding: 120px 0 80px;
}}

.phone-content h1 {{
  font-size: 3.5rem;
  line-height: 1.2;
  margin-bottom: 24px;
}}

.phone-content p {{
  font-size: 1.2rem;
  color: #ccc;
  margin-bottom: 40px;
}}

.badge-group {{
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}}

.badge-group img {{
  height: 50px;
}}

.phone-mockup {{
  position: relative;
  text-align: center;
}}

.phone-frame {{
  width: 280px;
  height: 560px;
  background: #111;
  border-radius: 36px;
  border: 3px solid #333;
  margin: 0 auto;
  padding: 16px;
  box-shadow: 0 30px 80px rgba(0,0,0,0.5);
}}

.phone-screen {{
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, {c1}, {c2});
  border-radius: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 4rem;
  color: {ac};
}}

@media (max-width: 768px) {{
  .phone-layout {{ grid-template-columns: 1fr; padding: 100px 0 40px; }}
  .phone-content h1 {{ font-size: 2.2rem; }}
  .phone-mockup {{ order: -1; }}
}}''',
        "split-form": f'''
/* Split Form Layout */
.split-form {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 60px;
  align-items: center;
  min-height: 100vh;
  padding: 120px 0 80px;
}}

.form-content h1 {{
  font-size: 3rem;
  margin-bottom: 16px;
}}

.form-content p {{
  font-size: 1.15rem;
  color: #ccc;
  margin-bottom: 24px;
  line-height: 1.8;
}}

.benefit-item {{
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
  font-size: 1.05rem;
}}

.benefit-item i {{
  color: {ac};
  font-size: 1.2rem;
}}

.form-card {{
  background: rgba(255,255,255,0.05);
  border-radius: 20px;
  padding: 48px;
  backdrop-filter: blur(10px);
}}

.form-card h3 {{
  font-size: 1.5rem;
  margin-bottom: 8px;
}}

.form-card p {{
  color: #aaa;
  margin-bottom: 32px;
}}

.form-group {{
  margin-bottom: 20px;
}}

.form-group input {{
  width: 100%;
  padding: 16px;
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 12px;
  background: rgba(255,255,255,0.05);
  color: #fff;
  font-size: 1rem;
  font-family: '{font}', sans-serif;
}}

.form-group input:focus {{
  outline: none;
  border-color: {ac};
}}

.form-card .btn {{
  width: 100%;
  text-align: center;
  font-size: 1.1rem;
}}

@media (max-width: 768px) {{
  .split-form {{ grid-template-columns: 1fr; padding: 100px 0 40px; }}
  .form-content h1 {{ font-size: 2.2rem; }}
  .form-card {{ padding: 32px; }}
}}''',
        "countdown": f'''
/* Countdown Layout */
.countdown-hero {{
  min-height: 100vh;
  display: flex;
  align-items: center;
  text-align: center;
  padding: 120px 0;
}}

.countdown-hero h1 {{
  font-size: 3.5rem;
  margin-bottom: 16px;
}}

.countdown-hero p {{
  font-size: 1.2rem;
  color: #ccc;
  max-width: 600px;
  margin: 0 auto 60px;
}}

.countdown-grid {{
  display: flex;
  justify-content: center;
  gap: 32px;
  margin-bottom: 60px;
}}

.countdown-item {{
  text-align: center;
}}

.countdown-number {{
  font-size: 4rem;
  font-weight: 700;
  color: {ac};
  line-height: 1;
}}

.countdown-label {{
  font-size: 0.9rem;
  color: #888;
  text-transform: uppercase;
  letter-spacing: 2px;
  margin-top: 8px;
}}

.event-details {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 24px;
  margin-top: 80px;
}}

.event-detail-item {{
  padding: 24px;
  background: rgba(255,255,255,0.05);
  border-radius: 12px;
}}

.event-detail-item i {{
  font-size: 2rem;
  color: {ac};
  margin-bottom: 12px;
}}

@media (max-width: 768px) {{
  .countdown-hero h1 {{ font-size: 2.2rem; }}
  .countdown-grid {{ gap: 16px; }}
  .countdown-number {{ font-size: 2.5rem; }}
}}''',
        "hero-full": f'''
/* Hero Full Layout */
.hero-full {{
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 120px 24px;
  position: relative;
}}

.hero-full-content {{
  max-width: 800px;
}}

.hero-full-content h1 {{
  font-size: 4rem;
  margin-bottom: 20px;
  line-height: 1.2;
}}

.hero-full-content p {{
  font-size: 1.3rem;
  color: #ccc;
  margin-bottom: 40px;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}}

.stats-row {{
  display: flex;
  justify-content: center;
  gap: 60px;
  margin: 60px 0;
}}

.stat-item {{
  text-align: center;
}}

.stat-number {{
  font-size: 2.5rem;
  font-weight: 700;
  color: {ac};
}}

.stat-label {{
  font-size: 0.95rem;
  color: #888;
}}

@media (max-width: 768px) {{
  .hero-full-content h1 {{ font-size: 2.5rem; }}
  .stats-row {{ gap: 30px; flex-wrap: wrap; }}
}}''',
        "masonry": f'''
/* Masonry Layout */
.masonry-hero {{
  padding: 120px 0 60px;
  text-align: center;
}}

.masonry-hero h1 {{
  font-size: 3rem;
  margin-bottom: 16px;
}}

.masonry-hero p {{
  font-size: 1.15rem;
  color: #aaa;
  max-width: 600px;
  margin: 0 auto 60px;
}}

.masonry-grid {{
  columns: 3;
  column-gap: 24px;
}}

.masonry-item {{
  break-inside: avoid;
  margin-bottom: 24px;
  border-radius: 16px;
  overflow: hidden;
  position: relative;
  background: rgba(255,255,255,0.05);
}}

.masonry-item.portrait {{
  background: linear-gradient(135deg, {c1}, {c2});
}}

.masonry-item.square {{
  aspect-ratio: 1;
  background: linear-gradient(135deg, {c2}, {c1});
}}

.masonry-item.wide {{
  padding: 60px 32px;
  background: rgba(255,255,255,0.03);
}}

.masonry-item i {{
  font-size: 3rem;
  color: {ac};
  margin-bottom: 16px;
}}

.masonry-item h3 {{
  font-size: 1.3rem;
  margin-bottom: 8px;
}}

.masonry-item p {{
  color: #aaa;
  font-size: 0.9rem;
}}

@media (max-width: 768px) {{
  .masonry-grid {{ columns: 2; }}
}}

@media (max-width: 480px) {{
  .masonry-grid {{ columns: 1; }}
}}'''
    }

    bg_styles = {
        "gradient": f'''
body {{
  background: linear-gradient(135deg, {c1}, {c2});
  min-height: 100vh;
}}''',
        "solid": f'''
body {{
  background: {c1};
  min-height: 100vh;
}}'''
    }

    return bg_styles[t["bg_type"]] + "\n" + base_styles + "\n" + layout_styles.get(layout, "")


def generate_index(t):
    tid = t["id"]
    name = t["name"]
    desc = t["desc"]
    layout = t["layout"]

    params_init = f"""[params]
  author = 'Seu Nome'
  description = '{desc}'
  phone = '(11) 99999-8888'
  email = 'contato@seudominio.com'
  address = 'São Paulo, SP'
"""

    if layout == "split-hero":
        return f"""{{{{ define "main" }}}}
<section class="nav">
  <div class="container">
    <a href="/" class="nav-logo">{{{{ .Site.Title }}}}</a>
    <div class="nav-links">
      <a href="#servicos">Serviços</a>
      <a href="#depoimentos">Depoimentos</a>
      <a href="#contato">Contato</a>
    </div>
  </div>
</section>

<section class="split-hero container">
  <div class="hero-content">
    <h1>{{{{ .Site.Params.heroTitle | default "Sua solução começa aqui" }}}}</h1>
    <p>{{{{ .Site.Params.heroSubtitle | default "{desc}" }}}}</p>
    <a href="#contato" class="btn">Solicitar Orçamento</a>
  </div>
  <div class="hero-image">
    <div style="width:100%;max-width:500px;margin:0 auto;aspect-ratio:4/3;background:linear-gradient(135deg, {t['color1']}, {t['color2']});border-radius:20px;display:flex;align-items:center;justify-content:center;font-size:6rem;color:{t['accent']};">
      <i class="fas fa-rocket"></i>
    </div>
  </div>
</section>

<section id="servicos" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container">
    <h2 class="section-title">Nossos Serviços</h2>
    <p class="section-subtitle">Soluções completas para você alcançar seus objetivos</p>
    <div class="cards-grid">
      {{{{ range .Site.Params.services | default (slice (dict "icon" "fas fa-star" "title" "Qualidade" "text" "Serviço com excelência e padrão de qualidade internacional.") (dict "icon" "fas fa-clock" "title" "Agilidade" "text" "Entregas rápidas sem comprometer a qualidade.") (dict "icon" "fas fa-headset" "title" "Suporte" "text" "Suporte dedicado 24 horas por dia, 7 dias por semana.")) }}}}
      <div class="card">
        <div class="card-icon"><i class="{{{{ .icon }}}}"></i></div>
        <h3>{{{{ .title }}}}</h3>
        <p>{{{{ .text }}}}</p>
      </div>
      {{{{ end }}}}
    </div>
  </div>
</section>

<section id="depoimentos" class="section">
  <div class="container">
    <h2 class="section-title">O que nossos clientes dizem</h2>
    <p class="section-subtitle">A satisfação dos nossos clientes é nossa maior conquista</p>
    <div class="cards-grid">
      {{{{ range .Site.Params.testimonials | default (slice (dict "name" "Maria Silva" "text" "Excelente serviço! Superou todas as minhas expectativas. Recomendo de olhos fechados.") (dict "name" "João Santos" "text" "Resultado incrível. Profissionais muito competentes e atendimento nota 10.") (dict "name" "Ana Oliveira" "text" "Melhor custo-benefício do mercado. Estou muito satisfeita com o resultado.")) }}}}
      <div class="testimonial-card">
        <p class="testimonial-text">"{{{{ .text }}}}"</p>
        <p class="testimonial-author">— {{{{ .name }}}}</p>
      </div>
      {{{{ end }}}}
    </div>
  </div>
</section>

<section id="contato" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container">
    <h2 class="section-title">Entre em Contato</h2>
    <p class="section-subtitle">Solicite seu orçamento sem compromisso</p>
    <div style="text-align:center;">
      <a href="https://wa.me/5511999998888" class="btn" style="font-size:1.2rem;padding:20px 50px;">
        <i class="fab fa-whatsapp"></i> Fale Conosco
      </a>
      <p style="margin-top:24px;color:#888;">
        <i class="fas fa-envelope"></i> {{{{ .Site.Params.email }}}}<br>
        <i class="fas fa-phone"></i> {{{{ .Site.Params.phone }}}}
      </p>
    </div>
  </div>
</section>

<footer class="footer">
  <div class="container">
    <p>&copy; {{{{ now.Format "2006" }}}} {{{{ .Site.Title }}}} — Todos os direitos reservados.</p>
  </div>
</footer>
{{{{ end }}}}"""
    elif layout == "cards-grid":
        return f"""{{{{ define "main" }}}}
<section class="nav">
  <div class="container">
    <a href="/" class="nav-logo">{{{{ .Site.Title }}}}</a>
    <div class="nav-links">
      <a href="#servicos">Serviços</a>
      <a href="#depoimentos">Depoimentos</a>
      <a href="#contato">Contato</a>
    </div>
  </div>
</section>

<section class="hero-cards container">
  <h1>{{{{ .Site.Params.heroTitle | default "Transforme seus resultados" }}}}</h1>
  <p>{desc}</p>
  <a href="#servicos" class="btn">Saiba Mais</a>
</section>

<section id="servicos" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container">
    <h2 class="section-title">Nossos Serviços</h2>
    <p class="section-subtitle">Soluções completas para você alcançar seus objetivos</p>
    <div class="cards-grid">
      {{{{ range .Site.Params.services | default (slice (dict "icon" "fas fa-star" "title" "Qualidade" "text" "Serviço com excelência e padrão de qualidade internacional.") (dict "icon" "fas fa-clock" "title" "Agilidade" "text" "Entregas rápidas sem comprometer a qualidade.") (dict "icon" "fas fa-headset" "title" "Suporte" "text" "Suporte dedicado 24 horas por dia, 7 dias por semana.")) }}}}
      <div class="card">
        <div class="card-icon"><i class="{{{{ .icon }}}}"></i></div>
        <h3>{{{{ .title }}}}</h3>
        <p>{{{{ .text }}}}</p>
      </div>
      {{{{ end }}}}
    </div>
  </div>
</section>

<section id="depoimentos" class="section">
  <div class="container">
    <h2 class="section-title">O que nossos clientes dizem</h2>
    <p class="section-subtitle">A satisfação dos nossos clientes é nossa maior conquista</p>
    <div class="cards-grid">
      {{{{ range .Site.Params.testimonials | default (slice (dict "name" "Maria Silva" "text" "Excelente serviço! Superou todas as minhas expectativas. Recomendo de olhos fechados.") (dict "name" "João Santos" "text" "Resultado incrível. Profissionais muito competentes e atendimento nota 10.") (dict "name" "Ana Oliveira" "text" "Melhor custo-benefício do mercado. Estou muito satisfeita com o resultado.")) }}}}
      <div class="testimonial-card">
        <p class="testimonial-text">"{{{{ .text }}}}"</p>
        <p class="testimonial-author">— {{{{ .name }}}}</p>
      </div>
      {{{{ end }}}}
    </div>
  </div>
</section>

<section id="contato" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container">
    <h2 class="section-title">Entre em Contato</h2>
    <p class="section-subtitle">Solicite seu orçamento sem compromisso</p>
    <div style="text-align:center;">
      <a href="https://wa.me/5511999998888" class="btn" style="font-size:1.2rem;padding:20px 50px;">
        <i class="fab fa-whatsapp"></i> Fale Conosco
      </a>
      <p style="margin-top:24px;color:#888;">
        <i class="fas fa-envelope"></i> {{{{ .Site.Params.email }}}}<br>
        <i class="fas fa-phone"></i> {{{{ .Site.Params.phone }}}}
      </p>
    </div>
  </div>
</section>

<footer class="footer">
  <div class="container">
    <p>&copy; {{{{ now.Format "2006" }}}} {{{{ .Site.Title }}}} — Todos os direitos reservados.</p>
  </div>
</footer>
{{{{ end }}}}"""
    elif layout == "hero-overlay":
        return f"""{{{{ define "main" }}}}
<section class="nav">
  <div class="container">
    <a href="/" class="nav-logo">{{{{ .Site.Title }}}}</a>
    <div class="nav-links">
      <a href="#sobre">Sobre</a>
      <a href="#servicos">Serviços</a>
      <a href="#contato">Contato</a>
    </div>
  </div>
</section>

<section class="hero-overlay">
  <div class="hero-overlay-content">
    <h1>{{{{ .Site.Params.heroTitle | default "Bem-vindo(a)" }}}}</h1>
    <p>{desc}</p>
    <a href="#servicos" class="btn">Conheça Nossos Serviços</a>
  </div>
</section>

<section id="servicos" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container">
    <h2 class="section-title">Nossos Serviços</h2>
    <p class="section-subtitle">Soluções completas para você alcançar seus objetivos</p>
    <div class="cards-grid">
      {{{{ range .Site.Params.services | default (slice (dict "icon" "fas fa-star" "title" "Qualidade" "text" "Serviço com excelência e padrão de qualidade internacional.") (dict "icon" "fas fa-clock" "title" "Agilidade" "text" "Entregas rápidas sem comprometer a qualidade.") (dict "icon" "fas fa-headset" "title" "Suporte" "text" "Suporte dedicado 24 horas por dia, 7 dias por semana.")) }}}}
      <div class="card">
        <div class="card-icon"><i class="{{{{ .icon }}}}"></i></div>
        <h3>{{{{ .title }}}}</h3>
        <p>{{{{ .text }}}}</p>
      </div>
      {{{{ end }}}}
    </div>
  </div>
</section>

<section id="contato" class="section">
  <div class="container">
    <h2 class="section-title">Entre em Contato</h2>
    <p class="section-subtitle">Solicite seu orçamento sem compromisso</p>
    <div style="text-align:center;">
      <a href="https://wa.me/5511999998888" class="btn" style="font-size:1.2rem;padding:20px 50px;">
        <i class="fab fa-whatsapp"></i> Fale Conosco
      </a>
    </div>
  </div>
</section>

<footer class="footer">
  <p>&copy; {{{{ now.Format "2006" }}}} {{{{ .Site.Title }}}} — Todos os direitos reservados.</p>
</footer>
{{{{ end }}}}"""
    elif layout == "phone-mockup":
        return f"""{{{{ define "main" }}}}
<section class="nav">
  <div class="container">
    <a href="/" class="nav-logo">{{{{ .Site.Title }}}}</a>
    <div class="nav-links">
      <a href="#recursos">Recursos</a>
      <a href="#contato">Contato</a>
    </div>
  </div>
</section>

<section class="phone-layout container">
  <div class="phone-content">
    <h1>{{{{ .Site.Params.heroTitle | default "O app que você precisa" }}}}</h1>
    <p>{desc}</p>
    <div class="badge-group">
      <a href="#" class="btn"><i class="fab fa-apple"></i> App Store</a>
      <a href="#" class="btn" style="background:rgba(255,255,255,0.1);"><i class="fab fa-google-play"></i> Google Play</a>
    </div>
  </div>
  <div class="phone-mockup">
    <div class="phone-frame">
      <div class="phone-screen">
        <i class="fas fa-mobile-alt"></i>
      </div>
    </div>
  </div>
</section>

<section id="recursos" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container">
    <h2 class="section-title">Recursos</h2>
    <p class="section-subtitle">Tudo que você precisa em um só lugar</p>
    <div class="cards-grid">
      {{{{ range .Site.Params.features | default (slice (dict "icon" "fas fa-bolt" "title" "Rápido" "text" "Performance excepcional.") (dict "icon" "fas fa-shield-alt" "title" "Seguro" "text" "Proteção de dados.") (dict "icon" "fas fa-sync" "title" "Sincronizado" "text" "Sincronização em tempo real.")) }}}}
      <div class="card">
        <div class="card-icon"><i class="{{{{ .icon }}}}"></i></div>
        <h3>{{{{ .title }}}}</h3>
        <p>{{{{ .text }}}}</p>
      </div>
      {{{{ end }}}}
    </div>
  </div>
</section>

<section id="contato" class="section">
  <div class="container">
    <h2 class="section-title">Entre em Contato</h2>
    <div style="text-align:center;">
      <p style="color:#aaa;margin-bottom:32px;">Tem dúvidas? Fale conosco!</p>
      <a href="https://wa.me/5511999998888" class="btn"><i class="fab fa-whatsapp"></i> Fale Conosco</a>
    </div>
  </div>
</section>

<footer class="footer">
  <p>&copy; {{{{ now.Format "2006" }}}} {{{{ .Site.Title }}}}</p>
</footer>
{{{{ end }}}}"""
    elif layout == "split-form":
        return f"""{{{{ define "main" }}}}
<section class="nav">
  <div class="container">
    <a href="/" class="nav-logo">{{{{ .Site.Title }}}}</a>
    <div class="nav-links">
      <a href="#beneficios">Benefícios</a>
      <a href="#inscreva">Inscreva-se</a>
    </div>
  </div>
</section>

<section class="split-form container">
  <div class="form-content">
    <h1>{{{{ .Site.Params.heroTitle | default "Material Exclusivo" }}}}</h1>
    <p>{desc}</p>
    <div>
      <div class="benefit-item"><i class="fas fa-check-circle"></i> Acesso vitalício ao conteúdo</div>
      <div class="benefit-item"><i class="fas fa-check-circle"></i> Atualizações gratuitas</div>
      <div class="benefit-item"><i class="fas fa-check-circle"></i> Suporte exclusivo</div>
    </div>
  </div>
  <div class="form-card">
    <h3>Receba agora</h3>
    <p>Preencha o formulário para receber o material gratuito</p>
    <form>
      <div class="form-group">
        <input type="text" placeholder="Seu nome" required>
      </div>
      <div class="form-group">
        <input type="email" placeholder="Seu melhor email" required>
      </div>
      <button type="submit" class="btn">Quero Receber</button>
    </form>
  </div>
</section>

<section id="beneficios" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container">
    <h2 class="section-title">Benefícios</h2>
    <p class="section-subtitle">Por que escolher nosso material</p>
    <div class="cards-grid">
      {{{{ range .Site.Params.benefits | default (slice (dict "icon" "fas fa-gem" "title" "Conteúdo Premium" "text" "Material cuidadosamente elaborado por especialistas.") (dict "icon" "fas fa-download" "title" "Download Imediato" "text" "Receba na hora após a confirmação.") (dict "icon" "fas fa-star" "title" "Resultados Comprovados" "text" "Milhares de pessoas já transformaram seus resultados.")) }}}}
      <div class="card">
        <div class="card-icon"><i class="{{{{ .icon }}}}"></i></div>
        <h3>{{{{ .title }}}}</h3>
        <p>{{{{ .text }}}}</p>
      </div>
      {{{{ end }}}}
    </div>
  </div>
</section>

<footer class="footer">
  <p>&copy; {{{{ now.Format "2006" }}}} {{{{ .Site.Title }}}} — Todos os direitos reservados.</p>
</footer>
{{{{ end }}}}"""
    elif layout == "countdown":
        return f"""{{{{ define "main" }}}}
<section class="nav">
  <div class="container">
    <a href="/" class="nav-logo">{{{{ .Site.Title }}}}</a>
    <div class="nav-links">
      <a href="#programacao">Programação</a>
      <a href="#inscricao">Inscrição</a>
    </div>
  </div>
</section>

<section class="countdown-hero container">
  <div style="width:100%;">
    <h1>{{{{ .Site.Params.heroTitle | default "Grande Evento" }}}}</h1>
    <p>{desc}</p>
    <div class="countdown-grid">
      <div class="countdown-item">
        <div class="countdown-number">15</div>
        <div class="countdown-label">Dias</div>
      </div>
      <div class="countdown-item">
        <div class="countdown-number">08</div>
        <div class="countdown-label">Horas</div>
      </div>
      <div class="countdown-item">
        <div class="countdown-number">32</div>
        <div class="countdown-label">Minutos</div>
      </div>
    </div>
    <a href="#inscricao" class="btn">Garanta Sua Vaga</a>
    <div class="event-details">
      <div class="event-detail-item">
        <i class="fas fa-calendar"></i>
        <h3>Data</h3>
        <p>15 de Dezembro de 2025</p>
      </div>
      <div class="event-detail-item">
        <i class="fas fa-map-marker-alt"></i>
        <h3>Local</h3>
        <p>Auditório Principal</p>
      </div>
      <div class="event-detail-item">
        <i class="fas fa-users"></i>
        <h3>Vagas</h3>
        <p>200 lugares</p>
      </div>
    </div>
  </div>
</section>

<section id="programacao" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container">
    <h2 class="section-title">Programação</h2>
    <p class="section-subtitle">Confira a grade do evento</p>
    <div class="cards-grid">
      {{{{ range .Site.Params.schedule | default (slice (dict "time" "09:00" "title" "Abertura" "text" "Cerimônia de abertura com convidados especiais.") (dict "time" "10:30" "title" "Palestra Principal" "text" "Tema central do evento com especialista renomado.") (dict "time" "14:00" "title" "Workshop Prático" "text" "Mão na massa com atividades interativas.")) }}}}
      <div class="card" style="text-align:center;">
        <div style="font-size:2rem;font-weight:700;color:{t['accent']};margin-bottom:8px;">{{{{ .time }}}}</div>
        <h3>{{{{ .title }}}}</h3>
        <p>{{{{ .text }}}}</p>
      </div>
      {{{{ end }}}}
    </div>
  </div>
</section>

<section id="inscricao" class="section">
  <div class="container" style="text-align:center;">
    <h2 class="section-title">Garanta Sua Vaga</h2>
    <p class="section-subtitle">Não perca essa oportunidade única</p>
    <a href="#" class="btn" style="font-size:1.2rem;padding:20px 50px;">Inscreva-se Agora</a>
  </div>
</section>

<footer class="footer">
  <p>&copy; {{{{ now.Format "2006" }}}} {{{{ .Site.Title }}}}</p>
</footer>
{{{{ end }}}}"""
    elif layout == "hero-full":
        return f"""{{{{ define "main" }}}}
<section class="nav">
  <div class="container">
    <a href="/" class="nav-logo">{{{{ .Site.Title }}}}</a>
    <div class="nav-links">
      <a href="#sobre">Sobre</a>
      <a href="#servicos">Serviços</a>
      <a href="#contato">Contato</a>
    </div>
  </div>
</section>

<section class="hero-full">
  <div class="hero-full-content">
    <h1>{{{{ .Site.Params.heroTitle | default "Excelência em resultados" }}}}</h1>
    <p>{desc}</p>
    <a href="#servicos" class="btn">Conheça Mais</a>
    <div class="stats-row">
      <div class="stat-item">
        <div class="stat-number">500+</div>
        <div class="stat-label">Clientes Atendidos</div>
      </div>
      <div class="stat-item">
        <div class="stat-number">98%</div>
        <div class="stat-label">Satisfação</div>
      </div>
      <div class="stat-item">
        <div class="stat-number">12+</div>
        <div class="stat-label">Anos de Experiência</div>
      </div>
    </div>
  </div>
</section>

<section id="servicos" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container">
    <h2 class="section-title">Serviços</h2>
    <p class="section-subtitle">Soluções completas para você</p>
    <div class="cards-grid">
      {{{{ range .Site.Params.services | default (slice (dict "icon" "fas fa-cog" "title" "Serviço 1" "text" "Descrição completa do serviço oferecido.") (dict "icon" "fas fa-chart-line" "title" "Serviço 2" "text" "Descrição completa do serviço oferecido.") (dict "icon" "fas fa-users" "title" "Serviço 3" "text" "Descrição completa do serviço oferecido.")) }}}}
      <div class="card">
        <div class="card-icon"><i class="{{{{ .icon }}}}"></i></div>
        <h3>{{{{ .title }}}}</h3>
        <p>{{{{ .text }}}}</p>
      </div>
      {{{{ end }}}}
    </div>
  </div>
</section>

<section id="contato" class="section">
  <div class="container" style="text-align:center;">
    <h2 class="section-title">Entre em Contato</h2>
    <p class="section-subtitle">Vamos conversar sobre seu projeto</p>
    <a href="https://wa.me/5511999998888" class="btn" style="font-size:1.2rem;padding:20px 50px;">
      <i class="fab fa-whatsapp"></i> Fale Conosco
    </a>
  </div>
</section>

<footer class="footer">
  <p>&copy; {{{{ now.Format "2006" }}}} {{{{ .Site.Title }}}} — Todos os direitos reservados.</p>
</footer>
{{{{ end }}}}"""
    elif layout == "masonry":
        return f"""{{{{ define "main" }}}}
<section class="nav">
  <div class="container">
    <a href="/" class="nav-logo">{{{{ .Site.Title }}}}</a>
    <div class="nav-links">
      <a href="#galeria">Galeria</a>
      <a href="#contato">Contato</a>
    </div>
  </div>
</section>

<section class="masonry-hero container">
  <h1>{{{{ .Site.Params.heroTitle | default "Meu Portfólio" }}}}</h1>
  <p>{desc}</p>
  <div class="masonry-grid">
    <div class="masonry-item portrait" style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding:60px 24px;">
      <i class="fas fa-camera"></i>
      <h3>Projeto 1</h3>
      <p>Descrição do projeto</p>
    </div>
    <div class="masonry-item square" style="display:flex;flex-direction:column;align-items:center;justify-content:center;">
      <i class="fas fa-palette"></i>
      <h3>Projeto 2</h3>
    </div>
    <div class="masonry-item wide">
      <i class="fas fa-star"></i>
      <h3>Projeto 3</h3>
      <p>Descrição do projeto com mais detalhes</p>
    </div>
    <div class="masonry-item square" style="display:flex;flex-direction:column;align-items:center;justify-content:center;">
      <i class="fas fa-image"></i>
      <h3>Projeto 4</h3>
    </div>
    <div class="masonry-item portrait" style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding:60px 24px;">
      <i class="fas fa-brush"></i>
      <h3>Projeto 5</h3>
      <p>Descrição do projeto</p>
    </div>
    <div class="masonry-item wide">
      <i class="fas fa-heart"></i>
      <h3>Projeto 6</h3>
      <p>Descrição do projeto com mais detalhes</p>
    </div>
  </div>
</section>

<section id="contato" class="section" style="background:rgba(0,0,0,0.2);">
  <div class="container" style="text-align:center;">
    <h2 class="section-title">Vamos trabalhar juntos?</h2>
    <p class="section-subtitle">Entre em contato para orçamentos e parcerias</p>
    <a href="https://wa.me/5511999998888" class="btn"><i class="fab fa-whatsapp"></i> Entrar em Contato</a>
  </div>
</section>

<footer class="footer">
  <p>&copy; {{{{ now.Format "2006" }}}} {{{{ .Site.Title }}}}</p>
</footer>
{{{{ end }}}}"""

    return ""


def generate_hugo_toml(t):
    return f'''baseURL = 'https://seudominio.com/'
languageCode = 'pt-BR'
title = '{t["name"]}'

[params]
  author = 'Seu Nome'
  description = '{t["desc"]}'
  heroTitle = 'Sua mensagem principal aqui'
  heroSubtitle = 'Uma descrição convincente do seu produto ou serviço'
  phone = '(11) 99999-8888'
  email = 'contato@seudominio.com'
  address = 'São Paulo, SP'
'''


def generate_theme_toml(t):
    return f'''name = "{t['id']}"
license = "MIT"
licenselink = "https://opensource.org/licenses/MIT"
description = "{t['desc']}"
homepage = "https://github.com/seuusuario/{t['id']}"
tags = {json.dumps(t['tags'])}
features = {json.dumps(t['features'])}
min_version = "0.110.0"

[author]
  name = "Seu Nome"
  homepage = "https://seudominio.com"
'''


def generate_archetype(t):
    if t["layout"] == "split-form":
        return '''---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ .Date }}
draft: true
description: "Descrição da página"
---

Conteúdo da página aqui.
'''
    return '''---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ .Date }}
draft: true
description: "Descrição do serviço"
icon: "fas fa-star"
weight: 1
---'''


def main():
    for t in templates:
        tid = t["id"]
        tpath = os.path.join(TEMPLATES_DIR, tid)

        # Create directories
        for d in ["layouts/_default", "static/css", "archetypes"]:
            os.makedirs(os.path.join(tpath, d), exist_ok=True)

        # Generate files
        with open(os.path.join(tpath, "theme.toml"), "w") as f:
            f.write(generate_theme_toml(t))

        with open(os.path.join(tpath, "hugo.toml"), "w") as f:
            f.write(generate_hugo_toml(t))

        with open(os.path.join(tpath, "layouts/_default/baseof.html"), "w") as f:
            f.write(generate_baseof(t))

        with open(os.path.join(tpath, "layouts/index.html"), "w") as f:
            f.write(generate_index(t))

        with open(os.path.join(tpath, "static/css/style.css"), "w") as f:
            f.write(generate_css(t))

        with open(os.path.join(tpath, "archetypes/default.md"), "w") as f:
            f.write(generate_archetype(t))

        print(f"✓ Generated {tid}")


if __name__ == "__main__":
    main()
