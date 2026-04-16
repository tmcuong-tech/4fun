import tkinter as tk
import random
import math

# ─── CONFIG ──────────────────────────────────────────────────────────────────
CELL = 22
COLS, ROWS = 26, 22
W, H = COLS * CELL, ROWS * CELL
FPS_INIT = 120        # ms per frame (lower = faster)
FPS_MIN  = 55

# ─── PALETTE  ─────────────────────────────────────────────────────────────────
BG        = "#0a0e1a"
GRID_LINE = "#111827"
PANEL_BG  = "#060a14"

SNAKE_HEAD   = "#00ffc8"
SNAKE_BODY   = "#00c896"
SNAKE_DARK   = "#007a5e"
SNAKE_EYE    = "#0a0e1a"
SNAKE_TONGUE = "#ff4466"

FOOD_COLORS  = ["#ff4466", "#ff8c00", "#ffe600", "#cc44ff", "#44aaff"]
FOOD_GLOW    = ["#ff446688", "#ff8c0088", "#ffe60088", "#cc44ff88", "#44aaff88"]

TEXT_MAIN    = "#e0f7f0"
TEXT_DIM     = "#4a7a6a"
ACCENT       = "#00ffc8"
ACCENT2      = "#ff4466"

# ─── DIRECTIONS ───────────────────────────────────────────────────────────────
UP, DOWN, LEFT, RIGHT = (0,-1), (0,1), (-1,0), (1,0)
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}

