saudaveis = ["Frutinhas", "Verduras", "Legumes", "Grãos"]
não_saudaveis = ["Massas", "Industriais", "Processados", "Frituras", ]

comidas = input("Digite qual tipo de comida você mais compra:").capitalize()

if comidas in saudaveis:
    print("Você está comprando comidas saudáveis")
elif comidas in nsaudaveis:
    print("Você está comprando comidas não saudáveis")
else:
    print("Tipo de comida não identificado")
