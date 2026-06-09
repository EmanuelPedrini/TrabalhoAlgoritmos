# Used Functions!
def Ip(Input_Message: str):
    return input(f"{Input_Message}\n>> ")


# Exercicio 1
def exercicio_1():
    Person_Name = input("Please, type your name.\n")
    print(f"Hallo, {Person_Name}")


# Exercicio 2
def exercicio_2():
    Number = input("Type a number.")
    if Number.isdigit(): Int_Number = int(Number); print(f"{Int_Number} (Predecessor: {Int_Number - 1}) (Sucessor: {Int_Number + 1})")
    else: print("Please, type a NUMBER!")


# Exercicio 3
def exercicio_3():
    Number = input("Type a number.")
    try:
        Float_Number = float(Number)
        print(f"{Float_Number:.2f}")
    except:
        print(f"Please, type a NUMBER!")


# Exercicio 4
def exercicio_4():
    Age = Ip("Type your age.")
    if Age.isdigit(): Int_Age = int(Age); print(f"You are {Int_Age} years old!")
    else: print("Please, type a NUMBER!")


# Exercicio 5
def exercicio_5():
    Name = Ip("Type your NAME!")
    Age = Ip("Type your AGE!")
    Height = Ip("Type your HEIGHT!")
    print(f"Hallo, {Name}. You're {Age} years old! Your Height is {Height}m")


# Exercicio 6
def exercicio_6():
    Word = Ip("Type a WORD!\n")
    print(f"This word have {len(Word)} letters!")


# Exercicio 7
def exercicio_7():
    Char = Ip("Type a CHAR!")
    print(f"Lower: { Char.lower() } // Upper { Char.upper() }")


# Exercicio 8
def exercicio_8():
    Logic = Ip("Type 1 or 0!")
    if Logic in ("1", "0"):
        if Logic == "1": print("TRUE!")
        else: print("FALSE!")
    else:
        print("Type a VALID LOGIC NUMBER!")


# Exercicio 9
def exercicio_9():
    Phrase_1 = Ip("Type a SHORT TEXT!")
    Phrase_2 = Ip("Type a another SHORT TEXT!")
    print(f"{Phrase_1} {Phrase_2}")


# Exercicio 10
def exercicio_10():
    City_Name = Ip("Type the CITY NAME!")
    City_Habitants = Ip("Type the CITY HABITANTS!")
    print(f"{City_Name} has {City_Habitants} habitants!")


def main():
    exercicio_1()
    exercicio_2()
    exercicio_3()
    exercicio_4()
    exercicio_5()
    exercicio_6()
    exercicio_7()
    exercicio_8()
    exercicio_9()
    exercicio_10()


if __name__ == "__main__":
    main()
