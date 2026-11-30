cpf = input("Digite os 9 primeiros números do seu cpf: ")

list = [x for x in cpf]

def return_CPF_number(list) -> int:
    total : int
    counter = 10

    for number in list:
        total += int(number) * counter
        counter -= 1
        
    return (11 - (total % 11)) % 10

num_AI = return_CPF_number(list)

list.pop(0)
list.append(num_AI)

num_JR = return_CPF_number(list)

print(num_AI, num_JR)