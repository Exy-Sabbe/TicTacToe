import random
import copy
from tilestate import TileState

def CanWin(boardState, state):
    # Check in all 8 possible locations for a tic tac toe if
    # 2 tiles are state and the last one is
    # TileState.Empty. If found, return the empty spot.
    # If not found, return None

    # Row 1
    if boardState[0][0] == state and boardState[0][1] == state and boardState[0][2] == TileState.Empty:
        return (0, 2)
    if boardState[0][0] == state and boardState[0][1] == TileState.Empty and boardState[0][2] == state:
        return (0, 1)
    if boardState[0][0] == TileState.Empty and boardState[0][1] == state and boardState[0][2] == state:
        return (0, 0)
    # Row 2
    if boardState[1][0] == state and boardState[1][1] == state and boardState[1][2] == TileState.Empty:
        return (1, 2)
    if boardState[1][0] == state and boardState[1][1] == TileState.Empty and boardState[1][2] == state:
        return (1, 1)
    if boardState[1][0] == TileState.Empty and boardState[1][1] == state and boardState[1][2] == state:
        return (1, 0)
    # Row 3
    if boardState[2][0] == state and boardState[2][1] == state and boardState[2][2] == TileState.Empty:
        return (2, 2)
    if boardState[2][0] == state and boardState[2][1] == TileState.Empty and boardState[2][2] == state:
        return (2, 1)
    if boardState[2][0] == TileState.Empty and boardState[2][1] == state and boardState[2][2] == state:
        return (2, 0)

    # Col 1
    if boardState[0][0] == state and boardState[1][0] == state and boardState[2][0] == TileState.Empty:
        return (2, 0)
    if boardState[0][0] == state and boardState[1][0] == TileState.Empty and boardState[2][0] == state:
        return (1, 0)
    if boardState[0][0] == TileState.Empty and boardState[1][0] == state and boardState[2][0] == state:
        return (0, 0)
    # Col 2
    if boardState[0][1] == state and boardState[1][1] == state and boardState[2][1] == TileState.Empty:
        return (2, 1)
    if boardState[0][1] == state and boardState[1][1] == TileState.Empty and boardState[2][1] == state:
        return (1, 1)
    if boardState[0][1] == TileState.Empty and boardState[1][1] == state and boardState[2][1] == state:
        return (0, 1)
    # Col 3
    if boardState[0][2] == state and boardState[1][2] == state and boardState[2][2] == TileState.Empty:
        return (2, 2)
    if boardState[0][2] == state and boardState[1][2] == TileState.Empty and boardState[2][2] == state:
        return (1, 2)
    if boardState[0][2] == TileState.Empty and boardState[1][2] == state and boardState[2][2] == state:
        return (0, 2)

    # Diag 1
    if boardState[0][0] == state and boardState[1][1] == state and boardState[2][2] == TileState.Empty:
        return (2, 2)
    if boardState[0][0] == state and boardState[1][1] == TileState.Empty and boardState[2][2] == state:
        return (1, 1)
    if boardState[0][0] == TileState.Empty and boardState[1][1] == state and boardState[2][2] == state:
        return (0, 0)
    # Diag 2
    if boardState[2][0] == state and boardState[1][1] == state and boardState[0][2] == TileState.Empty:
        return (0, 2)
    if boardState[2][0] == state and boardState[1][1] == TileState.Empty and boardState[0][2] == state:
        return (1, 1)
    if boardState[2][0] == TileState.Empty and boardState[1][1] == state and boardState[0][2] == state:
        return (2, 0)
    return None

def CountComputerWins(boardState):
    amount = 0
    for row in range(len(boardState)):
        if boardState[row][0] == TileState.Computer and boardState[row][1] == TileState.Computer and boardState[row][2] == TileState.Computer:
            amount += 1
    for col in range(len(boardState)):
        if boardState[0][col] == TileState.Computer and boardState[1][col] == TileState.Computer and boardState[2][col] == TileState.Computer:
            amount += 1
    if boardState[0][0] == TileState.Computer and boardState[1][1] == TileState.Computer and boardState[2][2] == TileState.Computer:
        amount += 1
    if boardState[2][0] == TileState.Computer and boardState[1][1] == TileState.Computer and boardState[0][2] == TileState.Computer:
        amount += 1
    return amount

def CanMakeDouble(boardState):
    # Try to put a computer move in every single empty spot, 
    # If the computer now has 2 ways to win, return that move
    # If such a square cannot be found, return None
    emptySquares = []
    for row in range(len(boardState)):
        for col in range(len(boardState[row])):
            if boardState[row][col] == TileState.Empty:
                emptySquares.append((row, col))

    for move in emptySquares:
        boardState[move[0]][move[1]] = TileState.Computer
        if (CountComputerWins(boardState) >= 2):
            return move
        boardState[move[0]][move[1]] = TileState.Empty

    return None

def OrderOfMoves(boardState):
    # Take center if possible
    if boardState[1][1] == TileState.Empty:
        return (1, 1)
    
    # Take opposite corner if possible
    if boardState[0][0] == TileState.Player and boardState[2][2] == TileState.Empty:
        return (2, 2)
    if boardState[2][2] == TileState.Player and boardState[0][0] == TileState.Empty:
        return (0, 0)
    if boardState[0][2] == TileState.Player and boardState[2][0] == TileState.Empty:
        return (2, 0)
    if boardState[2][0] == TileState.Player and boardState[0][2] == TileState.Empty:
        return (0, 2)

    # Take empty corner
    availableCorners = []
    if boardState[0][0] == TileState.Empty:
        availableCorners.append((0, 0))
    if boardState[2][2] == TileState.Empty:
        availableCorners.append((2, 2))
    if boardState[0][2] == TileState.Empty:
        availableCorners.append((0, 2))
    if boardState[2][0] == TileState.Empty:
        availableCorners.append((2, 0))
    if len(availableCorners) != 0:
        randMove = random.randint(0, len(availableCorners) - 1)
        return availableCorners[randMove]

    # Take empty side
    availableSides = []
    if boardState[1][0] == TileState.Empty:
        availableSides.append((1, 0))
    if boardState[0][1] == TileState.Empty:
        availableSides.append((0, 1))
    if boardState[2][1] == TileState.Empty:
        availableSides.append((2, 1))
    if boardState[1][2] == TileState.Empty:
        availableSides.append((1, 2))
    if len(availableSides) != 0:
        randMove = random.randint(0, len(availableSides) - 1)
        return availableSides[randMove]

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

    move = CanWin(copiedBoard, TileState.Computer)
    if move != None:
        return move

    move = CanWin(copiedBoard, TileState.Player)
    if move != None:
        return move

    move = CanMakeDouble(copiedBoard)
    if move != None:
        return move

    move = OrderOfMoves(copiedBoard)
    if move != None:
        return move

    return GetRandomEmpty(copiedBoard)