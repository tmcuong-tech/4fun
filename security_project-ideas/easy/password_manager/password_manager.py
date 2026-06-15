import tkinter as tk
import os
from cryptography.fernet import Fernet

# ── Colour palette
BG         = "#0F1117"
CARD       = "#1A1D27"
BORDER     = "#2A2D3E"
ACCENT     = "#00D4FF"
TEXT       = "#E8EAF0"
TEXT_MUTED = "#6B7280"
SUCCESS    = "#10B981"
DANGER     = "#EF4444"
BTN_ADD    = "#1E3A5F"
BTN_GET    = "#1A3A2A"
BTN_LIST   = "#2D2A1A"
BTN_DEL    = "#3A1A1A"

KEY_FILE  = "secret.key"
DATA_FILE = "passwords.enc"


# ── Encryption helpers

def _load_or_create_key():
    """Load existing Fernet key or generate and save a new one."""
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)
    return key


_KEY    = _load_or_create_key()
_CIPHER = Fernet(_KEY)


def _encrypt(plaintext):
    return _CIPHER.encrypt(plaintext.encode())


def _decrypt(token):
    return _CIPHER.decrypt(token).decode()


def _load_passwords():
    passwords = {}
    if not os.path.exists(DATA_FILE):
        return passwords
    try:
        with open(DATA_FILE, "rb") as f:
            for raw_line in f:
                raw_line = raw_line.strip()
                if not raw_line:
                    continue
                parts = raw_line.split(b"\t", 1)
                if len(parts) == 2:
                    username = parts[0].decode()
                    pw_plain = _decrypt(parts[1])
                    passwords[username] = pw_plain
    except Exception as e:
        print(f"Error reading vault: {e}")
    return passwords


def _save_passwords(passwords):
    with open(DATA_FILE, "wb") as f:
        for username, pw_plain in passwords.items():
            encrypted = _encrypt(pw_plain)
            f.write(username.encode() + b"\t" + encrypted + b"\n")


# ── CRUD actions

def add():
    username = entry_name.get().strip()
    password = entry_password.get().strip()
    if not username or not password:
        show_toast("\u2717  Please fill in both fields", DANGER)
        return
    passwords = _load_passwords()
    if username in passwords:
        show_toast(f"\u2717  Username already exists", DANGER)
        return
    passwords[username] = password
    _save_passwords(passwords)
    show_toast("\u2713  Password encrypted & saved", SUCCESS)
    entry_name.delete(0, tk.END)
    entry_password.delete(0, tk.END)


def get():
    username = entry_name.get().strip()
    if not username:
        show_toast("\u2717  Enter a username to search", DANGER)
        return
    passwords = _load_passwords()
    if username in passwords:
        show_password_dialog(f"Password for  {username}", passwords[username])
    else:
        show_toast("\u2717  Username not found", DANGER)


def getlist():
    passwords = _load_passwords()
    if passwords:
        lines = "\n".join(
            f"  {name}  ->  {pw}" for name, pw in passwords.items()
        )
        show_password_dialog("All Stored Passwords", lines)
    else:
        show_toast("\u2139  No passwords stored yet", TEXT_MUTED)


def delete():
    username = entry_name.get().strip()
    if not username:
        show_toast("\u2717  Enter a username to delete", DANGER)
        return
    passwords = _load_passwords()
    if username in passwords:
        del passwords[username]
        _save_passwords(passwords)
        show_toast(f"\u2713  Deleted user  {username}", SUCCESS)
        entry_name.delete(0, tk.END)
    else:
        show_toast("\u2717  Username not found", DANGER)


# ── UI helpers

def show_toast(message, color=ACCENT):
    status_label.config(text=message, fg=color)
    app.after(3000, lambda: status_label.config(text=""))


def show_password_dialog(title, content):
    dlg = tk.Toplevel(app)
    dlg.title(title)
    dlg.configure(bg=CARD)
    dlg.resizable(False, False)

    tk.Label(dlg, text=title, bg=CARD, fg=ACCENT,
             font=("Segoe UI", 11, "bold"), pady=12, padx=20).pack(fill="x")
    tk.Frame(dlg, bg=BORDER, height=1).pack(fill="x")

    content_frame = tk.Frame(dlg, bg=CARD, padx=20, pady=16)
    content_frame.pack(fill="both")

    txt = tk.Text(content_frame, bg="#0F1117", fg=TEXT,
                  font=("Consolas", 10), bd=0, highlightthickness=1,
                  highlightbackground=BORDER, highlightcolor=ACCENT,
                  relief="flat", width=44,
                  height=min(len(content.splitlines()) + 1, 15),
                  wrap="word")
    txt.insert("1.0", content)
    txt.config(state="disabled")
    txt.pack()

    close_btn = tk.Button(dlg, text="Close", command=dlg.destroy,
                          bg=BORDER, fg=TEXT, font=("Segoe UI", 9),
                          bd=0, relief="flat", padx=20, pady=6,
                          cursor="hand2", activebackground=ACCENT,
                          activeforeground=BG)
    close_btn.pack(pady=(0, 16))

    dlg.update_idletasks()
    dw, dh = dlg.winfo_width(), dlg.winfo_height()
    x = app.winfo_x() + (app.winfo_width()  - dw) // 2
    y = app.winfo_y() + (app.winfo_height() - dh) // 2
    dlg.geometry(f"+{x}+{y}")
    dlg.transient(app)
    dlg.grab_set()


