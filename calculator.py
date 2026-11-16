def topla(a, b):
    return a + b

def cix(a, b):
    return a - b

def bol(a, b):
    if b == 0:
        raise ValueError("Sıfıra bölmək olmaz!")
    return a / b

if __name__ == "__main__":
    print("Kalkulyator modulu uğurla işləyir!")
    print("5 + 3 =", topla(5, 3))