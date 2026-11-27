import random
import tkinter as tk

# ---------- configuration ----------
CELL = 20
COLS = ROWS = 24
WIDTH, HEIGHT = COLS * CELL, ROWS * CELL
TICK_MS = 110

BG, GRID = "#101418", "#1b2028"
HEAD, BODY = "#7ee787", "#3fb950"
FOOD, TEXT = "#f85149", "#f0f6fc"


class Snake:
    def __init__(self, root):
        self.root = root
        root.title("Snake")
        root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                                bg=BG, highlightthickness=0)
        self.canvas.pack()

        self.label = tk.Label(root, text="Score: 0", anchor="w",
                              padx=8, pady=4, bg=BG, fg=TEXT,
                              font=("TkDefaultFont", 11))
        self.label.pack(fill="x")

        self.after_id = None
        self._draw_grid()
        self._bind_keys()
        self.new_game()

    # ---------- setup ----------
    def _bind_keys(self):
        for keys, d in ((("<Up>", "w"), (0, -1)),
                        (("<Down>", "s"), (0, 1)),
                        (("<Left>", "a"), (-1, 0)),
                        (("<Right>", "d"), (1, 0))):
            for k in keys:
                self.root.bind(k, lambda _e, d=d: self.turn(*d))
        self.root.bind("<space>", lambda _e: self.restart())

    def _draw_grid(self):
        for x in range(1, COLS):
            self.canvas.create_line(x * CELL, 0, x * CELL, HEIGHT, fill=GRID)
        for y in range(1, ROWS):
            self.canvas.create_line(0, y * CELL, WIDTH, y * CELL, fill=GRID)

    def new_game(self):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        cx, cy = COLS // 2, ROWS // 2
        self.snake = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0
        self.game_over = False
        self.food = None
        self._place_food()
        self.label.config(text="Score: 0")
        self._tick()

    def restart(self):
        if self.game_over:
            self.new_game()

    # ---------- game logic ----------
    def turn(self, dx, dy):
        if self.game_over:
            return
        if (dx, dy) == (-self.direction[0], -self.direction[1]):
            return  # no 180° turns
        self.next_direction = (dx, dy)

    def _place_food(self):
        free = [(x, y) for x in range(COLS) for y in range(ROWS)
                if (x, y) not in self.snake]
        if not free:
            return False
        self.food = random.choice(free)
        return True

    def _tick(self):
        if self.game_over:
            return

        self.direction = self.next_direction
        hx, hy = self.snake[0]
        dx, dy = self.direction
        head = (hx + dx, hy + dy)

        if not (0 <= head[0] < COLS and 0 <= head[1] < ROWS):
            return self._end_game("You hit the wall!")
        if head in self.snake[:-1]:
            return self._end_game("You bit yourself!")

        self.snake.insert(0, head)
        if head == self.food:
            self.score += 1
            self.label.config(text=f"Score: {self.score}")
            if not self._place_food():
                return self._end_game("You win!")
        else:
            self.snake.pop()

        self._draw()
        self.after_id = self.root.after(TICK_MS, self._tick)

    # ---------- drawing ----------
    def _draw(self):
        c = self.canvas
        c.delete("dyn")

        fx, fy = self.food
        c.create_oval(fx * CELL + 4, fy * CELL + 4,
                      (fx + 1) * CELL - 4, (fy + 1) * CELL - 4,
                      fill=FOOD, outline="", tags="dyn")

        for i, (x, y) in enumerate(self.snake):
            c.create_rectangle(x * CELL + 1, y * CELL + 1,
                               (x + 1) * CELL - 1, (y + 1) * CELL - 1,
                               fill=HEAD if i == 0 else BODY,
                               outline="", tags="dyn")

    def _end_game(self, message):
        self.game_over = True
        self._draw()
        c = self.canvas
        c.create_rectangle(0, HEIGHT // 2 - 58, WIDTH, HEIGHT // 2 + 58,
                           fill="#0d1117", outline="", tags="dyn")
        c.create_text(WIDTH // 2, HEIGHT // 2 - 16, text=message,
                      fill=TEXT, font=("TkDefaultFont", 16, "bold"),
                      tags="dyn")
        c.create_text(WIDTH // 2, HEIGHT // 2 + 18,
                      text="Press Space to play again",
                      fill="#8b949e", font=("TkDefaultFont", 11),
                      tags="dyn")


if __name__ == "__main__":
    root = tk.Tk()
    Snake(root)
    root.mainloop()
    