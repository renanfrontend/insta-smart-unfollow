from google import genai
import json
import os
import time

# Caminhos absolutos para o Windows não se perder
BASE_DIR = r'C:\automacao_insta'
ARQUIVO_JSON = os.path.join(BASE_DIR, 'following.json')
ARQUIVO_SAIDA = os.path.join(BASE_DIR, 'sugestoes_unfollow.txt')

client = genai.Client(api_key=os.environ.get("GOOGLE_API_KEY"))

def automacao_flash():
    print("Iniciando Automação (Modelo Flash - Mais rápido e estável)...")
    
    try:
        # 1. Leitura do JSON
        with open(ARQUIVO_JSON, 'r', encoding='utf-8') as f:
            dados = json.load(f)
        
        # Mapeamento do username
        perfis = [item.get('title') for item in dados.get('relationships_following', []) if item.get('title')]
        total_perfis = len(perfis)
        
        if total_perfis == 0:
            print("Erro: Nenhum perfil encontrado no JSON.")
            return

        print(f"Total a processar: {total_perfis} perfis.")
        
        # Limpa execuções passadas e garante a criação do arquivo
        open(ARQUIVO_SAIDA, 'w', encoding='utf-8').close()

        # 2. Lotes de 100 perfis (ideal para a cota de 15 RPM)
        tamanho_lote = 100
        total_lotes = (total_perfis // tamanho_lote) + 1

        for i in range(0, total_perfis, tamanho_lote):
            numero_lote = (i // tamanho_lote) + 1
            lote = perfis[i:i + tamanho_lote]
            
            prompt = (
                f"Analise estes {len(lote)} usernames do Instagram: {lote}. "
                "Retorne APENAS os nomes de lojas, bots, fofoca ou marketing irrelevante para remover. "
                "NÃO inclua perfis de tecnologia, programação ou pessoas reais. "
                "Retorne os nomes separados por vírgula. Se não houver nenhum, retorne a palavra VAZIO."
            )
            
            tentativas = 0
            sucesso = False
            
            # 3. Execução com Backoff (Pausa automática se a cota estourar)
            while not sucesso and tentativas < 3:
                try:
                    print(f"[{time.strftime('%H:%M:%S')}] Lote {numero_lote}/{total_lotes} -> Gemini Flash...")
                    
                    response = client.models.generate_content(
                        model="gemini-2.0-flash", 
                        contents=prompt
                    )
                    
                    texto_resposta = response.text.strip().replace('\n', '')
                    
                    # 4. Gravação bruta no disco (evita arquivo em branco)
                    if texto_resposta and texto_resposta.upper() != "VAZIO":
                        with open(ARQUIVO_SAIDA, 'a', encoding='utf-8') as out:
                            out.write(texto_resposta + ",")
                            out.flush()
                            os.fsync(out.fileno())
                    
                    print(f" -> OK! Pausando 5s para respeitar a cota limite...")
                    sucesso = True
                    time.sleep(5) 

                except Exception as erro_api:
                    tentativas += 1
                    erro_str = str(erro_api)
                    
                    # Se bater na trava de cota (429), ele dorme por 1 minuto e tenta de novo sozinho
                    if "429" in erro_str or "Quota" in erro_str:
                        print(f" -> [Limite de Cota Atingido] O Google pediu um tempo. Aguardando 60s (Tentativa {tentativas}/3)...")
                        time.sleep(60)
                    else:
                        print(f" -> Erro na API: {erro_str}")
                        time.sleep(5)

            if not sucesso:
                print(f"Lote {numero_lote} falhou 3 vezes. Pulando para o próximo.")

        print(f"\nFinalizado com Sucesso! Arquivo gerado com segurança em: {ARQUIVO_SAIDA}")

    except Exception as e:
        print(f"Falha na execução: {e}")

if __name__ == "__main__":
    automacao_flash()