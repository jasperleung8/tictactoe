
class GameBoard:
    def __init__(self):
        self.board ={7: 'N', 4: 'N', 1: 'N',
                    8: 'N', 5: 'N', 2: 'N',
                    9: 'N', 6: 'N', 3: 'N' }
        
    def getBox(self,box):
        return self.board[box]
    
    def writeBox(self,box,value):
        self.board[box] = value

game = GameBoard()

def spaceIsFree(position):
    if game.board[position] == 'N':
        return True 
    else:
        return False 

def checkWhichMarkWon(mark):
    if (game.board[1] == game.board[2] and game.board[1] == game.board[3] and game.board[1] == mark):
        return True
    elif (game.board[4] == game.board[5] and game.board[4] == game.board[6] and game.board[4] == mark):
        return True
    elif (game.board[7] == game.board[8] and game.board[7] == game.board[9] and game.board[7] == mark):
        return True
    elif (game.board[1] == game.board[4] and game.board[1] == game.board[7] and game.board[1] == mark):
        return True
    elif (game.board[2] == game.board[5] and game.board[2] == game.board[8] and game.board[2] == mark):
        return True
    elif (game.board[3] == game.board[6] and game.board[3] == game.board[9] and game.board[3] == mark):
        return True
    elif (game.board[1] == game.board[5] and game.board[1] == game.board[9] and game.board[1] == mark):
        return True
    elif (game.board[7] == game.board[5] and game.board[7] == game.board[3] and game.board[7] == mark):
        return True
    else:
        return False

def checkAboutToWin(Mark):
    if (game.board[2] and game.board[3] == Mark):
        return 1
    elif (game.board[4] and game.board[7] == Mark):
        return 1
    elif (game.board[5] and game.board[9] == Mark):
        return 1
    elif (game.board[1] and game.board[3] == Mark):
        return 2
    elif (game.board[8] and game.board[5] == Mark):
        return 2
    elif (game.board[1] and game.board[2] == Mark):
        return 3
    elif (game.board[9] and game.board[6] == Mark):
        return 3
    elif (game.board[7] and game.board[5] == Mark):
        return 3
    elif (game.board[1] and game.board[7] == Mark):
        return 4
    elif (game.board[5] and game.board[6] == Mark):
        return 4
    elif (game.board[4] and game.board[6] == Mark):
        return 5
    elif (game.board[9] and game.board[1] == Mark):
        return 5
    elif (game.board[7] and game.board[3] == Mark):
        return 5
    elif (game.board[8] and game.board[2] == Mark):
        return 5
    elif (game.board[4] and game.board[5] == Mark):
        return 6
    elif (game.board[9] and game.board[3] == Mark):
        return 6
    elif (game.board[4] and game.board[1] == Mark):
        return 7
    elif (game.board[8] and game.board[9] == Mark):
        return 7
    elif (game.board[5] and game.board[3] == Mark):
        return 7
    elif (game.board[2] and game.board[5] == Mark):
        return 8
    elif (game.board[9] and game.board[7] == Mark):
        return 8
    elif (game.board[7] and game.board[8] == Mark):
        return 9
    elif (game.board[1] and game.board[5] == Mark):
        return 9
    elif (game.board[3] and game.board[6] == Mark):
        return 9
    else:
        return "-" 
    

def checkDraw():
    for key in game.board.keys():
        if game.board[key] == 'N':
            return False 
    return True 

def printBoard(board):
    print(board[7] + "|" + board[4] + "|" + board[1])
    print("-+-+-")
    print(board[8] + "|" + board[5] + "|" + board[2])
    print("-+-+-")
    print(board[9] + "|" + board[6] + "|" + board[3])
    print("\n")

game.writeBox(5,"G")

printBoard(game.board)
player = int(input(""))
game.writeBox(player,"Y")

if game.getBox(1) == "Y":
    game.writeBox(3,"G")
else:
    game.writeBox(1,"G")

printBoard(game.board)
player = int(input(""))
game.writeBox(player,"Y")

win = checkAboutToWin("G")
lose = checkAboutToWin("Y")
print(win)
