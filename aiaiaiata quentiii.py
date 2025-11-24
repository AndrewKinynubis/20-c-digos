temperatura = float(input("Usuário, digite a temperatura: "))
if temperatura > 30:
    print("Sensação térmica: Quente demais.")
elif temperatura > 15:
    print("Sensação térmica: Temperatura boa.")
else:
    print("Sensação térmica: Frio demais.")