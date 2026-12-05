a = float(input("angka 1: "))
op = input("operator (+, -, *, /): ")
b = float(input("angka 2: "))

if op == "+": print("hasil:", a + b)
elif op == "-": print("hasil:", a - b)
elif op == "*": print("hasil:", a * b)
elif op == "/": print("hasil:", a / b if b != 0 else "Tidak bisa dibagi 0")
else: print("operasi salah")