# ─── MAIN WINDOW ──────────────────────────────────────────────────────────────
class SnakeGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🐍  NEON SNAKE")
        self.resizable(False, False)
        self.configure(bg=PANEL_BG)
        self._build_ui()
        self._new_game()
        self.bind_all("<KeyPress>", self._on_key)

    # ── UI BUILD ──────────────────────────────────────────────────────────────
    def _build_ui(self):
        # top panel
        top = tk.Frame(self, bg=PANEL_BG, pady=6)
        top.pack(fill="x")

        tk.Label(top, text="🐍  NEON SNAKE",
                 font=("Courier New", 16, "bold"),
                 fg=ACCENT, bg=PANEL_BG).pack(side="left", padx=16)

        right_frame = tk.Frame(top, bg=PANEL_BG)
        right_frame.pack(side="right", padx=16)

        tk.Label(right_frame, text="ĐIỂM", font=("Courier New", 9),
                 fg=TEXT_DIM, bg=PANEL_BG).grid(row=0, column=0, padx=(0,20))
        tk.Label(right_frame, text="CAO NHẤT", font=("Courier New", 9),
                 fg=TEXT_DIM, bg=PANEL_BG).grid(row=0, column=1)

        self.score_var = tk.StringVar(value="0")
        self.best_var  = tk.StringVar(value="0")

        tk.Label(right_frame, textvariable=self.score_var,
                 font=("Courier New", 22, "bold"),
                 fg=ACCENT, bg=PANEL_BG).grid(row=1, column=0, padx=(0,20))
        tk.Label(right_frame, textvariable=self.best_var,
                 font=("Courier New", 22, "bold"),
                 fg=ACCENT2, bg=PANEL_BG).grid(row=1, column=1)

        # canvas
        self.cv = tk.Canvas(self, width=W, height=H,
                            bg=BG, highlightthickness=2,
                            highlightbackground=ACCENT)
        self.cv.pack(padx=12, pady=(0,4))

        # bottom bar
        bot = tk.Frame(self, bg=PANEL_BG, pady=6)
        bot.pack(fill="x")
        self.hint = tk.Label(bot,
                             text="Nhấn   SPACE   để bắt đầu  •  ← ↑ → ↓  để điều khiển",
                             font=("Courier New", 10), fg=TEXT_DIM, bg=PANEL_BG)
        self.hint.pack()

    # ── GAME INIT ─────────────────────────────────────────────────────────────
    def _new_game(self):
        self.snake  = [(COLS//2, ROWS//2),
                       (COLS//2-1, ROWS//2),
                       (COLS//2-2, ROWS//2)]
        self.dir    = RIGHT
        self.next_d = RIGHT
        self.score  = 0
        self.best   = getattr(self, "best", 0)
        self.speed  = FPS_INIT
        self.alive  = False
        self.paused = False
        self.food   = None
        self.food_color_idx = 0
        self.particles = []      # [{x,y,dx,dy,life,color}]
        self.score_var.set("0")
        self.best_var.set(str(self.best))
        self._spawn_food()
        self._draw_all()
        self._overlay("NEON SNAKE", "Nhấn  SPACE  để bắt đầu", ACCENT)

    # ── FOOD ──────────────────────────────────────────────────────────────────
    def _spawn_food(self):
        empty = [(c, r) for c in range(COLS) for r in range(ROWS)
                 if (c, r) not in self.snake]
        self.food = random.choice(empty)
        self.food_color_idx = random.randint(0, len(FOOD_COLORS)-1)
        self.food_tick = 0   # for pulsing

    # ── MAIN LOOP ─────────────────────────────────────────────────────────────
    def _tick(self):
        if not self.alive or self.paused:
            return

        self.dir = self.next_d
        hx, hy = self.snake[0]
        dx, dy = self.dir
        nx, ny = hx+dx, hy+dy

        # wall / self collision
        if not (0 <= nx < COLS and 0 <= ny < ROWS) or (nx, ny) in self.snake:
            self._game_over()
            return

        self.snake.insert(0, (nx, ny))

        ate = (nx, ny) == self.food
        if ate:
            self.score += 10
            if self.score > self.best:
                self.best = self.score
            self.score_var.set(str(self.score))
            self.best_var.set(str(self.best))
            self._burst_particles(nx, ny, FOOD_COLORS[self.food_color_idx])
            self.speed = max(FPS_MIN, self.speed - 2)
            self._spawn_food()
        else:
            self.snake.pop()

        self._step_particles()
        self.food_tick += 1
        self._draw_all()
        self.after(self.speed, self._tick)

    # ── PARTICLES ─────────────────────────────────────────────────────────────
    def _burst_particles(self, cx, cy, color):
        for _ in range(18):
            angle = random.uniform(0, 2*math.pi)
            speed = random.uniform(0.8, 2.8)
            self.particles.append({
                "x": cx * CELL + CELL//2,
                "y": cy * CELL + CELL//2,
                "dx": math.cos(angle) * speed,
                "dy": math.sin(angle) * speed,
                "life": 1.0,
                "color": color,
            })

    def _step_particles(self):
        alive = []
        for p in self.particles:
            p["x"] += p["dx"]
            p["y"] += p["dy"]
            p["dy"] += 0.08   # gravity
            p["life"] -= 0.05
            if p["life"] > 0:
                alive.append(p)
        self.particles = alive

    # ── DRAW ──────────────────────────────────────────────────────────────────
    def _draw_all(self):
        cv = self.cv
        cv.delete("all")
        self._draw_grid()
        self._draw_food()
        self._draw_particles()
        self._draw_snake()

    def _draw_grid(self):
        cv = self.cv
        for c in range(0, COLS+1):
            x = c * CELL
            cv.create_line(x, 0, x, H, fill=GRID_LINE, width=1)
        for r in range(0, ROWS+1):
            y = r * CELL
            cv.create_line(0, y, W, y, fill=GRID_LINE, width=1)

    def _draw_food(self):
        if not self.food:
            return
        cv   = self.cv
        fc   = FOOD_COLORS[self.food_color_idx]
        fx, fy = self.food
        x0 = fx * CELL; y0 = fy * CELL
        cx = x0 + CELL//2; cy = y0 + CELL//2

        # pulsing glow ring
        pulse = math.sin(self.food_tick * 0.25) * 4 + 5
        cv.create_oval(cx-pulse-4, cy-pulse-4,
                       cx+pulse+4, cy+pulse+4,
                       fill="", outline=fc, width=1)

        # outer glow
        cv.create_oval(x0+2, y0+2, x0+CELL-2, y0+CELL-2,
                       fill="", outline=fc, width=2)
        # filled circle
        pad = 4
        cv.create_oval(x0+pad, y0+pad, x0+CELL-pad, y0+CELL-pad,
                       fill=fc, outline="")
        # shine dot
        cv.create_oval(cx-3, cy-4, cx, cy-1,
                       fill="white", outline="")

    def _draw_particles(self):
        cv = self.cv
        for p in self.particles:
            a   = int(p["life"] * 255)
            col = p["color"]
            r   = max(1, int(p["life"] * 5))
            x, y = p["x"], p["y"]
            cv.create_oval(x-r, y-r, x+r, y+r, fill=col, outline="")

    def _draw_snake(self):
        cv = self.cv
        n  = len(self.snake)
        for i, (sx, sy) in enumerate(self.snake):
            x0 = sx * CELL; y0 = sy * CELL
            t  = i / max(n-1, 1)           # 0 = head, 1 = tail

            # gradient body color
            if i == 0:
                fill = SNAKE_HEAD
            elif i < 3:
                fill = SNAKE_BODY
            else:
                # darken toward tail
                r1,g1,b1 = self._hex_to_rgb(SNAKE_BODY)
                r2,g2,b2 = self._hex_to_rgb(SNAKE_DARK)
                r = int(r1 + (r2-r1)*t)
                g = int(g1 + (g2-g1)*t)
                b = int(b1 + (b2-b1)*t)
                fill = f"#{r:02x}{g:02x}{b:02x}"

            pad = 1 if i > 0 else 0
            cv.create_rectangle(x0+pad+1, y0+pad+1,
                                 x0+CELL-pad-1, y0+CELL-pad-1,
                                 fill=fill, outline=BG, width=2)

            # head extras: eyes + glow
            if i == 0:
                # glow behind head
                cv.create_rectangle(x0-1, y0-1, x0+CELL+1, y0+CELL+1,
                                     fill="", outline=SNAKE_HEAD, width=1)
                self._draw_eyes(sx, sy)

    def _draw_eyes(self, sx, sy):
        cv = self.cv
        x0 = sx * CELL; y0 = sy * CELL
        dx, dy = self.dir

        if dy == -1:   # UP
            e1 = (x0+5,  y0+4)
            e2 = (x0+14, y0+4)
            t1 = (x0+5,  y0+1)
            t2 = (x0+14, y0+1)
        elif dy == 1:  # DOWN
            e1 = (x0+5,  y0+14)
            e2 = (x0+14, y0+14)
            t1 = (x0+5,  y0+18)
            t2 = (x0+14, y0+18)
        elif dx == -1: # LEFT
            e1 = (x0+4, y0+5)
            e2 = (x0+4, y0+14)
            t1 = (x0+1, y0+5)
            t2 = (x0+1, y0+14)
        else:          # RIGHT
            e1 = (x0+14, y0+5)
            e2 = (x0+14, y0+14)
            t1 = (x0+18, y0+5)
            t2 = (x0+18, y0+14)

        for ex, ey in (e1, e2):
            cv.create_oval(ex-3, ey-3, ex+3, ey+3,
                           fill=SNAKE_EYE, outline=SNAKE_HEAD, width=1)
            cv.create_oval(ex-1, ey-1, ex+1, ey+1,
                           fill="white", outline="")

        # tongue flicker
        if self.food_tick % 6 < 3:
            for tx, ty in (t1, t2):
                cv.create_line(
                    x0+CELL//2, y0+CELL//2,
                    tx, ty,
                    fill=SNAKE_TONGUE, width=2
                )

    # ── OVERLAY ───────────────────────────────────────────────────────────────
    def _overlay(self, title, subtitle, color=ACCENT):
        cv = self.cv
        # dark background (stipple for semi-transparency effect)
        cv.create_rectangle(W//2-175, H//2-75, W//2+175, H//2+75,
                             fill=BG, outline="", width=0)
        cv.create_rectangle(W//2-175, H//2-75, W//2+175, H//2+75,
                             fill="#060a14", outline="", stipple="gray50")
        # border (double line for neon glow feel)
        cv.create_rectangle(W//2-174, H//2-74, W//2+174, H//2+74,
                             fill="", outline=color, width=1)
        cv.create_rectangle(W//2-170, H//2-70, W//2+170, H//2+70,
                             fill="", outline=color, width=2)
        cv.create_text(W//2, H//2-24,
                       text=title, fill=color,
                       font=("Courier New", 26, "bold"))
        cv.create_text(W//2, H//2+20,
                       text=subtitle, fill=TEXT_MAIN,
                       font=("Courier New", 11))

    # ── GAME OVER ─────────────────────────────────────────────────────────────
    def _game_over(self):
        self.alive = False
        self._draw_all()
        self._overlay(f"  GAME OVER  ",
                      f"Điểm: {self.score}   •   Nhấn SPACE để chơi lại",
                      ACCENT2)
        self.hint.config(text="Nhấn  SPACE  để chơi lại")

    # ── INPUT ─────────────────────────────────────────────────────────────────
    def _on_key(self, e):
        k = e.keysym
        DIR_MAP = {"Up": UP, "Down": DOWN, "Left": LEFT, "Right": RIGHT,
                   "w": UP,  "s": DOWN,   "a": LEFT,  "d": RIGHT}
        if k == "space":
            if not self.alive:
                self._new_game()
                self.alive = True
                self.hint.config(text="← ↑ → ↓  hoặc  W A S D  để điều khiển  •  P  tạm dừng")
                self._tick()
            elif self.paused:
                self.paused = False
                self._tick()
            else:
                self.paused = True
                self._overlay("TẠM DỪNG", "Nhấn SPACE để tiếp tục", ACCENT)
        elif k == "p":
            if self.alive:
                self.paused = not self.paused
                if self.paused:
                    self._overlay("TẠM DỪNG", "Nhấn P hoặc SPACE để tiếp tục", ACCENT)
                else:
                    self._tick()
        elif k in DIR_MAP:
            nd = DIR_MAP[k]
            if nd != OPPOSITE.get(self.dir, None):
                self.next_d = nd

    # ── UTILS ─────────────────────────────────────────────────────────────────
    @staticmethod
    def _hex_to_rgb(h):
        h = h.lstrip("#")
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


if __name__ == "__main__":
    app = SnakeGame()
    app.mainloop()
