"""
Instagram Smart Unfollow Bot
Author: Renan Augusto
Description: Bot de automação resiliente para Unfollow no Instagram, utilizando
Playwright para contornar bloqueios de SPA (Single Page Application) e Virtual DOM.
"""

from playwright.sync_api import sync_playwright
import time
import random
import os

# ==========================================
# CONFIGURAÇÕES
# ==========================================
ARQUIVO_LISTA = r'unfollow_final.txt'
PASTA_SESSAO = r'insta_session'
LIMITE_DIARIO = 100

def carregar_perfis(caminho_arquivo: str) -> list:
    """Lê o arquivo .txt e retorna a lista de perfis."""
    if not os.path.exists(caminho_arquivo):
        print(f"[ERRO] Arquivo {caminho_arquivo} não encontrado na raiz.")
        return []

    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        return [linha.strip() for linha in f if linha.strip()]

def executar_unfollow():
    perfis = carregar_perfis(ARQUIVO_LISTA)
    if not perfis:
        return

    print(f"🚀 Iniciando bot. Total na fila: {len(perfis)} perfis.")
    print(f"🛡️ Limite de segurança ativado: {LIMITE_DIARIO} unfollows/dia.")

    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir=PASTA_SESSAO,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
        
        page = browser.new_page()
        page.goto("https://www.instagram.com/")

        print("\n[AÇÃO NECESSÁRIA]")
        print("Faça o login manualmente no navegador se necessário.")
        input("Pressione ENTER no terminal quando estiver logado e vendo o feed... ")

        print("\n⏳ Aguardando a estabilização das rotas do React...")
        page.wait_for_timeout(4000)
        try:
            page.wait_for_load_state("networkidle", timeout=5000)
        except Exception:
            pass 

        contador = 0

        for username in perfis:
            print(f"\n➤ Analisando: @{username}")
            
            # Tratamento contra interrupção de rotas do SPA
            try:
                page.goto(f"https://www.instagram.com/{username}/", wait_until="domcontentloaded")
            except Exception as e:
                if "interrupted" in str(e).lower():
                    print("   [!] Colisão de rota detectada. Forçando retry...")
                    page.wait_for_timeout(2500)
                    try:
                        page.goto(f"https://www.instagram.com/{username}/", wait_until="domcontentloaded")
                    except Exception:
                        print("   [x] Falha ao acessar perfil.")
                        continue
                else:
                    continue

            time.sleep(random.uniform(4, 7))

            try:
                if page.locator("text=Esta página não está disponível.").is_visible():
                    print("   [-] Perfil inexistente. Pulando...")
                    continue

                botao_seguindo = page.locator("button").filter(has_text="Seguindo")
                
                if botao_seguindo.count() > 0 and botao_seguindo.first.is_visible():
                    botao_seguindo.first.click()
                    
                    # Auto-waiting agnóstico de tags HTML
                    try:
                        botao_confirmar = page.get_by_text("Deixar de seguir", exact=True).first
                        botao_confirmar.click(timeout=5000) 
                        print(f"   [✓] Sucesso: Unfollow em @{username}")
                        contador += 1
                    except Exception:
                        print("   [x] Erro: Modal não renderizou a tempo.")
                else:
                    print("   [-] Você não segue este perfil ou a interface mudou.")

            except Exception as e:
                print(f"   [x] Erro no processamento: {e}")

            # Trava de segurança e humanização
            if contador >= LIMITE_DIARIO:
                print("\n🛑 Limite diário de segurança atingido para evitar Shadowban.")
                break

            espera = random.randint(30, 60)
            print(f"   💤 Pausa programada de {espera}s para despistar o algoritmo...")
            time.sleep(espera)

        print(f"\n✅ Operação finalizada! Total de perfis removidos: {contador}")
        browser.close()

if __name__ == "__main__":
    executar_unfollow()