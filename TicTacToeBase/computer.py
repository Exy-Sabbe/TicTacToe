import random
import copy
from tilestate import TileState

def CanComputerWin(boardState):
    # Check in all 8 possible locations for a tic tac toe if
    # 2 tiles are TileState.Computer and the last one is
    # TileState.Empty. If found, return the empty spot.
    # If not found, return None
    return None

def CanPlayerWin(boardState):
    # Check in all 8 possible locations for a tic tac toe if
    # 2 tiles are TileState.Player and the last one is
    # TileState.Empty. If found, return the empty spot.
    # If not found, return None
    return None

def CanMakeDouble(boardState):
    # Try to put a computer move in every single empty spot, 
    # If the computer now has 2 ways to win, return that move
    # If such a square cannot be found, return None
    return None

def OrderOfMoves(boardState):
    # Take center if possible
    
    
    # Take opposite corner if possible


    # Take empty corner


    # Take empty side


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

    move = CanComputerWin(copiedBoard)
    if move != None:
        return move

    move = CanPlayerWin(copiedBoard)
    if move != None:
        return move

    move = CanMakeDouble(copiedBoard)
    if move != None:
        return move

    move = OrderOfMoves(copiedBoard)
    if move != None:
        return move

    return GetRandomEmpty(copiedBoard)