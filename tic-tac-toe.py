import random
boxes = ['a1','a2','a3','b1','b2','b3','c1','c2','c3']
win = [['a1','a2','a3'],['b1','b2','b3'],['c1','c2','c3'],['a1','b1','c1'],['a2','b2','c2'],['a3','b3','c3'],['a1','b2','c3'],['a3','b2','c1']]


class Stat():
    def __init__ (self):
        print("\n\n A new game has been started.")
        self.draw = "a1 | a2 | a3\nb1 | b2 | b3\nc1 | c2 | c3\n"
        self.left = boxes.copy()

def check(m, winner):
    m = set(m)
    for a in win:
        if set(a).issubset(m):
            print(winner, "won the match")
            return True
    return False
        
class Player():
    def __init__ (self, name):
        self.name = name
        self.boxes = []
        
    # def compare(self):
    #     flag = False
    #     if check(self.boxes, self.name) == 1:
    #         return True
    #     else:
    #         return False
    
    def turn(self, game):
        x = input(f"{self.name}'s Turn!\nChoose a box from:\n{game.left}\n")
        while x not in game.left:
            print("Invalid Input! Choose again.")
            x = input(f"\nChoose a box from:\n{game.left}\n")
        print("U choose: ", x)
        game.left.remove(x)
        self.boxes.append(x)
        game.draw = game.draw.replace(x,'X ' if self == P1 else 'O ')
        return check(self.boxes, self.name)
    

class Bot(Player):
    def __init__ (self):
        self.name = 'bot'
        self.boxes = []
    
    def turn(self, game):
        x = random.choice(game.left)
        print("Computer choose: ",x)
        game.left.remove(x)
        self.boxes.append(x)
        game.draw = game.draw.replace(x, 'O ')
        return check(self.boxes, self.name)


print("Lets start the match of Tic-Tac-Toe :")
print("Rules:\nThere are total 9 available boxes you can choose from\nwhere abc are rows and 123 are columns.\nFor example to choose center box im second row and second column, u select b2.\nList of boxes are as follows: \n", boxes)


while True:
    print("Starting a New Game:")
    p = input("\nDo u have a friend to play with? (Y/N)").lower()
    if p == 'y':
        name1 = input("First player name: ")
        P1 = Player(name1)
        name2 = input("Second player name: ")
        P2 = Player(name2)
    else:
        name = input("Player name: ")
        P1 = Player(name)
        P2 = Bot()
    game = Stat()

    while True:
        print(game.draw)
        if not game.left:
            print("It's a draw")
            break
        if P1.turn(game) == True:
            print("winner is ", P1.name)
            break
        print(P1.boxes)
        print(game.draw)
        if not game.left:
            print("It's a draw")
            break
        if P2.turn(game) == True:
            print("winner is ", P2.name)
            break
        print(P2.boxes)

    if input("Do you wanna play another game : (Y/N)").lower() != 'y':
        break
print("THE END !!!")
print("Thank you for using Malum's script! Comment feedbacks on GITHUB")