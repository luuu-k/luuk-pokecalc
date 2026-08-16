tipos={
    1: "Fogo",
    2: "Água",
    3: "Planta",
}

efetividade={
    1: {1:"Normal", 2:"Normal", 3:"Super Efetivo"},
    2: {1:"Super Efetivo", 2:"Normal", 3:"Normal"},
    3: {1:"Normal", 2:"Super Efetivo", 3:"Normal"},
}

print("POKECALC V2")
print("Escolha o tipo atacante:")
print(tipos[1])
print(tipos[2])
print(tipos[3])
print("")
atk=int(input("Digite o número do tipo atacante: "))
if atk == 1:
    print("\nTIPO FOGO FOI ESCOLHIDO\n")
elif atk == 2:
    print("\nTIPO AGUA FOI ESCOLHIDO\n")
elif atk ==3:
    print("\nTIPO GRAMA FOI ESCOLHIDO\n")


print("Escolha o tipo defensor:") 
print(tipos[1], tipos[2], tipos[3])
defe=int(input("Digite o número do tipo defensor: "))
if defe == 1:
    print("\nTIPO FOGO FOI ESCOLHIDO\n")
elif defe == 2:
    print("\nTIPO AGUA FOI ESCOLHIDO\n")
elif defe ==3:
    print("\nTIPO GRAMA FOI ESCOLHIDO")

if atk in tipos and defe in tipos:
    print(f"O tipo atacante é {tipos[atk]} e o tipo defensor é {tipos[defe]}.")
    print(f"A efetividade do ataque é: {efetividade[atk][defe]}")
else:
    print("Tipo inválido. Por favor, escolha um número entre 1 e 3.")
