DiaDaSemana = int(input("Dia da Semana: Digite um numero de 1 a 7: "))
match DiaDaSemana:
    case 1:
        print("Dia: segunda-feira")
    case 2:
        print("Dia: terça-feira")
    case 3:
        print("Dia: quarta-feira")
    case 4:
        print("Dia: quinta-feira")
    case 5:
        print("Dia: sexta-feira")
    case 6:
        print("Dia: sabado-feira")
    case 7:
        print("Dia: domingo-feira")

#Mês
mes = int(input("Mês: Digite o Mês de 1 a 12: "))
match mes:
    case 1:
        print("Mês: Janeiro")
    case 2:
        print("Mês: Fevereiro")
    case 3:
        print("Mês: Março")
    case 4:
        print("Mês: Abril")
    case 5:
        print("Mês: Maio")
    case 6:
        print("Mês: Junho")
    case 7:
        print("Mês: Julho")
    case 7:
        print("Mês: Agosto")
    case 7:
        print("Mês: Setembro")
    case 7:
        print("Mês: Outubro")
    case 7:
        print("Mês: Novembro")
    case 7:
        print("Mês: Desembro")

#Dois numeros e um simbolo de operação
N1 = int(input("Digite um numero: "))
N2 = int(input("Digite um numero: "))
print("Soma") 
print("Subitração") 
print("Multiplicação") 
print("Divisão")
operação = input("Selecione uma operação: ")
Soma = N1 + N2
Subitração = N1 - N2
Multiplicação = N1 * N2
Divisão = N1 / N2
match operação:
    case "Soma":
        print(f"Resultado: {Soma}")
    case "Subitração":
        print(f"Resultado: {Subitração}")
    case "Multiplicação":
        print(f"Resultado: {Multiplicação}")
    case "Divisão":
        print(f"Resultado: {Divisão}")