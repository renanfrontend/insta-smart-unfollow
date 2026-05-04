# 🤖 Insta Smart Unfollow (Playwright Edition)

![Python](https://img.shields.io/badge/Python-3.12+-blue?style=for-the-badge&logo=python)
![Playwright](https://img.shields.io/badge/Playwright-Automation-2EAD33?style=for-the-badge&logo=playwright)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

Automação resiliente para limpeza de perfis no Instagram. Este bot foi desenvolvido para superar as limitações comuns de ferramentas de automação em Single Page Applications (SPA), lidando com rotas dinâmicas e elementos assíncronos do React.

## 🚀 Por que este projeto é diferente?

A maioria dos bots falha no Instagram devido ao Virtual DOM. Este projeto utiliza **Playwright** para garantir estabilidade:

*   **Agnosticismo de Tags:** Localiza botões pelo texto renderizado, ignorando se o front-end utiliza `<div>`, `<span>` ou `<button>`.
*   **Resiliência de Rota:** Sistema de retry automático para navegações interrompidas pelo roteamento interno do Instagram.
*   **Auto-waiting Nativo:** Aguarda a renderização de modais e animações antes de interagir, eliminando erros de "elemento não encontrado".
*   **Sessão Persistente:** Utiliza um contexto de navegador que mantém o login ativo, evitando bloqueios por logins suspeitos via código.

## 🛡️ Segurança e Anti-Shadowban

Para proteger a integridade da sua conta, o script implementa:
1.  **Delays Randômicos:** Pausas de 30 a 60 segundos entre cada unfollow.
2.  **Limite de Execução:** Trava automática após 100 ações para respeitar os limites da plataforma.
3.  **User-Agent Real:** Oculta flags de automação para simular navegação humana.

## 🛠️ Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/insta-smart-unfollow.git
cd insta-smart-unfollow
```

2. Instale as dependências:
```bash
pip install playwright
playwright install chromium
```

3. Configure sua lista:
Crie um arquivo `unfollow_final.txt` na raiz e adicione os usernames (um por linha).

## 📖 Como Usar

Rode o script principal:
```bash
python bot_unfollow.py
```

> **Nota:** O navegador abrirá no modo visível. Realize o login manualmente na primeira vez. Assim que o feed carregar, volte ao terminal e pressione **ENTER**.

## 👤 Autor

**Renan Augusto** - Senior Frontend Developer & Software Engineer.

---
*Aviso Legal: Este projeto tem fins puramente educacionais. O uso de automações pode violar os termos de serviço da plataforma. Use com responsabilidade.*
