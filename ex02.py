fruta = input("Escolha uma fruta: ").lower()
match fruta:
    case "maça":
        print("é uma maça")
    case "banana":
        print("é uma banana")
    case _:
        print("Outra Fruta")

#caso teste