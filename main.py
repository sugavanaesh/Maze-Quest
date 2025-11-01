# ---- IMPORTS -----
# please ensure customtkinter is installed: pip install customtkinter
# please ensure tkinter is installed (usually included with Python)
# to run: python main.py
import time
import customtkinter as ctk
from tkinter import messagebox
from game import Maze_Game
from user import login_user, register_user
from scores import save_score, get_sorted_scores

# ---- CONSTANTS -----
CELL_SIZE = 30
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class Maze_App:
    #---- INIT -----
    def __init__(self, root: ctk.CTk):
        self.root = root
        self.root.title("Maze Explorer")
        self.root.geometry("700x650")
        self.root.resizable(False, False)
        self.username = None
        self.start_time = None
        self.game = None
        self.canvas = None

        self.show_login()

    # ----- utils -----
    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def calc_score(self, t):
        base = 1000
        return max(
            base
            - self.game.moves * 5
            - self.game.wall_hits * 20
            + max(0, 300 - int(t * 10)),
            0
        )

    # ----- LOGIN -----
    def show_login(self):
        self.clear()
        card = ctk.CTkFrame(self.root, corner_radius=16)
        card.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(card, text="🧭 Maze Quest",
                     font=ctk.CTkFont(size=22, weight="bold")).pack(pady=(20,4))
        ctk.CTkLabel(card, text="Login or Register to play",
                     font=ctk.CTkFont(size=12)).pack(pady=(0,20))

        # username & password
        ctk.CTkLabel(card, text="Username",
                     font=ctk.CTkFont(size=13, weight="bold")).pack(anchor="w", padx=20)
        username_entry = ctk.CTkEntry(card, width=220)
        username_entry.pack(padx=20, pady=(0,15))

        ctk.CTkLabel(card, text="Password",
                     font=ctk.CTkFont(size=13, weight="bold")).pack(anchor="w", padx=20)
        password_entry = ctk.CTkEntry(card, show="*", width=220)
        password_entry.pack(padx=20, pady=(0,20))

        # login & register buttons
        def do_login():
            u, p = username_entry.get(), password_entry.get()
            ok, msg = login_user(u, p)
            if ok:
                self.username = u
                self.show_menu()
            else:
                messagebox.showerror("Login Failed", msg)

        def do_register():
            u, p = username_entry.get(), password_entry.get()
            ok, msg = register_user(u, p)
            messagebox.showinfo("Register", msg)

        ctk.CTkButton(card, text="▶ Login", command=do_login, width=200).pack(pady=6)
        ctk.CTkButton(card, text="✚ Register", command=do_register, width=200).pack(pady=6)
        ctk.CTkButton(card, text="❌ Exit", command=self.root.destroy,
                      fg_color="#444", hover_color="#333", width=200).pack(pady=(15,20))

    # ----- MENU -----
    def show_menu(self):
        self.clear()

        head = ctk.CTkFrame(self.root, corner_radius=16)
        head.pack(padx=20, pady=(20,10), fill="x")
        ctk.CTkLabel(head, text=f"Welcome, {self.username} 👋",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=20, pady=(20,4))
        ctk.CTkLabel(head, text="Choose your next action",
                     font=ctk.CTkFont(size=13)).pack(anchor="w", padx=20, pady=(0,20))

        box = ctk.CTkFrame(self.root, corner_radius=16)
        box.pack(padx=20, pady=10, fill="x")

        # Menu Buttons
        ctk.CTkButton(box, text="🎮 Play Game", command=self.start_game).pack(padx=20, pady=10)
        ctk.CTkButton(box, text="🏆 Leaderboard", command=self.show_leaderboard).pack(padx=20, pady=10)
        ctk.CTkButton(box, text="🚪 Logout", command=self.show_login).pack(padx=20, pady=10)
        ctk.CTkButton(box, text="❌ Exit", command=self.root.destroy,
                      fg_color="#444", hover_color="#333").pack(padx=20, pady=(10,20))

    # ----- GAME -----
    def start_game(self):
        import tkinter as tk  # only needed here for Canvas
        self.clear()

        # create logical game
        self.game = Maze_Game(15, 15)
        self.start_time = time.time()

        # top bar
        top = ctk.CTkFrame(self.root, corner_radius=16)
        top.pack(padx=20, pady=(20,10), fill="x")
        ctk.CTkLabel(top, text="🎮 Maze Run",
                     font=ctk.CTkFont(size=18, weight="bold")).grid(row=0, column=0, sticky="w", padx=20, pady=(15,2))
        ctk.CTkLabel(top, text=f"Player: {self.username}",
                     font=ctk.CTkFont(size=13)).grid(row=1, column=0, sticky="w", padx=20, pady=(0,15))
        ctk.CTkButton(top, text="↩ Exit to Menu",
                      command=self.show_menu, width=140).grid(row=0, column=1, rowspan=2, padx=20)

        # board / canvas
        board = ctk.CTkFrame(self.root, corner_radius=16)
        board.pack(pady=10)

        self.canvas = tk.Canvas(
            board,
            width=self.game.maze.cols * CELL_SIZE,
            height=self.game.maze.rows * CELL_SIZE,
            highlightthickness=0,
            bg="#0f172a",
        )
        self.canvas.pack(padx=20, pady=20)

        # draw initial maze
        self.draw_maze()
        self.root.bind("<KeyPress>", self.handle_keypress)

    def draw_maze(self):
        self.canvas.delete("all")
        rows, cols = self.game.maze.rows, self.game.maze.cols

        # draw cells
        for r in range(rows):
            for c in range(cols):
                x1, y1 = c * CELL_SIZE, r * CELL_SIZE
                x2, y2 = x1 + CELL_SIZE, y1 + CELL_SIZE
                ch = self.game.maze.grid[r][c]

                if (r, c) == tuple(self.game.player_pos):
                    color, emoji = "#0ea5e9", "🧍"
                elif (r, c) == self.game.maze.end:
                    color, emoji = "#10b981", "🏁"
                elif ch == "#":
                    color, emoji = "#1e293b", ""
                else:
                    color, emoji = "#334155", ""

                self.canvas.create_rectangle(x1, y1, x2, y2,
                                             fill=color,
                                             outline="#475569",
                                             width=1)
                if emoji:
                    self.canvas.create_text(
                        (x1 + x2)//2,
                        (y1 + y2)//2,
                        text=emoji,
                        font=("Arial", 14, "bold"),
                        fill="white"
                    )

    # ---- HANDLE KEYPRESS -----
    def handle_keypress(self, event):
        moved, msg = self.game.move(event.keysym)

        if moved:
            self.draw_maze()
            if msg.startswith("Congratulations"):
                took = round(time.time() - self.start_time, 2)
                score = self.calc_score(took)
                save_score(self.username, {
                    "score": score,
                    "time": took,
                    "moves": self.game.moves
                })
                messagebox.showinfo(
                    "🎉 Victory!",
                    f"You won!\n\nTime: {took}s\nMoves: {self.game.moves}\nScore: {score}"
                )
                self.show_menu()

        else:
            if msg == "You hit a wall!":
                messagebox.showinfo("💥 Oops!", "You hit a wall! -20 points penalty")

    # ----- LEADERBOARD -----
    def show_leaderboard(self):
        win = ctk.CTkToplevel(self.root)
        win.title("🏆 Leaderboard")
        win.geometry("360x400")
        win.resizable(False, False)

        box = ctk.CTkFrame(win, corner_radius=16)
        box.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(box, text="Top Players",
                     font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(20,10))

        scores = get_sorted_scores()
        if not scores:
            ctk.CTkLabel(box, text="No scores yet!",
                         font=ctk.CTkFont(size=14)).pack(pady=10)
            return

        for i, (user, data) in enumerate(scores[:10], start=1):
            row = f"{i}. {user} — {data['score']} pts | {data['time']}s | {data['moves']} moves"
            ctk.CTkLabel(box, text=row,
                         font=ctk.CTkFont(size=13)).pack(anchor="w", padx=20, pady=4)

# ----- RUN -----
if __name__ == "__main__":
    root = ctk.CTk()
    Maze_App(root)
    root.mainloop()