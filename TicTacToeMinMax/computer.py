import random
import copy
from tilestate import TileState

def GetPossibleMoves(boardState):
    possibleMoves = []
    for row in range(len(boardState)):
        for col in range(len(boardState[row])):
            if boardState[row][col] == TileState.Empty:
                possibleMoves.append((row, col))
    return possibleMoves

def DetermineWinner(boardState, isMaximizingPlayer):
    state = TileState.Computer
    if isMaximizingPlayer:
        state = TileState.Player

    for row in range(len(boardState)):
        for col in range(len(boardState[row])):
            if boardState[row][col] != state:
                break
            if col == len(boardState) - 1:
                return state

    for row in range(len(boardState)):
        for col in range(len(boardState[row])):
            if boardState[col][row] != state:
                break
            if col == len(boardState) - 1:
                return state

    for i in range(len(boardState)):
        if boardState[i][i] != state:
            break
        if i == len(boardState) - 1:
            return state

    for i in range(len(boardState)):
        if boardState[i][len(boardState) - 1 - i] != state:
            break
        if i == len(boardState) - 1:
            return state

    for row in range(len(boardState)):
        for col in range(len(boardState[row])):
            if boardState[row][col] == TileState.Empty:
                return None

    return TileState.Empty

def DecideMove(board):
    best_score = float('-inf')
    best_move = None

    copiedBoard = copy.deepcopy(board.GetBoardState())

    moves = GetPossibleMoves(copiedBoard)

    for move in moves:
        copiedBoard[move[0]][move[1]] = TileState.Computer
        score = MiniMax(copiedBoard, 0, False)
        copiedBoard[move[0]][move[1]] = TileState.Empty
        if score > best_score:
            best_score = score
            best_move = move

    return best_move

def MiniMax(boardState, depth, isMaximizingPlayer):
    winner = DetermineWinner(boardState, isMaximizingPlayer)
    if winner == TileState.Computer:
        return 1
    elif winner == TileState.Player:
        return -1
    elif winner == TileState.Empty:
        return 0

    moves = GetPossibleMoves(boardState)

    if isMaximizingPlayer:
        bestScore = float('-inf')
        for move in moves:
            boardState[move[0]][move[1]] = TileState.Computer
            score = MiniMax(boardState, depth + 1, False)
            boardState[move[0]][move[1]] = TileState.Empty
            bestScore = max(score, bestScore)
        return bestScore

    else:
        bestScore = float('inf')
        for move in moves:
            boardState[move[0]][move[1]] = TileState.Player
            score = MiniMax(boardState, depth + 1, True)
            boardState[move[0]][move[1]] = TileState.Empty
            bestScore = min(score, bestScore)
        return bestScore