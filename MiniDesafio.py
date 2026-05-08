#Mini Desafio de Python para amanhã

#nome do usuário
nome = input("Digite seu nome: ")

#lista
pontos = []

#leitura das 6 pontuações
for i in range(6):
    ponto = float(input(f"Digite o valor da ação {i + 1}: "))
    pontos.append(ponto)

#total
total = sum(pontos)

#média
media = total / len(pontos)

#maior
maior = max(pontos)

#menor
menor = min(pontos)

#contador com pontuação >= 80
qtd_destaques = 0
for valor in pontos:
    if valor >= 80:
        qtd_destaques += 1

#resultado
print("\n=== RESULTADO ===")
print(f"Usuário: {nome}")
print(f"Pontuações registradas:\n{pontos}")
print(f"Pontuações fornecidas: {total}")
print(f"Média das portuações: {media:.2f}")
print(f"Maior número fornecido: {maior}")
print(f"Menor número fornecido: {menor}")
print(f"Ações com pontuação maior ou igual a 80: {qtd_destaques}")

#mensagem final personalizada
if media >= 80:
    print(f"\nParabéns {nome}, pela contribuição ao planeta Terra! Continue praticando ações sustentáveis e contribuindo e Volte Sempre!!")
elif media >= 50:
    print(f"Bom trabalho, {nome}! Você pode melhorar ainda mais suas ações sustentáveis.")
elif media >= 25:
    print(f"Está Bom {nome}, mas sem dúvidas pode e deve melhorar")
else:
    print(f"{nome}, que tal se dedicar mais às práticas sustentáveis? O planeta agradece!")