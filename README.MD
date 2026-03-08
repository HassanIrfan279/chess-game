# ♟ Python Chess

A fully playable two-player chess game built with Python and Tkinter — no external dependencies required.

---

## 📋 Requirements

- Python 3.x (Tkinter is included in the standard library)
- No pip installs needed

---

## 🚀 How to Run

```bash
python chess_game.py
```

---

## 🎮 How to Play

1. **Select a piece** — Click on any of your pieces (White goes first).
2. **See legal moves** — Green dots appear on all squares the piece can legally move to.
3. **Move** — Click a highlighted square to move your piece there.
4. **Re-select** — Click a different friendly piece to change your selection.
5. **Take turns** — Players alternate: White → Black → White…

---

## ✅ Features

### Gameplay
| Feature | Details |
|---|---|
| All 6 piece types | King, Queen, Rook, Bishop, Knight, Pawn |
| Legal move validation | Pieces cannot move into or through check |
| Check detection | King square turns red when in check |
| Checkmate detection | Game ends with a winner popup |
| Stalemate detection | Game ends with a draw popup |
| Pawn promotion | Pawns auto-promote to Queen upon reaching the back rank |

### Interface
| Feature | Details |
|---|---|
| Unicode pieces | Crisp chess symbols rendered on a classic board |
| Legal move hints | Green dots show where the selected piece can move |
| Status bar | Shows whose turn it is and check warnings |
| New Game button | Instantly resets the board |

---

## 📁 File Structure

```
chess_game.py   ← single-file app, run this
README.md       ← this file
```

---

## 🕹 Controls

| Action | How |
|---|---|
| Select piece | Left-click your piece |
| Move piece | Left-click a highlighted (green dot) square |
| Re-select | Left-click a different friendly piece |
| New game | Click the **New Game** button |
| Quit | Click the **Quit** button |

---

## ⚠️ Current Limitations

- **Two-player only** — no AI opponent
- No castling (King-side / Queen-side)
- No en passant
- Pawn always promotes to Queen (no choice)
- No move history or undo

---

## 🛠 Built With

- **Python 3** — core language
- **Tkinter** — GUI framework (built into Python)
- **Unicode chess symbols** — rendered natively via Tkinter canvas

---

## 📜 License

Free to use and modify for personal and educational purposes.
