from random import random

#generare numar random din intervalul 1-1000
coef= random()
d=10
if coef*10<4:
    d=10
else:
    if coef*10<7:
        d=100
    else:
        d=1000

nr=int(round(coef*d,0))


i=1
while i<4:
    guess_i= input(f"Incercarea {i}: ")
    if int(guess_i)==nr:
        print("Corect")
        break
    else:
        if i==1:
            match d:
                case 10:
                    print("HINT:Numarul are o cifra.")
                case 100:
                    print("HINT:Numarul are doua cifre.")
                case 1000:
                    print("HINT:Numarul are trei cifre.")
        if i<3:
            print(f"Incorect. Mai ai {3-i} incercari.")
            if i==2:
                paritate= nr%2
                if paritate==0:
                    print("HINT:Numarul este par.")
                else:
                    print("HINT:Numarul este impar.")

        else:
            print("Game over")
        i=i+1



