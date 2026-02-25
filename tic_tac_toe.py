theboard = {
    'top-L':' ','top-M':' ','top-R': ' ',
    'mid-L':' ','mid-M': ' ','mid-R': ' ',
    'low-L':' ','low-M':' ','low-R': ' '
}

def printboard(board):
    print(board['top-L'] + '|' + board['top-M'] + '|'+ board['top-R'])
    print('-+-+-')
    print(board['mid-L'] + '|' + board['mid-M'] + '|'+ board['mid-R'])
    print('-+-+-')
    print(board['low-L'] + '|' + board['low-M'] + '|'+ board['low-R'])

turn = 'X' #starting eith X

for  i in range(9):
    printboard(theboard)
    print("turn for" + turn + " move on which sapce?")
    move = input() #input are top-L, top-M, top-R, mid-L, mid-M, mid-R, low-L, low-M, low-R
    theboard[move] = turn   #'mid-M': 'X'
    if turn == 'X':
        turn = 'O'
    else:
        turn = 'X'  
