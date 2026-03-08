import tkinter as tk
from tkinter import messagebox

# ── Constants ──────────────────────────────────────────────────────────────────
LIGHT  = "#F0D9B5"
DARK   = "#B58863"
SELECT = "#7FC97F"
MOVE   = "#CDD16E"
CHECK  = "#FF6B6B"

UNICODE = {
    "wK": "♔", "wQ": "♕", "wR": "♖", "wB": "♗", "wN": "♘", "wP": "♙",
    "bK": "♚", "bQ": "♛", "bR": "♜", "bB": "♝", "bN": "♞", "bP": "♟",
}

# ── Initial board setup ────────────────────────────────────────────────────────
def initial_board():
    b = [[None]*8 for _ in range(8)]
    order = ["R","N","B","Q","K","B","N","R"]
    for c in range(8):
        b[0][c] = "b"+order[c]
        b[1][c] = "bP"
        b[6][c] = "wP"
        b[7][c] = "w"+order[c]
    return b

# ── Move generation helpers ────────────────────────────────────────────────────
def color(piece):
    return piece[0] if piece else None

def on_board(r, c):
    return 0 <= r < 8 and 0 <= c < 8

def enemy(piece, side):
    return piece is not None and color(piece) != side

def raw_moves(board, r, c):
    """Return list of (tr, tc) squares this piece can physically reach (ignoring check)."""
    piece = board[r][c]
    if piece is None:
        return []
    side, kind = piece[0], piece[1]
    moves = []

    def slide(dirs):
        for dr, dc in dirs:
            nr, nc = r+dr, c+dc
            while on_board(nr, nc):
                if board[nr][nc] is None:
                    moves.append((nr, nc))
                else:
                    if enemy(board[nr][nc], side):
                        moves.append((nr, nc))
                    break
                nr += dr; nc += dc

    def step(dirs):
        for dr, dc in dirs:
            nr, nc = r+dr, c+dc
            if on_board(nr, nc) and (board[nr][nc] is None or enemy(board[nr][nc], side)):
                moves.append((nr, nc))

    if kind == "P":
        direction = -1 if side == "w" else 1
        start_row  =  6 if side == "w" else 1
        nr = r + direction
        if on_board(nr, c) and board[nr][c] is None:
            moves.append((nr, c))
            if r == start_row and board[r+2*direction][c] is None:
                moves.append((r+2*direction, c))
        for dc in (-1, 1):
            if on_board(nr, c+dc) and enemy(board[nr][c+dc], side):
                moves.append((nr, c+dc))

    elif kind == "N":
        step([(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)])
    elif kind == "B":
        slide([(-1,-1),(-1,1),(1,-1),(1,1)])
    elif kind == "R":
        slide([(-1,0),(1,0),(0,-1),(0,1)])
    elif kind == "Q":
        slide([(-1,-1),(-1,1),(1,-1),(1,1),(-1,0),(1,0),(0,-1),(0,1)])
    elif kind == "K":
        step([(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)])

    return moves

def find_king(board, side):
    for r in range(8):
        for c in range(8):
            if board[r][c] == side+"K":
                return r, c

def is_in_check(board, side):
    kr, kc = find_king(board, side)
    opp = "b" if side == "w" else "w"
    for r in range(8):
        for c in range(8):
            if color(board[r][c]) == opp:
                if (kr, kc) in raw_moves(board, r, c):
                    return True
    return False

def apply_move(board, fr, fc, tr, tc):
    import copy
    nb = copy.deepcopy(board)
    nb[tr][tc] = nb[fr][fc]
    nb[fr][fc] = None
    # Pawn promotion
    if nb[tr][tc] and nb[tr][tc][1] == "P":
        if (nb[tr][tc][0] == "w" and tr == 0) or (nb[tr][tc][0] == "b" and tr == 7):
            nb[tr][tc] = nb[tr][tc][0] + "Q"
    return nb

def legal_moves(board, r, c):
    side = color(board[r][c])
    result = []
    for tr, tc in raw_moves(board, r, c):
        nb = apply_move(board, r, c, tr, tc)
        if not is_in_check(nb, side):
            result.append((tr, tc))
    return result

def all_legal_moves(board, side):
    moves = []
    for r in range(8):
        for c in range(8):
            if color(board[r][c]) == side:
                for mv in legal_moves(board, r, c):
                    moves.append((r, c, mv[0], mv[1]))
    return moves

