import requests
import html
import random

def buscar_perguntas(dificuldade):
    
    url = f'https://opentdb.com/api.php?amount=5&difficulty={dificuldade}'
    response = requests.get(url)
    data = response.json()
    return data['results']

def traduzir(texto):
   
    texto_limpo = html.unescape(texto)
    url = 'https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=auto&tl=pt-BR&q=' + texto_limpo
    response = requests.get(url)
    data = response.json()
    
    return data [0][0]

def iniciar_quiz():
    pontuacao = 0
    
    print("--- QUIZ DE CONHECIMENTOS ---")
    
    dificuldade_escolhida = input("Escolha a dificuldade (easy/medium/hard): ").lower()
    
    perguntas = buscar_perguntas(dificuldade_escolhida)
   
    for i, q_data in enumerate(perguntas):
        
        correta = html.unescape(q_data['correct_answer'])
        incorretas = [html.unescape(ans) for ans in q_data['incorrect_answers']]
        todas_respostas = incorretas + [correta]
        random.shuffle(todas_respostas) 
        
        pergunta_pt = traduzir(q_data['question'])
        opcoes_pt = [traduzir(ans) for ans in todas_respostas]
        correta_pt = traduzir(correta)

        print(f"\n--- Questão {i + 1}/5 ---")
        print(f"Pergunta: {pergunta_pt}")
        
    
        for j, opcao in enumerate(opcoes_pt):
            print(f"    {j + 1}. {opcao}")
            

        escolha = int(input("Sua resposta (digite o número): ")) - 1
        resposta_usuario = opcoes_pt[escolha]
        
        if resposta_usuario == correta_pt:
            print("✅ Correto!")
            pontuacao += 1
        else:
            print(f"❌ Incorreto! A certa era: {correta_pt}")

    print("\n================")
    print(f"FIM! Sua pontuação: {pontuacao}/5 acertos.")
    print("================")

if __name__ == "__main__":
    iniciar_quiz()
    