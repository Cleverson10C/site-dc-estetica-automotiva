# 🚘 D&C Estética Automotiva

<p align="center">
  <a href="docs/images/estetica.webp"><img src="docs/images/estetica.webp" alt="Página inicial do site D&amp;C Estética Automotiva" width="47%"></a>
  <a href="docs/images/estetica-celular.webp"><img src="docs/images/estetica-celular.webp" alt="Página inicial da D&amp;C Estética Automotiva no celular" width="24%"></a>
</p>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-22272E?style=for-the-badge&logo=flask&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-527866?style=for-the-badge)

## 📋 Sobre o projeto

O **D&C Estética Automotiva** é um site institucional para apresentar serviços de cuidado automotivo e facilitar o primeiro contato de pessoas interessadas, especialmente no celular.

### Como funciona na prática

1. O visitante pode conhecer a empresa, consultar a página de serviços e encontrar os canais de contato.
2. A página de contato reúne as opções de atendimento e direciona o visitante ao WhatsApp ou ao mapa para localizar a empresa.

### Como o projeto é construído

O Flask e o Jinja compartilham o layout entre as páginas. O projeto também inclui um script que exporta as rotas como HTML estático para hospedagem.

## 🛠️ Tecnologias

- **Python e Flask:** executam o servidor e definem as rotas que exibem cada página.
- **Uvicorn e asgiref:** permitem servir a aplicação Flask WSGI através de um servidor ASGI.
- **HTML e Jinja:** estruturam o conteúdo e reutilizam o layout compartilhado entre as páginas.
- **CSS:** controla cores, tipografia, espaçamento, imagens e adaptação para telas menores.

## Páginas

| Página | Endereço | Conteúdo |
| --- | --- | --- |
| Início | `/` | Apresentação e serviços de estética automotiva. |
| Serviços | `/servicos` | Serviços oferecidos e opções para agendamento. |
| Sobre nós | `/sobre-nos` | Apresentação da empresa, seus cuidados e compromisso com o cliente. |
| Contato | `/contato` | Acesso ao WhatsApp da equipe e ao endereço no mapa. |

## 🗂️ Estrutura do projeto

```text
site-dc-estetica-automotiva/
├── app.py             # Aplicação Flask e rotas do site
├── build_static.py    # Renderiza as páginas para hospedagem estática
├── index.html         # Página inicial estática
├── servicos/          # Pasta da página estática de serviços
│   └── index.html     # Vitrine de serviços automotivos
├── sobre-nos/         # Pasta da página institucional estática
│   └── index.html     # Apresentação da empresa
├── contato/           # Pasta da página estática de contato
│   └── index.html     # Informações de atendimento e localização
├── templates/         # Páginas-fonte usadas pelo Flask
│   ├── base.html      # Layout compartilhado e navegação
│   ├── index.html     # Modelo da página inicial
│   ├── services.html  # Modelo da página de serviços
│   ├── about.html     # Modelo da página Sobre nós
│   └── contact.html   # Modelo da página Contato
├── static/            # Arquivos públicos do site
│   ├── style.css      # Estilos e regras de responsividade
│   └── imagens/       # Fotografias e logotipo exibidos nas páginas
├── docs/              # Arquivos de apoio à documentação
│   └── images/        # Capturas do site para o README
├── requirements.txt   # Dependências Python
├── render.yaml        # Configuração de publicação no Render
├── .gitignore         # Arquivos locais ignorados pelo Git
└── README.md          # Documentação do projeto
```

## 📦 Requisitos

- Python 3.9 ou superior.
- `pip`, o instalador de pacotes do Python.

## ⚙️ Instalação e execução

No terminal, dentro da pasta do projeto:

1. (Opcional, recomendado) Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv
   ```

   No Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   No macOS ou Linux:

   ```bash
   source .venv/bin/activate
   ```

2. Instale as dependências do projeto (Flask, asgiref e Uvicorn):

   ```bash
   pip install -r requirements.txt
   ```

3. Inicie o servidor local:

   ```bash
   python app.py
   ```

4. Abra `http://127.0.0.1:5000` no navegador.

O servidor de desenvolvimento do Flask recarrega a aplicação quando os arquivos mudam. Para encerrar, use `Ctrl+C` no terminal.

## Executar com Uvicorn

Com as dependências instaladas, execute na pasta do projeto:

```bash
uvicorn app:asgi_app --host 0.0.0.0 --port 8000
```

Abra `http://127.0.0.1:8000` no navegador. Para desenvolvimento com recarga automática, acrescente `--reload` ao comando. A opção `--host 0.0.0.0` permite receber conexões externas quando o ambiente de hospedagem liberar a porta configurada.

## 🌐 Deploy no Render

O arquivo `render.yaml` configura o build com `pip install -r requirements.txt` e inicia o site com Uvicorn na porta fornecida pelo Render. No painel do Render, crie um **Blueprint** apontando para o repositório GitHub deste projeto para aplicar essa configuração.

O `.gitignore` exclui ambientes virtuais, caches, arquivos `.env` e dados locais. Templates, CSS e imagens necessários ao site permanecem incluídos no deploy.

## 🌐 Publicar no GitHub Pages

O GitHub Pages serve arquivos estáticos e não executa Flask. Para gerar o site a partir dos templates, instale as dependências e execute:

```bash
pip install -r requirements.txt
python build_static.py
```

O comando gera `index.html` na raiz e páginas estáticas em `servicos/`, `sobre-nos/` e `contato/`, preservando os templates Flask como fonte. Depois, envie os arquivos gerados ao GitHub e, nas configurações do repositório, em **Settings → Pages**, selecione **Deploy from a branch**, a branch `main` e a pasta `/ (root)`.

Sempre execute novamente `python build_static.py` depois de alterar templates ou conteúdo antes de publicar. As imagens e o CSS são servidos diretamente da pasta `static/`.

## 🔗 Contato e agendamento

A página `/contato` oferece acesso direto ao WhatsApp da equipe e ao endereço no mapa. Os botões de agendamento do site direcionam para essa página.

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)
