import random

# ===================== MENU =====================
print("Bem-vindo ao Jogo da Forca!")

print("\nEscolha o tema:")
print("1 - Animais")
print("2 - Frutas")
print("3 - Carros")

tema = input("Digite 1, 2 ou 3: ")

# Escolhe o arquivo correto
if tema == "1":
    arquivo = "animais.txt"
elif tema == "2":
    arquivo = "frutas.txt"
elif tema == "3":
    arquivo = "carros.txt"
else:
    print("Tema inválido! Vou usar Animais.")
    arquivo = "animais.txt"

# ===================== LER AS PALAVRAS =====================
with open(arquivo, "r") as f:
    palavras = f.readlines()

# Tirar o \n e deixar tudo em maiúsculo
palavras = [p.strip().upper() for p in palavras]

# Escolher uma palavra aleatória
palavra_secreta = random.choice(palavras)

# ===================== PREPARAR O JOGO =====================
letras_acertadas = []
for letra in palavra_secreta:
    letras_acertadas.append("_")

erros = 0
max_erros = 6
acertou = False
enforcou = False

print("\nA palavra tem", len(palavra_secreta), "letras. Vamos começar!")

# ===================== LOOP PRINCIPAL =====================
while not acertou and not enforcou:

    # Mostrar a palavra com os _
    print("\nPalavra: ", end="")
    for letra in letras_acertadas:
        print(letra, end=" ")
    print(f"   Erros: {erros}/{max_erros}")

    # Pedir uma letra
    chute = input("\nDigite uma letra: ").upper()

    # Verificar se acertou alguma letra
    acertou_alguma = False
    for i in range(len(palavra_secreta)):
        if chute == palavra_secreta[i]:
            letras_acertadas[i] = chute
            acertou_alguma = True

    # Se não acertou nenhuma letra, conta como erro
    if not acertou_alguma:
        erros = erros + 1
        print("Letra errada! 😢")

    # Verificar se ganhou
    if "_" not in letras_acertadas:
        acertou = True

    # Verificar se perdeu
    if erros >= max_erros:
        enforcou = True

# ===================== FIM DO JOGO =====================
print("\n" + "="*30)

if acertou:
    print("PARABÉNS! Você acertou a palavra!")
    print("A palavra era:", palavra_secreta)
else:
    print("Você foi enforcado! 😭")
    print("A palavra era:", palavra_secreta)

print("="*30)