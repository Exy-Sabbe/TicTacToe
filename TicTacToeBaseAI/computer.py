import random
import copy
from tilestate import TileState

def CanComputerWin(boardState):
    return None

def CanPlayerWin(boardState):
    return None

def CanMakeDouble(boardState):
    return None

def CanPlayerMakeDouble(boardState):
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

    move = CanPlayerMakeDouble(copiedBoard)
    if move != None:
        return move

    return GetRandomEmpty(copiedBoard)