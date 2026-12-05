"GAME TEBAK ANGKA"

import random

angka_rahasia = random.randint(1, 20)
percobaan = 0

print("=== GAME TEBAK ANGKA (1 - 20) ===")

while True:
  tebakan = int(input("masukan tebakanmu: "))
  percobaan += 1

  if tebakan < angka_rahasia:
    print("terlalu kecil! coba lagi.")
  elif tebakan > angka_rahasia:
    print("terlalu besar! coba lagi.")
  else:
    print(f"benar! angkanya adalah {angka_rahasia}.")
    print(f"kamu menebak dalam {percobaan} kali percobaan.")
   break

---------------------------------------------
"KALKULATOR"

a = float(input("Angka 1: "))
op = input("Operator (+, -, *, /): ")
b = float(input("Angka 2: "))

if op == "+": print("Hasil:", a + b)
elif op == "-": print("Hasil:", a - b)
elif op == "*": print("Hasil:", a * b)
elif op == "/": print("Hasil:", a / b if b != 0 else "Tidak bisa dibagi 0")
else: print("Operator salah")
