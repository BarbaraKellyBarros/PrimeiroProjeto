nome = input("Nome: ").upper()
Salario_Bruto = float(input("Salario: "). replace(',','.'))

#INSS
if(Salario_Bruto>=3000):
   INSS = Salario_Bruto*0.11
elif(Salario_Bruto>=2000):
    INSS = Salario_Bruto*0.09
else: INSS = (Salario_Bruto*0.08)

#Vale Transporte
if(Salario_Bruto>=2000):
    ValeT = Salario_Bruto*0.06
else:
    ValeT = Salario_Bruto*0.05

#bônus
if Salario_Bruto >= 3000:
    bonus = 300
else: bonus = 200

#cargo
if Salario_Bruto >=3000:
    cargo = "Acionista"
elif Salario_Bruto >=2000:
    cargo = "Gerente"
else: 
    cargo = "Vendedor"

print("Nome: ",nome)
print("Cargo: ",cargo)
print("Salario Bruto: ",Salario_Bruto)
print("INSS: ",INSS)
print("Vale Transporte ",ValeT)
print("Bonus: ",bonus)
print("Salario Líquido: ",Salario_Bruto-INSS-ValeT+bonus)

''' Forma com Format para usar formatação de casas decimais.
print(f"Nome: {nome}")
print(f"Cargo: {cargo}")
print(f"Salario Bruto: {Salario_Bruto.2f}")
print(f"INSS: {INSS.2f}")
print(f"Vale Transporte: {ValeT.2f}")
print(f"Bonus: {bonus.2f}")
print(f"Salario Líquido: {Salario_Bruto-INSS-ValeT+bonus.2f}")'''