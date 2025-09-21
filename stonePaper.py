import random

user = int(input(
'1) ✊\n'
'2) ✋\n'
'3) ✌️\n'
'4) 🦎\n'
'5) 🖖\n'
'Pick a number : '))

if (user == 1) :
    print('you chose ✊')
elif (user == 2) :
    print('you chose ✋')
elif (user == 3) :
    print('you chose ✌️')
elif (user == 4) :
    print('you chose 🦎')
elif (user == 5) :
    print('you chose 🖖')
else :
    quit

act = ['✊','✋','✌️','🦎','🖖']

com = random.randint(1,5)

if (com == 1) :
    print('CPU chose ✊')
elif (com == 2) :
    print('CPU chose ✋')
elif (com == 3) :
    print('CPU chose ✌️')
elif (com == 4) :
    print('CPU chose 🦎')
elif (com == 5) :
    print('CPU chose 🖖')


if(user == com):
    print('Its a tie')
elif(user == 3 and com == 2):
    print('You win')
elif(user == 2 and com == 3):
    print('You loose')
elif(user == 2 and com == 1):
    print('You loose')
elif(user == 1 and com == 2):
    print('You win')
elif(user == 1 and com == 4):
    print('You win')
elif(user == 4 and com == 1):
    print('You loose')
elif(user == 4 and com == 5):
    print('You win')
elif(user == 5 and com == 4):
    print('You loose')
elif(user == 5 and com == 3):
    print('You win')
elif(user == 3 and com == 5):
    print('You loose')
elif(user == 3 and com == 4):
    print('You win')
elif(user == 4 and com == 3):
    print('You loose')
elif(user == 4 and com == 2):
    print('You win')
elif(user == 2 and com == 4):
    print('You loose')
elif(user == 2 and com == 5):
    print('You win')
elif(user == 5 and com == 2):
    print('You loose')
elif(user == 5 and com == 1):
    print('You win')
elif(user == 1 and com == 5):
    print('You loose')
elif(user == 1 and com == 3):
    print('You win')
elif(user == 3 and com == 1):
    print('You loose')


