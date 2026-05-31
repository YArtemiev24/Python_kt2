import random
import sys

with open("words.txt", 'r', encoding='utf-8') as f:
    words = [line.strip() for line in f]

random_word = random.choice(words)
word = list(random_word)
setword = set(word)

def showd():
    current = ""
    for answare in word:
        if answare in opened:
            current += answare + " "
        else:
            current += "_ "
    print(current.strip())

mistake = 0
opened = set()
answare = ""

while len(opened) != len(setword):
    while len(answare) != 1:
        answare = input("Введите букву: ").lower().strip()
        if len(answare) != 1:
            print("Сказано было 1 букву")
    if answare not in word:
        answare = ""
        print("Неугадал")
        mistake += 1
        match mistake:
            case 1:
                with open('1.txt', 'r', encoding='utf=8') as o:
                    hangman = o.read()
                    print(hangman)
                    showd()
            case 2:
                with open('2.txt', 'r', encoding='utf=8') as t:
                    hangman = t.read()
                    print(hangman)
                    showd()
            case 3:
                with open('3.txt', 'r', encoding='utf=8') as th:
                    hangman = th.read()
                    print(hangman)
                    showd()
            case 4:
                with open('4.txt', 'r', encoding='utf=8') as f:
                    hangman = f.read()
                    print(hangman)
                    showd()
            case 5:
                with open('5.txt', 'r', encoding='utf=8') as fa:
                    hangman = fa.read()
                    print(hangman)
                    showd()
            case 6:
                with open('6.txt', 'r', encoding='utf=8') as s:
                    hangman = s.read()
                    print(hangman)
                    print("Game Over GAMER")
                    print("Было слово и слово было:", random_word)
                    sys.exit()
    else:
        print("Откройте букву!")
        opened.add(answare)
        answare = ""
        showd()
print("Ваш приз  --------------------- АААААААААААААААААААААААВВВВВТОМАБИЛЬ")