def make_real_entry(parent, placeholder, show_char=None):
    frame = tk.Frame(parent, bg=CARD)
    lbl = tk.Label(frame, text=placeholder, fg=TEXT_MUTED,
                   bg=CARD, font=("Segoe UI", 8), anchor="w")
    lbl.pack(fill="x", padx=2, pady=(4, 0))
    e = tk.Entry(frame,
                 bg="#0D1017", fg=TEXT,
                 insertbackground=ACCENT,
                 font=("Consolas", 12),
                 bd=0, relief="flat",
                 highlightthickness=1,
                 highlightbackground=BORDER,
                 highlightcolor=ACCENT,
                 show=show_char or "")
    e.pack(fill="x", ipady=7, padx=2)

    def on_focus_in(_):
        e.config(highlightbackground=ACCENT)
        lbl.config(fg=ACCENT)

    def on_focus_out(_):
        e.config(highlightbackground=BORDER)
        lbl.config(fg=TEXT_MUTED)

    e.bind("<FocusIn>", on_focus_in)
    e.bind("<FocusOut>", on_focus_out)
    return frame, e


def make_button(parent, text, command, bg_color, icon=""):
    full_text = f"{icon}  {text}" if icon else text
    btn = tk.Button(parent, text=full_text, command=command,
                    bg=bg_color, fg=TEXT,
                    font=("Segoe UI", 10, "bold"),
                    bd=0, relief="flat",
                    padx=0, pady=10,
                    cursor="hand2",
                    activebackground=ACCENT,
                    activeforeground=BG)

    def on_enter(_): btn.config(bg=ACCENT, fg=BG)
    def on_leave(_): btn.config(bg=bg_color, fg=TEXT)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn


# ── Main window
if __name__ == "__main__":
    app = tk.Tk()
    app.geometry("480x430")
    app.minsize(420, 400)
    app.title("Password Manager")
    app.configure(bg=BG)

    # Header
    header = tk.Frame(app, bg=BG)
    header.pack(fill="x", padx=28, pady=(22, 0))

    tk.Label(header, text="\U0001f510", bg=BG, fg=ACCENT,
             font=("Segoe UI Emoji", 22)).pack(side="left")

    title_block = tk.Frame(header, bg=BG)
    title_block.pack(side="left", padx=10)
    tk.Label(title_block, text="Password Manager", bg=BG, fg=TEXT,
             font=("Segoe UI", 16, "bold")).pack(anchor="w")
    tk.Label(title_block, text="AES-128 encrypted vault  |  Fernet",
             bg=BG, fg=TEXT_MUTED, font=("Segoe UI", 8)).pack(anchor="w")

    badge = tk.Frame(header, bg="#0D2A1A", highlightthickness=1,
                     highlightbackground="#10B981")
    badge.pack(side="right", padx=4)
    tk.Label(badge, text="ENCRYPTED", bg="#0D2A1A", fg=SUCCESS,
             font=("Consolas", 8, "bold"), padx=8, pady=4).pack()

    # Divider
    tk.Frame(app, bg=BORDER, height=1).pack(fill="x", padx=28, pady=12)

    # Card
    card = tk.Frame(app, bg=CARD, bd=0, relief="flat",
                    highlightthickness=1, highlightbackground=BORDER)
    card.pack(fill="both", expand=True, padx=28, pady=(0, 8))

    inner = tk.Frame(card, bg=CARD)
    inner.pack(fill="both", expand=True, padx=20, pady=16)

    # Fields
    name_frame, entry_name = make_real_entry(inner, "USERNAME")
    name_frame.pack(fill="x", pady=(0, 10))

    pw_frame, entry_password = make_real_entry(inner, "PASSWORD", show_char="\u25cf")
    pw_frame.pack(fill="x", pady=(0, 16))

    # Buttons
    btn_grid = tk.Frame(inner, bg=CARD)
    btn_grid.pack(fill="x")
    btn_grid.columnconfigure(0, weight=1)
    btn_grid.columnconfigure(1, weight=1)

    make_button(btn_grid, "Add Password", add,     BTN_ADD, "+").grid(
        row=0, column=0, sticky="we", padx=(0, 5), pady=(0, 6))
    make_button(btn_grid, "Get Password", get,     BTN_GET, "?").grid(
        row=0, column=1, sticky="we", padx=(5, 0), pady=(0, 6))
    make_button(btn_grid, "List All",     getlist, BTN_LIST, "=").grid(
        row=1, column=0, sticky="we", padx=(0, 5))
    make_button(btn_grid, "Delete User",  delete,  BTN_DEL, "x").grid(
        row=1, column=1, sticky="we", padx=(5, 0))

    # Vault path strip
    vault_strip = tk.Frame(inner, bg="#0D1017", highlightthickness=1,
                           highlightbackground=BORDER)
    vault_strip.pack(fill="x", pady=(14, 0))
    tk.Label(vault_strip,
             text=f"  Vault: {os.path.abspath(DATA_FILE)}",
             bg="#0D1017", fg=TEXT_MUTED, font=("Consolas", 7),
             anchor="w").pack(fill="x", padx=4, pady=4)

    # Status bar
    status_label = tk.Label(app, text="", bg=BG, fg=SUCCESS,
                            font=("Segoe UI", 9), anchor="w")
    status_label.pack(fill="x", padx=30, pady=(2, 10))

    app.mainloop()