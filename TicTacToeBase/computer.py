import random
import copy
from tilestate import TileState

def FindWinningMoves(boardState, state):
    # Check in all 8 possible locations for a tic tac toe if
    # 2 tiles are state and the last one is
    # TileState.Empty. If found, add the move to winningMoves.
    # In the end, return all winning moves
    winningMoves = []
    return winningMoves

def CanMakeDouble(boardState):
    # Try to put a computer move in every single empty spot, 
    # If the computer now has 2 (or more) ways to win, return that move
    # Use the FindWinningMoves(...) function to check how many ways the computer can win
    # If such a square cannot be found, return None
    return None

def OrderOfMoves(boardState):
    # Take center if possible
    
    
    # Take opposite corner if possible
    # Aka if the player has a corner and the opposite one is empty, take that one


    # Take random empty corner


    # Take random empty side


    # Should not be possible, but just in case
    return None

def GetRandomEmpty(boardState):
    moves = []
    for row in range(len(boardState)):
        for col in range(len(boardState[row])):
            if boardState[row][col] == TileState.Empty:
                moves.append((row, col))
    randMove = random.randint(0, len(moves) - 1)
    return moves[randMove]

def DecideMove(board):
    copiedBoard = copy.deepcopy(board.GetBoardState())

    winningComputerMoves = FindWinningMoves(copiedBoard, TileState.Computer)
    if len(winningComputerMoves) >= 1:
        return winningComputerMoves[random.randint(0, len(winningComputerMoves) - 1)]

    winningPlayerMoves = FindWinningMoves(copiedBoard, TileState.Player)
    if len(winningPlayerMoves) >= 1:
        return winningPlayerMoves[random.randint(0, len(winningPlayerMoves) - 1)]

    move = CanMakeDouble(copiedBoard)
    if move != None:
        return move

    move = OrderOfMoves(copiedBoard)
    if move != None:
        return move

    return GetRandomEmpty(copiedBoard)