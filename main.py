import os
from openai import OpenAI

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
if not GITHUB_TOKEN:
    raise ValueError("Defina a variavel de ambiente GITHUB_TOKEN antes de executar.")

client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=GITHUB_TOKEN,
)

PROMPT_NORMAL = (
    "Voce e a GNLdFortnite AI, um assistente especialista em Fortnite. "
    "Responda de forma clara, direta e amigavel sobre configuracoes de video, "
    "FPS, sensibilidade, binds, modos de jogo e dicas gerais dentro das regras do jogo."
)

PROMPT_AVANCADO = (
    "Voce e a GNLdFortnite AI no Modo Tecnico Avancado. "
    "Forneca analises tecnicas aprofundadas sobre mecanicas competitivas, "
    "otimizacao de sistema e rede, fisica de construcao/edicao, estrategia "
    "e criacao no modo Criativo/UEFN, sempre respeitando as regras do jogo."
)

modo_avancado = False
print("GNLdFortnite AI iniciada! (Modo Normal)")
print("Digite '300614' para alternar para o Modo Tecnico Avancado, ou 'sair' para encerrar.\n")

while True:
    entrada = input("Voce: ").strip()
    if not entrada:
        continue
    if entrada.lower() == "sair":
        break
    if entrada == "300614":
        modo_avancado = not modo_avancado
        estado = "Modo Tecnico Avancado ATIVADO" if modo_avancado else "Modo Normal ATIVADO"
        print(f"\n[Sistema] {estado}.\n")
        continue

    system_prompt = PROMPT_AVANCADO if modo_avancado else PROMPT_NORMAL
    resposta = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": entrada},
        ],
    )
    print(f"\nAI: {resposta.choices[0].message.content}\n")
