import pygame
import sys

# initialize
pygame.init()

WIDTH, HEIGHT = 600, 600
AREA = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe (Utility Based Agent)")

WHITE  = pygame.Color("white")
BLACK  = pygame.Color("black")
YELLOW = pygame.Color("yellow")   
RED    = pygame.Color("red")      # X
BLUE   = pygame.Color("dodgerblue")  # O
GREEN  = pygame.Color("green")    # status text

FONT = pygame.font.SysFont(None, 48)

LINE_WIDTH = 1
GRID_X = 150
GRID_Y = 150
GRID_SIZE = 3
CELL = 100


AGENT = 'X'
HUMAN = 'O'
EMPTY = '_'

BOARD = [[EMPTY for _ in range(3)] for _ in range(3)]

GAME_OVER = False
WINNER = None

RESTART_RECT = pygame.Rect(200, 500, 200, 50)

# functions
def reset_game():
    global BOARD, GAME_OVER, WINNER
    BOARD = [[EMPTY for _ in range(3)] for _ in range(3)]
    GAME_OVER = False
    WINNER = None

def draw_grid():
    AREA.fill(BLACK)

    for i in range(0, GRID_SIZE+1):
        # vertical
        pygame.draw.line(AREA, YELLOW,(GRID_X + i*CELL, GRID_Y),(GRID_X + i*CELL, GRID_Y + GRID_SIZE*CELL),LINE_WIDTH)

        # horizontal
        pygame.draw.line(AREA, YELLOW,(GRID_X, GRID_Y + i*CELL),(GRID_X + GRID_SIZE*CELL, GRID_Y + i*CELL),LINE_WIDTH)


def draw_symbols():
   
    for r in range(3):
        for c in range(3):
            if BOARD[r][c] != EMPTY:
                color = RED if BOARD[r][c] == AGENT else BLUE
                text = FONT.render(BOARD[r][c], True, color)
                text_rect = text.get_rect(center=(GRID_X + c*CELL + CELL//2,GRID_Y + r*CELL + CELL//2))
                AREA.blit(text, text_rect)


def show_status():
    if WINNER:
        msg = f"{WINNER} WINS!"
    elif GAME_OVER:
        msg = "DRAW!"
    else:
        msg = "Your Turn (O)"

    text = FONT.render(msg, True, GREEN)

    text_rect = text.get_rect(
        center=(GRID_X + (GRID_SIZE*CELL)//2, GRID_Y - 40)
    )
    AREA.blit(text, text_rect)


def draw_restart_button():
    pygame.draw.rect(AREA, WHITE, RESTART_RECT, 2)
    text = FONT.render("RESTART", True, WHITE)
    AREA.blit(text, (RESTART_RECT.x + 25, RESTART_RECT.y + 10))

def winner(symbol):
    for i in range(3):
        if all(BOARD[i][j] == symbol for j in range(3)):
            return True
        if all(BOARD[j][i] == symbol for j in range(3)):
            return True

    if all(BOARD[i][i] == symbol for i in range(3)):
        return True
    if all(BOARD[i][2 - i] == symbol for i in range(3)):
        return True

    return False

def draw():
    return all(BOARD[r][c] != EMPTY for r in range(3) for c in range(3))


#get possible moves
def get_possible_moves():
    moves = []
    for r in range(3):
        for c in range(3):
            if BOARD[r][c] == EMPTY:
                moves.append((r,c))
    return moves

#imagine future
def simulate_board(board,r,c,symbol):
    new_board = [row[:] for row in board]
    new_board[r][c] = symbol
    return new_board

#winning check for simulate board
def is_winning(board, symbol):
    for i in range(3):
        if all(board[i][j] == symbol for j in range(3)):
            return True
        if all(board[j][i] == symbol for j in range(3)):
            return True

    if all(board[i][i] == symbol for i in range(3)):
        return True
    if all(board[i][2-i] == symbol for i in range(3)):
        return True

    return False

# calculate utility
def utility(board):
    if is_winning(board,AGENT):
        return 100
    if is_winning(board, HUMAN):
        return -100
    
    score = 0

    if board[1][1] == AGENT:
        score += 5

    lines = []

    for i in range(3):
        lines.append(board[i])
        lines.append([board[r][i] for r in range(3)])
    lines.append([board[i][i] for i in range(3)])
    lines.append([board[i][2-i] for i in range(3)])

    for line in lines:
        if line.count(AGENT) == 2 and line.count(EMPTY) == 1 :
            score += 10
        if line.count(HUMAN) == 2 and line.count(EMPTY) == 1 :
            score -= 10
    
    return score

    
#utility based agent logic
def utility_based_agent():
    best_score = -999
    best_move = None

    for r in range(3):
        for c in range(3):
            if BOARD[r][c] == EMPTY:
                temp = simulate_board(BOARD, r,c,AGENT)
                score = utility(temp)

                if score > best_score :
                    best_score = score
                    best_move = (r,c)
            
    if best_move:
        r,c = best_move
        BOARD[r][c] = AGENT
        

#MAIN LOOP 
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()

            if RESTART_RECT.collidepoint(x, y):
                reset_game()

            if not GAME_OVER:
                if (GRID_X <= x < GRID_X + GRID_SIZE*CELL and
                    GRID_Y <= y < GRID_Y + GRID_SIZE*CELL):

                    col = (x - GRID_X) // CELL
                    row = (y - GRID_Y) // CELL

                    if BOARD[row][col] == EMPTY:
                        BOARD[row][col] = HUMAN

                    if winner(HUMAN):
                        GAME_OVER = True
                        WINNER = HUMAN
                    elif draw():
                        GAME_OVER = True
                    else:
                        utility_based_agent()
                        if winner(AGENT):
                            GAME_OVER = True
                            WINNER = AGENT

    draw_grid()
    show_status()
    draw_symbols()
    draw_restart_button()
    pygame.display.update()