# ── GUI ────────────────────────────────────────────────────────────────────────
class ChessApp:
    def __init__(self, root):
        self.root = root
        self.root.title("♟  Python Chess")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a1a2e")

        self.cell = 75
        self.board    = initial_board()
        self.turn     = "w"
        self.selected = None      # (r, c) of selected square
        self.highlights = []      # legal-move target squares

        self._build_ui()
        self.draw()

    # ── UI construction ──────────────────────────────────────────────────────
    def _build_ui(self):
        top = tk.Frame(self.root, bg="#1a1a2e", pady=8)
        top.pack()
        tk.Label(top, text="♟  PYTHON CHESS", font=("Helvetica", 18, "bold"),
                 fg="#e0c97f", bg="#1a1a2e").pack()

        mid = tk.Frame(self.root, bg="#1a1a2e")
        mid.pack(padx=16, pady=4)

        # rank labels left
        lf = tk.Frame(mid, bg="#1a1a2e")
        lf.pack(side=tk.LEFT, padx=(0,4))
        for i in range(8):
            tk.Label(lf, text=str(8-i), width=1, font=("Helvetica",11),
                     fg="#aaaaaa", bg="#1a1a2e").pack(pady=self.cell//2-8)

        board_frame = tk.Frame(mid, bg="#1a1a2e")
        board_frame.pack(side=tk.LEFT)

        size = self.cell * 8
        self.canvas = tk.Canvas(board_frame, width=size, height=size,
                                highlightthickness=3, highlightbackground="#e0c97f")
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_click)

        # file labels bottom
        bf = tk.Frame(self.root, bg="#1a1a2e")
        bf.pack()
        for lbl in "abcdefgh":
            tk.Label(bf, text=lbl, width=self.cell//14+3, font=("Helvetica",11),
                     fg="#aaaaaa", bg="#1a1a2e").pack(side=tk.LEFT)

        # Status bar
        self.status_var = tk.StringVar(value="White's turn")
        tk.Label(self.root, textvariable=self.status_var,
                 font=("Helvetica", 13, "bold"), fg="#e0c97f", bg="#1a1a2e",
                 pady=6).pack()

        # Buttons
        btn_frame = tk.Frame(self.root, bg="#1a1a2e", pady=8)
        btn_frame.pack()
        for txt, cmd in [("New Game", self.new_game), ("Quit", self.root.quit)]:
            tk.Button(btn_frame, text=txt, command=cmd,
                      font=("Helvetica", 11, "bold"), bg="#e0c97f", fg="#1a1a2e",
                      relief=tk.FLAT, padx=16, pady=4, cursor="hand2").pack(side=tk.LEFT, padx=6)

    # ── Drawing ──────────────────────────────────────────────────────────────
    def draw(self):
        self.canvas.delete("all")
        c = self.cell
        in_check_king = None
        if is_in_check(self.board, self.turn):
            in_check_king = find_king(self.board, self.turn)

        for r in range(8):
            for col in range(8):
                x1, y1 = col*c, r*c
                x2, y2 = x1+c, y1+c

                # Square colour
                sq = LIGHT if (r+col) % 2 == 0 else DARK
                if self.selected == (r, col):
                    sq = SELECT
                elif (r, col) in self.highlights:
                    sq = MOVE
                elif in_check_king == (r, col):
                    sq = CHECK

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=sq, outline="")

                # Dot for legal-move target
                if (r, col) in self.highlights and self.board[r][col] is None:
                    cx, cy = x1+c//2, y1+c//2
                    rad = c//8
                    self.canvas.create_oval(cx-rad, cy-rad, cx+rad, cy+rad,
                                            fill="#555555", outline="")

                # Piece
                piece = self.board[r][col]
                if piece:
                    self.canvas.create_text(
                        x1+c//2, y1+c//2,
                        text=UNICODE[piece],
                        font=("Segoe UI Symbol", int(c*0.6)),
                        fill="#ffffff" if piece[0]=="w" else "#111111"
                    )

    # ── Interaction ──────────────────────────────────────────────────────────
    def on_click(self, event):
        c = self.cell
        col = event.x // c
        row = event.y // c
        if not (0 <= row < 8 and 0 <= col < 8):
            return

        piece = self.board[row][col]

        if self.selected is None:
            # Select a piece
            if piece and color(piece) == self.turn:
                self.selected   = (row, col)
                self.highlights = legal_moves(self.board, row, col)
        else:
            sr, sc = self.selected
            if (row, col) in self.highlights:
                # Execute move
                self.board = apply_move(self.board, sr, sc, row, col)
                self.selected   = None
                self.highlights = []
                self.turn = "b" if self.turn == "w" else "w"
                self._check_game_over()
            elif piece and color(piece) == self.turn:
                # Re-select
                self.selected   = (row, col)
                self.highlights = legal_moves(self.board, row, col)
            else:
                self.selected   = None
                self.highlights = []

        self.draw()
        self._update_status()

    def _update_status(self):
        name = "White" if self.turn == "w" else "Black"
        if is_in_check(self.board, self.turn):
            self.status_var.set(f"⚠  {name} is in CHECK!")
        else:
            self.status_var.set(f"{name}'s turn")

    def _check_game_over(self):
        moves = all_legal_moves(self.board, self.turn)
        name  = "White" if self.turn == "w" else "Black"
        opp   = "Black" if self.turn == "w" else "White"
        if not moves:
            if is_in_check(self.board, self.turn):
                self.draw()
                messagebox.showinfo("Checkmate! 🏆", f"Checkmate!  {opp} wins!")
            else:
                self.draw()
                messagebox.showinfo("Stalemate 🤝", "Stalemate!  It's a draw!")
            self.new_game()

    def new_game(self):
        self.board      = initial_board()
        self.turn       = "w"
        self.selected   = None
        self.highlights = []
        self.status_var.set("White's turn")
        self.draw()

# ── Entry point ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app  = ChessApp(root)
    root.mainloop()