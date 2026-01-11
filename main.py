import json
from transformacao import gerar_mensagem_personalizada

# --- E (EXTRACT): Extração ---
print("Iniciando Extração...")
with open('dados.json', 'r', encoding='utf-8') as f:
    # Lendo o arquivo JSON
    usuario = json.load(f)

# --- T (TRANSFORM): Transformação ---
print("Iniciando Transformação...")
# Chamamos a função que criamos no outro arquivo
mensagem = gerar_mensagem_personalizada(usuario)

# Adicionamos a nova mensagem na lista 'news' do usuário
nova_noticia = {
    "id": 99,
    "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/info.svg",
    "description": mensagem
}
usuario['news'].append(nova_noticia)

# --- L (LOAD): Carregamento ---
print("Iniciando Carregamento...")
with open('resultado_final.json', 'w', encoding='utf-8') as f:
    # Salvando o novo JSON com a mensagem incluída
    json.dump(usuario, f, indent=2, ensure_ascii=False)

print("Processo concluído! Verifique o arquivo 'resultado_final.json'.")