import random
from termcolor import colored
from noise import pnoise2

def generate_land(rows=10, cols=10):
    data = ['a', 'b', 'c', 'd',
            'e', 'f']
    print(f'Generate a landscape which is {cols} by {rows}')
    for row in range(rows):
        row_string = ''

        for col in range(cols):
            n = pnoise2(row/ rows, col/ cols)
            print(n)

            r = random.choice(data)
            row_string = row_string + r

        print(row_string)

    print('Finished generating landscape')

def ask_for_number(question):
    tries = 0

    while tries < 3:
        answer = input(colored(question, 'green'))

        if answer == 'quit':
            quit()
        elif answer.isnumeric():
            return int(answer)
        else:
            print('Wrong input ')
            tries += 1
    print(colored('.....', 'red'))
    quit()


rows = ask_for_number('How many cols? ')
cols = ask_for_number('How many rows? ')

generate_land(cols, rows)
