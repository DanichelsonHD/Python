number : int = int(input("Número começar Collatz: "))

def collatz(number):
    print(int(number), " : ", bin(int(number))[2:])
    if(number < 1): number = 1
    while(number != 1):
        if(number % 2 == 1): number = 1 + number * 3
        else: number = number / 2
        print(int(number), " : ", bin(int(number))[2:])

collatz(number)