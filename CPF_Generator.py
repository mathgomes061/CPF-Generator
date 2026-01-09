import sys
import random

entered_CPF = ''
nine_digits = ''
new_number_1 = 0
new_numeber_2 = 0
while True:
    print('Type yes or no.')
    entry = input('Do you want to generate one or more CPF numbers?: ').lower()
    if entry == 'yes':
        cpf_quantity = input('How many CPF numbers do you want to generate?: ')

        try:
            cpf_quantity = int(cpf_quantity)
        except ValueError:
            print('Enter only integers.')
            continue

    elif entry == 'no':
        print('You left the program.')
        sys.exit()
    else:
        print('Type only yes or no.')
        continue
    
    break


for _ in range(cpf_quantity):

    nine_digits = ''
    for i in range(9):
        nine_digits += str(random.randint(0, 9))

    count_1 = 10

    digit_1_result = 0
    for digit in nine_digits:
        digit_1_result += int(digit) * count_1
        count_1 -= 1
    digit_1 = (digit_1_result * 10) % 11
    digit_1 = digit_1 if digit_1 <= 9 else 0
    
    ten_digits = nine_digits + str(digit_1)
    count_2 = 11

    digit_2_result = 0
    for digit in ten_digits:
        digit_2_result += int(digit) * count_2
        count_2 -= 1
    digit_2 = (digit_2_result * 10) % 11
    digit_2 = digit_2 if digit_2 <= 9 else 0
    
    print(f'{ten_digits}{digit_2}')