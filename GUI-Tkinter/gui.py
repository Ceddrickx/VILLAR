# Group 4 - MP5
# Cachapero, Ecks Matthew | Feleo, Alyanna Gabrinne | Isaac, Raphael
# Naelgas, Kirby Wayne | Villar, Kim Cedrick
# GUI Version — wired to system.py + structures.py

import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import os
from system import NUmart, dict_Buyer, dict_Codes

try:
    from PIL import Image, ImageTk
    _PIL_OK = True
except ImportError:
    _PIL_OK = False

# Resolve logo path relative to this script so it works from any cwd
_LOGO_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "numart logo.png")

# ─── PALETTE ───────────────────────────────────────────────
BG_DARK    = "#010e21"
BG_PANEL   = "#112240"
BG_CARD    = "#1a2f4a"
ACCENT     = "#f0a500"
ACCENT2    = "#ffc84a"
TEXT_LIGHT = "#e8f0fe"
TEXT_DIM   = "#8da9c4"
TEXT_DARK  = "#0d1b2a"
BORDER     = "#1e3a5f"
SUCCESS    = "#2ecc71"
WARNING    = "#f39c12"
DANGER     = "#e74c3c"
ROW_ODD    = "#112240"
ROW_EVEN   = "#162d47"

FONT_TITLE  = ("Georgia", 22, "bold")
FONT_SUB    = ("Georgia", 12, "italic")
FONT_HEAD   = ("Courier New", 10, "bold")
FONT_BODY   = ("Courier New", 10)
FONT_SMALL  = ("Courier New", 9)
FONT_BTN    = ("Georgia", 10, "bold")
FONT_BTN_SM = ("Georgia", 9)


# ─── HELPERS ───────────────────────────────────────────────
def make_btn(parent, text, cmd, color=ACCENT, fg=TEXT_DARK, font=FONT_BTN, pad=(16, 8)):
    b = tk.Button(parent, text=text, command=cmd,
                  bg=color, fg=fg, font=font,
                  relief="flat", cursor="hand2",
                  activebackground=ACCENT2, activeforeground=TEXT_DARK,
                  padx=pad[0], pady=pad[1], bd=0)
    b.bind("<Enter>", lambda e: b.config(bg=ACCENT2))
    b.bind("<Leave>", lambda e: b.config(bg=color))
    return b

def make_entry(parent, show=None, width=28):
    return tk.Entry(parent, bg="#1e3a5f", fg=TEXT_LIGHT,
                    insertbackground=ACCENT, font=FONT_BODY,
                    relief="flat", bd=0, highlightthickness=1,
                    highlightbackground=BORDER, highlightcolor=ACCENT,
                    width=width, show=show)

def separator(parent, color=BORDER):
    return tk.Frame(parent, bg=color, height=1)

def center_win(win, w, h):
    win.update_idletasks()
    sw = win.winfo_screenwidth()
    sh = win.winfo_screenheight()
    win.geometry(f"{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}")

def _expiration_status(expiration):
    """Return a status string if item is expired or expiring soon, else ''."""
    if expiration == "None" or not expiration:
        return ""
    try:
        exp_date = datetime.datetime.strptime(expiration, "%Y-%m-%d").date()
        today    = datetime.date.today()
        delta    = (exp_date - today).days
        if delta < 0:
            return "[EXPIRED]"
        elif delta <= 90:
            return f"[EXP SOON: {delta}d]"
    except ValueError:
        pass
    return ""

def _history_size(queue):
    return len(queue._data)


# ─── LOGIN WINDOW ──────────────────────────────────────────
class LoginWindow(tk.Toplevel):
    def __init__(self, master, on_success):
        super().__init__(master)
        self.on_success  = on_success
        self._show_pass  = False
        self.title("NUmart — Buyer Login")
        self.resizable(False, False)
        self.configure(bg=BG_DARK)
        self.grab_set()
        center_win(self, 500, 660)
        self._build()
        self.protocol("WM_DELETE_WINDOW", master.destroy)

    # ── helpers ───────────────────────────────────────────
    def _icon_entry_frame(self, parent, icon_text, show=None):
        """Return (outer_frame, entry_widget) — styled with border + left icon."""
        outer = tk.Frame(parent, bg=ACCENT, padx=2, pady=2)          # gold border
        inner = tk.Frame(outer, bg=BG_PANEL)
        inner.pack(fill="both", expand=True)

        tk.Label(inner, text=icon_text, bg=BG_PANEL, fg=ACCENT,
                 font=("Segoe UI Emoji", 14), padx=10).pack(side="left")

        sep = tk.Frame(inner, bg=BORDER, width=1)
        sep.pack(side="left", fill="y", pady=6)

        entry = tk.Entry(inner, bg=BG_PANEL, fg=TEXT_LIGHT,
                         insertbackground=ACCENT,
                         font=("Helvetica", 11),
                         relief="flat", bd=0,
                         show=show)
        entry.pack(side="left", fill="both", expand=True, ipady=10, padx=10)
        return outer, entry

    def _build(self):
        # top accent bar
        tk.Frame(self, bg=ACCENT, height=6).pack(fill="x")
        body = tk.Frame(self, bg=BG_DARK, padx=44, pady=24)
        body.pack(fill="both", expand=True)

        # ── Logo ──────────────────────────────────────────
        if _PIL_OK and os.path.exists(_LOGO_PATH):
            img    = Image.open(_LOGO_PATH).convert("RGBA")
            bg_img = Image.new("RGBA", img.size, (1, 14, 33, 255))
            bg_img.paste(img, mask=img.split()[3])
            bg_img = bg_img.convert("RGB")
            bg_img = bg_img.resize((240, 160), Image.LANCZOS)
            self._logo_img = ImageTk.PhotoImage(bg_img)
            tk.Label(body, image=self._logo_img, bg=BG_DARK).pack(pady=(4, 6))
        else:
            tk.Label(body, text="NU MART", bg=BG_DARK, fg=TEXT_LIGHT,
                     font=("Georgia", 32, "bold")).pack(pady=(12, 0))
            tk.Label(body, text="STUDY SMART.  SHOP SMART.",
                     bg=BG_DARK, fg=ACCENT, font=("Georgia", 10, "bold")).pack(pady=(2, 6))

        separator(body, BORDER).pack(fill="x", pady=14)

        # ── Section heading ───────────────────────────────
        tk.Label(body, text="Buyer Login", bg=BG_DARK, fg=TEXT_LIGHT,
                 font=("Helvetica", 18, "bold")).pack(anchor="w")
        tk.Label(body, text="Enter your credentials to continue",
                 bg=BG_DARK, fg=TEXT_DIM, font=("Courier New", 9)).pack(anchor="w", pady=(2, 18))

        # ── Username ──────────────────────────────────────
        tk.Label(body, text="Username", bg=BG_DARK, fg=TEXT_LIGHT,
                 font=("Helvetica", 11, "bold")).pack(anchor="w")
        user_frame, self.user_entry = self._icon_entry_frame(body, "👤")
        user_frame.pack(fill="x", pady=(6, 16))

        # ── Password ──────────────────────────────────────
        tk.Label(body, text="Password", bg=BG_DARK, fg=TEXT_LIGHT,
                 font=("Helvetica", 11, "bold")).pack(anchor="w")

        # password row: bordered frame + eye toggle button outside
        pass_outer = tk.Frame(body, bg=ACCENT, padx=2, pady=2)
        pass_outer.pack(fill="x", pady=(6, 4))
        pass_inner = tk.Frame(pass_outer, bg=BG_PANEL)
        pass_inner.pack(fill="both", expand=True)

        tk.Label(pass_inner, text="🔒", bg=BG_PANEL, fg=ACCENT,
                 font=("Segoe UI Emoji", 14), padx=10).pack(side="left")
        tk.Frame(pass_inner, bg=BORDER, width=1).pack(side="left", fill="y", pady=6)

        self.pass_entry = tk.Entry(pass_inner, bg=BG_PANEL, fg=TEXT_LIGHT,
                                   insertbackground=ACCENT,
                                   font=("Helvetica", 11),
                                   relief="flat", bd=0, show="●")
        self.pass_entry.pack(side="left", fill="both", expand=True, ipady=10, padx=10)

        self._eye_btn = tk.Button(pass_inner, text="👁", bg=BG_PANEL, fg=ACCENT,
                                  font=("Segoe UI Emoji", 13),
                                  relief="flat", bd=0, cursor="hand2",
                                  activebackground=BG_PANEL,
                                  command=self._toggle_pass, padx=8)
        self._eye_btn.pack(side="right", padx=4)

        # ── Error label ───────────────────────────────────
        self.err_lbl = tk.Label(body, text="", bg=BG_DARK, fg=DANGER,
                                font=("Courier New", 9))
        self.err_lbl.pack(anchor="w", pady=(4, 14))

        # ── Login button ──────────────────────────────────
        login_btn = tk.Button(body, text="LOGIN  →",
                              command=self._attempt,
                              bg=ACCENT, fg=BG_DARK,
                              font=("Helvetica", 13, "bold"),
                              relief="flat", cursor="hand2",
                              activebackground=ACCENT2, activeforeground=BG_DARK,
                              pady=14, bd=0)
        login_btn.pack(fill="x")
        login_btn.bind("<Enter>", lambda e: login_btn.config(bg=ACCENT2))
        login_btn.bind("<Leave>", lambda e: login_btn.config(bg=ACCENT))

        self.user_entry.focus_set()
        self.bind("<Return>", lambda e: self._attempt())

    def _toggle_pass(self):
        self._show_pass = not self._show_pass
        self.pass_entry.config(show="" if self._show_pass else "●")

    def _attempt(self):
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()
        if not username:
            self.err_lbl.config(text="⚠  Username cannot be empty.")
            return
        if len(password) != 12:
            self.err_lbl.config(text="⚠  Password must be exactly 12 characters.")
            return
        if username in dict_Buyer and dict_Buyer[username] == password:
            self.destroy()
            self.on_success(username)
        else:
            self.err_lbl.config(text="⚠  Incorrect username or password.")
            self.pass_entry.delete(0, "end")
            self.pass_entry.focus_set()


# ─── MAIN APP ──────────────────────────────────────────────
class NUmartApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.withdraw()
        self.overrideredirect(False)

        self.store = NUmart()
        self.title("NUmart — Shopping System")
        self.configure(bg=BG_DARK)
        self.minsize(1100, 650)
        self._current_frame = None

        LoginWindow(self, self._post_login)
        self.mainloop()

    def _post_login(self, username):
        self.username = username
        self.deiconify()
        self.state("zoomed")
        self._load_logo()
        self._build_shell()
        self._show_home()

    def _load_logo(self):
        """Load and cache logo images at two sizes for reuse."""
        self._logo_nav  = None  # small logo for top bar
        self._logo_receipt = None  # medium logo for receipt
        if _PIL_OK and os.path.exists(_LOGO_PATH):
            img = Image.open(_LOGO_PATH).convert("RGBA")
            def _composite(size, bg_rgb):
                bg = Image.new("RGBA", img.size, bg_rgb + (255,))
                bg.paste(img, mask=img.split()[3])
                return ImageTk.PhotoImage(bg.convert("RGB").resize(size, Image.LANCZOS))
            self._logo_nav     = _composite((110, 36), (17, 34, 64))   # fits 56px tall bar
            self._logo_receipt = _composite((160, 106), (1, 14, 33))

    # ── SHELL ──────────────────────────────────────────────
    def _build_shell(self):
        top = tk.Frame(self, bg=BG_PANEL, height=56)
        top.pack(fill="x", side="top")
        top.pack_propagate(False)

        tk.Label(top, text="✦ NUMART", bg=BG_PANEL, fg=ACCENT,
                 font=("Georgia", 18, "bold")).pack(side="left", padx=20)
        tk.Label(top, text="Shopping System", bg=BG_PANEL, fg=TEXT_DIM,
                 font=("Georgia", 11)).pack(side="left")

        self.clock_var = tk.StringVar()
        tk.Label(top, textvariable=self.clock_var, bg=BG_PANEL,
                 fg=TEXT_LIGHT, font=FONT_BODY).pack(side="right", padx=20)
        self._tick()

        tk.Label(top, text=f"👤  {self.username}", bg=BG_PANEL,
                 fg=TEXT_DIM, font=FONT_SMALL).pack(side="right", padx=10)

        tk.Frame(self, bg=ACCENT, height=3).pack(fill="x")

        body = tk.Frame(self, bg=BG_DARK)
        body.pack(fill="both", expand=True)

        sidebar = tk.Frame(body, bg=BG_PANEL, width=200)
        sidebar.pack(fill="y", side="left")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="BUYER", bg=BG_PANEL, fg=ACCENT,
                 font=("Georgia", 10, "bold"), padx=16, pady=14).pack(anchor="w")
        tk.Label(sidebar, text="NAVIGATE", bg=BG_PANEL, fg=TEXT_DIM,
                 font=FONT_SMALL, padx=16).pack(anchor="w", pady=(0, 6))

        self._nav_btns = {}
        nav_items = [
            ("🏠  Home",            "home",      self._show_home),
            ("📦  Inventory",       "inventory", self._show_inventory),
            ("🛒  My Cart",         "cart",      self._show_cart),
            ("📋  My Transactions", "history",   self._show_history),
        ]
        for label, key, cmd in nav_items:
            b = tk.Button(sidebar, text=label, command=cmd,
                          bg=BG_PANEL, fg=TEXT_LIGHT, font=("Georgia", 10),
                          relief="flat", anchor="w", padx=16, pady=10,
                          activebackground=BG_CARD, activeforeground=ACCENT,
                          cursor="hand2", bd=0)
            b.pack(fill="x")
            self._nav_btns[key] = b

        tk.Frame(sidebar, bg=BG_PANEL).pack(fill="y", expand=True)
        separator(sidebar).pack(fill="x")
        tk.Button(sidebar, text="⇠  Logout", command=self._logout,
                  bg=BG_PANEL, fg=TEXT_DIM, font=FONT_SMALL,
                  relief="flat", anchor="w", padx=16, pady=10,
                  activebackground=BG_CARD, cursor="hand2", bd=0).pack(fill="x")

        self.content = tk.Frame(body, bg=BG_DARK)
        self.content.pack(fill="both", expand=True)

    def _set_active_nav(self, key):
        for k, b in self._nav_btns.items():
            b.config(bg=ACCENT if k == key else BG_PANEL,
                     fg=TEXT_DARK if k == key else TEXT_LIGHT)

    def _tick(self):
        self.clock_var.set(datetime.datetime.now().strftime("%A, %B %d %Y    %I:%M:%S %p"))
        self.after(1000, self._tick)

    def _clear_content(self):
        for w in self.content.winfo_children():
            w.destroy()

    def _logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?", parent=self):
            self.destroy()

    def _inv_count(self):
        count, cur = 0, self.store.inventory.head
        while cur:
            count += 1
            cur = cur.next
        return str(count)

    # ── HOME ───────────────────────────────────────────────
    def _show_home(self):
        self._clear_content()
        self._set_active_nav("home")
        f = self.content

        banner = tk.Frame(f, bg=BG_DARK, pady=36, padx=50)
        banner.pack(fill="x")
        tk.Label(banner, text=f"Welcome back, {self.username}  ✦",
                 bg=BG_DARK, fg=ACCENT, font=("Georgia", 26, "bold")).pack(anchor="w")
        tk.Label(banner, text="Study smart. Shop smart. — What would you like to do today?",
                 bg=BG_DARK, fg=TEXT_DIM, font=FONT_SUB).pack(anchor="w", pady=(6, 0))

        separator(f, BORDER).pack(fill="x", padx=50)

        cards_frame = tk.Frame(f, bg=BG_DARK)
        cards_frame.pack(fill="both", expand=True, padx=50, pady=30)

        menu_items = [
            ("📦", "Browse Inventory",
             "View all available school supplies,\ncheck stock and expiration status.",
             self._show_inventory),
            ("🛒", "My Cart",
             "Add or remove items, apply promo\ncodes, and review your order.",
             self._show_cart),
            ("📋", "My Transactions",
             "View your complete purchase\nhistory in chronological order.",
             self._show_history),
        ]

        for col, (icon, title, desc, cmd) in enumerate(menu_items):
            card = tk.Frame(cards_frame, bg=BG_CARD, padx=28, pady=28, relief="flat", bd=0)
            card.grid(row=0, column=col, padx=16, pady=8, sticky="nsew")
            cards_frame.columnconfigure(col, weight=1)

            tk.Label(card, text=icon, bg=BG_CARD, font=("Segoe UI Emoji", 32)).pack(anchor="w")
            tk.Label(card, text=title, bg=BG_CARD, fg=ACCENT,
                     font=("Georgia", 14, "bold")).pack(anchor="w", pady=(10, 4))
            tk.Label(card, text=desc, bg=BG_CARD, fg=TEXT_DIM,
                     font=FONT_SMALL, justify="left").pack(anchor="w", pady=(0, 18))
            make_btn(card, f"Go to {title}  →", cmd, pad=(14, 9)).pack(fill="x")

            def _enter(e, c=card):
                c.config(bg="#1f3858")
                for w in c.winfo_children():
                    try: w.config(bg="#1f3858")
                    except: pass
            def _leave(e, c=card):
                c.config(bg=BG_CARD)
                for w in c.winfo_children():
                    try: w.config(bg=BG_CARD)
                    except: pass
            card.bind("<Enter>", _enter)
            card.bind("<Leave>", _leave)

        stats_frame = tk.Frame(f, bg=BG_PANEL, pady=16, padx=50)
        stats_frame.pack(fill="x", side="bottom")
        cart_count = sum(it["qty"] for it in self.store.cart.iter_items())
        for label, val in [("Items in Store", self._inv_count()),
                           ("Items in Cart",  str(cart_count)),
                           ("Transactions",   str(_history_size(self.store.history)))]:
            col_f = tk.Frame(stats_frame, bg=BG_PANEL, padx=20)
            col_f.pack(side="left")
            tk.Label(col_f, text=val, bg=BG_PANEL, fg=ACCENT,
                     font=("Georgia", 20, "bold")).pack()
            tk.Label(col_f, text=label, bg=BG_PANEL, fg=TEXT_DIM, font=FONT_SMALL).pack()

    # ── INVENTORY ──────────────────────────────────────────
    def _show_inventory(self):
        self._clear_content()
        self._set_active_nav("inventory")
        f = self.content

        hdr = tk.Frame(f, bg=BG_DARK, pady=20, padx=30)
        hdr.pack(fill="x")
        tk.Label(hdr, text="Inventory", bg=BG_DARK, fg=TEXT_LIGHT,
                 font=FONT_TITLE).pack(side="left")

        search_frame = tk.Frame(hdr, bg=BG_DARK)
        search_frame.pack(side="right")
        self.search_var = tk.StringVar()
        se = make_entry(search_frame, width=22)
        se.config(textvariable=self.search_var)
        se.pack(side="left", ipady=6, padx=(0, 8))
        tk.Label(search_frame, text="🔍", bg=BG_DARK, fg=TEXT_DIM,
                 font=("Segoe UI Emoji", 13)).pack(side="left")
        self.search_var.trace_add("write", lambda *a: self._filter_inventory())

        separator(f, BORDER).pack(fill="x", padx=30)

        tbl_frame = tk.Frame(f, bg=BG_DARK, padx=30, pady=16)
        tbl_frame.pack(fill="both", expand=True)

        cols = ("ID", "Name", "Category", "Price", "Qty", "Expiration", "Status")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("NUmart.Treeview",
                        background=ROW_ODD, foreground=TEXT_LIGHT,
                        fieldbackground=ROW_ODD, rowheight=40,
                        font=FONT_BODY, borderwidth=0)
        style.configure("NUmart.Treeview.Heading",
                        background=ACCENT, foreground=TEXT_DARK,
                        font=FONT_HEAD, relief="flat")
        style.map("NUmart.Treeview",
                  background=[("selected", ACCENT)],
                  foreground=[("selected", TEXT_DARK)])

        self.inv_tree = ttk.Treeview(tbl_frame, columns=cols,
                                     show="headings", style="NUmart.Treeview")

        # col: (width, data_anchor, heading_anchor, stretch, minwidth)
        col_cfg = {
            "ID"        : (60,  "center", "center", False, 55),
            "Name"      : (220, "w",      "w",      True,  120),
            "Category"  : (120, "w",      "w",      True,  90),
            "Price"     : (110, "e",      "e",      False, 90),
            "Qty"       : (65,  "center", "center", False, 55),
            "Expiration": (115, "center", "center", False, 90),
            "Status"    : (180, "center", "center", True,  100),
        }
        for c in cols:
            w, d_anc, h_anc, stretch, minw = col_cfg[c]
            self.inv_tree.heading(c, text=c, anchor=h_anc)
            self.inv_tree.column(c, width=w, anchor=d_anc,
                                 stretch=stretch, minwidth=minw)

        sb = ttk.Scrollbar(tbl_frame, orient="vertical", command=self.inv_tree.yview)
        self.inv_tree.configure(yscrollcommand=sb.set)
        self.inv_tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        # Double-click to add to cart from inventory view
        self.inv_tree.bind("<Double-1>", self._inv_double_click)
        add_bar = tk.Frame(f, bg=BG_DARK, padx=30, pady=6)
        add_bar.pack(fill="x")
        make_btn(add_bar, "+ Add Selected to Cart",
                 self._inv_add_selected, pad=(14, 8)).pack(side="left")
        tk.Label(add_bar, text="  ← or double-click a row",
                 bg=BG_DARK, fg=TEXT_DIM, font=FONT_SMALL).pack(side="left")

        self._populate_inventory()

    def _populate_inventory(self, keyword=""):
        if not hasattr(self, "inv_tree") or not self.inv_tree.winfo_exists():
            return
        for row in self.inv_tree.get_children():
            self.inv_tree.delete(row)

        current = self.store.inventory.head
        row_idx = 0
        kw = keyword.strip().lower()
        while current is not None:
            if kw == "" or kw in current.name.lower() or kw in current.item_id.lower():
                price_str = f"₱{current.price:.2f}"

                status_parts = []
                if current.quantity == 0:
                    status_parts.append("OUT OF STOCK")
                elif current.quantity <= 20:
                    status_parts.append("LOW STOCK")
                exp_s = _expiration_status(current.expiration)
                if exp_s:
                    status_parts.append(exp_s.strip().strip("[]"))
                status = "  |  ".join(status_parts) if status_parts else "—"

                tag = "even" if row_idx % 2 == 0 else "odd"
                self.inv_tree.insert("", "end", iid=f"inv_{row_idx}",
                                     values=(current.item_id, current.name,
                                             current.category, price_str,
                                             current.quantity, current.expiration, status),
                                     tags=(tag,))
                row_idx += 1
            current = current.next

        self.inv_tree.tag_configure("odd",  background=ROW_ODD)
        self.inv_tree.tag_configure("even", background=ROW_EVEN)

    def _filter_inventory(self):
        if hasattr(self, "search_var") and hasattr(self, "inv_tree"):
            self._populate_inventory(self.search_var.get())

    def _inv_double_click(self, event):
        self._inv_add_selected()

    def _inv_add_selected(self):
        if not hasattr(self, "inv_tree"):
            return
        sel = self.inv_tree.selection()
        if not sel:
            messagebox.showwarning("No Selection",
                "Please select an item from the inventory first.", parent=self)
            return
        item_id  = str(self.inv_tree.item(sel[0])["values"][0]).zfill(3)
        inv_item = self.store.inventory.search(item_id)
        if inv_item is None or inv_item.quantity == 0:
            messagebox.showerror("Out of Stock",
                f"'{inv_item.name if inv_item else item_id}' is out of stock.", parent=self)
            return
        self._qty_dialog(item_id, inv_item, refresh_cart=False)

    def _qty_dialog(self, item_id, inv_item, refresh_cart=False):
        """Popup to choose quantity when adding an item to cart."""
        dlg = tk.Toplevel(self)
        dlg.title("Add to Cart")
        dlg.resizable(False, False)
        dlg.configure(bg=BG_DARK)
        dlg.grab_set()
        center_win(dlg, 360, 280)

        tk.Frame(dlg, bg=ACCENT, height=4).pack(fill="x")
        body = tk.Frame(dlg, bg=BG_DARK, padx=28, pady=20)
        body.pack(fill="both", expand=True)

        tk.Label(body, text="Add to Cart", bg=BG_DARK, fg=ACCENT,
                 font=("Georgia", 15, "bold")).pack(anchor="w")
        tk.Label(body, text=inv_item.name, bg=BG_DARK, fg=TEXT_LIGHT,
                 font=FONT_BODY).pack(anchor="w", pady=(4, 0))

        cart_item = self.store.cart.search(item_id)
        already = cart_item.quantity if cart_item else 0
        avail   = inv_item.quantity - already
        tk.Label(body, text=f"Available: {avail}   |   In cart: {already}",
                 bg=BG_DARK, fg=TEXT_DIM, font=FONT_SMALL).pack(anchor="w", pady=(2, 14))

        tk.Label(body, text="Quantity", bg=BG_DARK, fg=TEXT_DIM, font=FONT_HEAD).pack(anchor="w")
        qty_var = tk.StringVar(value="1")
        qty_e   = make_entry(body, width=30)
        qty_e.config(textvariable=qty_var)
        qty_e.pack(fill="x", ipady=7, pady=(4, 6))

        err_lbl = tk.Label(body, text="", bg=BG_DARK, fg=DANGER, font=FONT_SMALL)
        err_lbl.pack(anchor="w", pady=(0, 6))

        def confirm():
            raw = qty_var.get().strip()
            try:
                qty = int(raw)
                if qty <= 0:
                    err_lbl.config(text="⚠  Quantity must be at least 1.")
                    return
            except ValueError:
                err_lbl.config(text="⚠  Please enter a whole number.")
                return

            cart_now  = self.store.cart.search(item_id)
            in_cart   = cart_now.quantity if cart_now else 0
            remaining = inv_item.quantity - in_cart
            if qty > remaining:
                err_lbl.config(
                    text=f"⚠  Not enough stocks! Only {remaining} available.")
                return

            result = self.store.add_to_cart(item_id, qty)
            if result == "maxed":
                err_lbl.config(text="⚠  Item is already maxed out in your cart.")
                return
            if result is False:
                err_lbl.config(text="⚠  Not enough stocks! Please enter a lower quantity.")
                return
            if result:
                dlg.destroy()
                messagebox.showinfo("Added",
                    f"{qty}x '{inv_item.name}' added to cart!", parent=self)
                if refresh_cart:
                    self._refresh_cart()
                elif hasattr(self, "inv_tree") and self.inv_tree.winfo_exists():
                    kw = self.search_var.get() if hasattr(self, "search_var") else ""
                    self._populate_inventory(kw)

        make_btn(body, "Add to Cart", confirm).pack(fill="x", pady=(4, 0))
        qty_e.focus_set()
        dlg.bind("<Return>", lambda e: confirm())

    # ── CART ───────────────────────────────────────────────
    def _show_cart(self):
        self._clear_content()
        self._set_active_nav("cart")
        f = self.content

        hdr = tk.Frame(f, bg=BG_DARK, pady=20, padx=30)
        hdr.pack(fill="x")
        tk.Label(hdr, text="My Cart", bg=BG_DARK, fg=TEXT_LIGHT,
                 font=FONT_TITLE).pack(side="left")

        separator(f, BORDER).pack(fill="x", padx=30)

        main = tk.Frame(f, bg=BG_DARK)
        main.pack(fill="both", expand=True, padx=30, pady=16)

        # ── LEFT: cart table + action buttons ──
        left = tk.Frame(main, bg=BG_DARK)
        left.pack(side="left", fill="both", expand=True, padx=(0, 20))

        cols = ("Product ID", "Name", "Unit Price", "Qty", "Subtotal")
        self.cart_tree = ttk.Treeview(left, columns=cols,
                                      show="headings", style="NUmart.Treeview")
        cw = {"Product ID": 90, "Name": 220, "Unit Price": 110, "Qty": 70, "Subtotal": 110}
        for c in cols:
            self.cart_tree.heading(c, text=c)
            self.cart_tree.column(c, width=cw[c],
                                  anchor="w" if c == "Name" else "center")
        sb2 = ttk.Scrollbar(left, orient="vertical", command=self.cart_tree.yview)
        self.cart_tree.configure(yscrollcommand=sb2.set)
        self.cart_tree.pack(side="left", fill="both", expand=True)
        sb2.pack(side="right", fill="y")

        btn_row = tk.Frame(left, bg=BG_DARK, pady=10)
        btn_row.pack(fill="x")
        make_btn(btn_row, "+ Add Item",
                 self._cart_add_item, pad=(12, 7)).pack(side="left", padx=(0, 8))
        make_btn(btn_row, "✕  Remove",
                 self._remove_selected, color="#c0392b",
                 fg=TEXT_LIGHT, pad=(12, 7)).pack(side="left", padx=(0, 8))
        make_btn(btn_row, "↩  Undo",
                 self._undo_action, color=BG_CARD,
                 fg=TEXT_LIGHT, pad=(12, 7)).pack(side="left")

        # ── RIGHT: order summary panel ──
        right = tk.Frame(main, bg=BG_CARD, padx=22, pady=20, width=300)
        right.pack(side="right", fill="y")
        right.pack_propagate(False)

        tk.Label(right, text="Order Summary", bg=BG_CARD, fg=TEXT_LIGHT,
                 font=("Georgia", 14, "bold")).pack(anchor="w")
        separator(right, BORDER).pack(fill="x", pady=12)

        row1 = tk.Frame(right, bg=BG_CARD); row1.pack(fill="x", pady=3)
        tk.Label(row1, text="Subtotal", bg=BG_CARD, fg=TEXT_DIM, font=FONT_BODY).pack(side="left")
        self.lbl_subtotal = tk.Label(row1, text="₱0.00", bg=BG_CARD, fg=TEXT_LIGHT, font=FONT_BODY)
        self.lbl_subtotal.pack(side="right")

        row2 = tk.Frame(right, bg=BG_CARD); row2.pack(fill="x", pady=3)
        tk.Label(row2, text="Discount", bg=BG_CARD, fg=TEXT_DIM, font=FONT_BODY).pack(side="left")
        self.lbl_discount = tk.Label(row2, text="-₱0.00", bg=BG_CARD, fg=SUCCESS, font=FONT_BODY)
        self.lbl_discount.pack(side="right")

        separator(right, BORDER).pack(fill="x", pady=12)
        row3 = tk.Frame(right, bg=BG_CARD); row3.pack(fill="x", pady=3)
        tk.Label(row3, text="Total", bg=BG_CARD, fg=TEXT_LIGHT,
                 font=("Georgia", 13, "bold")).pack(side="left")
        self.lbl_total = tk.Label(row3, text="₱0.00", bg=BG_CARD, fg=ACCENT,
                                  font=("Georgia", 13, "bold"))
        self.lbl_total.pack(side="right")

        separator(right, BORDER).pack(fill="x", pady=14)

        tk.Label(right, text="Promo Code", bg=BG_CARD, fg=TEXT_DIM, font=FONT_HEAD).pack(anchor="w")
        promo_row = tk.Frame(right, bg=BG_CARD)
        promo_row.pack(fill="x", pady=(4, 0))
        self.promo_entry = make_entry(promo_row, width=14)
        self.promo_entry.pack(side="left", ipady=5, padx=(0, 6))
        make_btn(promo_row, "Apply", self._apply_promo, pad=(8, 5), font=FONT_BTN_SM).pack(side="left")

        self.lbl_promo_status = tk.Label(right, text="", bg=BG_CARD, fg=SUCCESS, font=FONT_SMALL)
        self.lbl_promo_status.pack(anchor="w", pady=(4, 0))
        make_btn(right, "Remove Promo", self._remove_promo,
                 color=BG_DARK, fg=TEXT_DIM, font=FONT_SMALL, pad=(8, 4)).pack(anchor="w", pady=(2, 14))

        separator(right, BORDER).pack(fill="x", pady=8)
        tk.Label(right, text="Payment Method", bg=BG_CARD, fg=TEXT_DIM, font=FONT_HEAD).pack(anchor="w")
        self.pay_method = tk.StringVar(value="Cash")
        for pm in ("Cash", "Card", "E-Wallet"):
            tk.Radiobutton(right, text=pm, variable=self.pay_method, value=pm,
                           bg=BG_CARD, fg=TEXT_LIGHT, selectcolor=BG_DARK,
                           activebackground=BG_CARD, font=FONT_BODY).pack(anchor="w")

        separator(right, BORDER).pack(fill="x", pady=14)
        make_btn(right, "Proceed to Checkout  →", self._checkout, pad=(8, 12)).pack(fill="x")

        self._refresh_cart()

    def _cart_add_item(self):
        """Open a mini inventory picker from the Cart page."""
        picker = tk.Toplevel(self)
        picker.title("Add Item to Cart")
        picker.configure(bg=BG_DARK)
        picker.grab_set()
        picker.resizable(True, True)
        center_win(picker, 760, 560)

        tk.Frame(picker, bg=ACCENT, height=4).pack(fill="x")

        hdr = tk.Frame(picker, bg=BG_DARK, padx=20, pady=14)
        hdr.pack(fill="x")
        tk.Label(hdr, text="Select an item to add to your cart",
                 bg=BG_DARK, fg=ACCENT, font=("Georgia", 13, "bold")).pack(side="left")

        sf = tk.Frame(picker, bg=BG_DARK, padx=20)
        sf.pack(fill="x", pady=(0, 6))
        tk.Label(sf, text="🔍", bg=BG_DARK, fg=TEXT_DIM,
                 font=("Segoe UI Emoji", 11)).pack(side="left", padx=(0, 6))
        pick_search = tk.StringVar()
        se = make_entry(sf, width=36)
        se.config(textvariable=pick_search)
        se.pack(side="left", ipady=5)

        tree_frame = tk.Frame(picker, bg=BG_DARK, padx=20)
        tree_frame.pack(fill="both", expand=True)

        cols = ("ID", "Name", "Category", "Price", "Available")
        pick_tree = ttk.Treeview(tree_frame, columns=cols,
                                 show="headings", style="NUmart.Treeview")
        cw2 = {"ID": 55, "Name": 230, "Category": 115, "Price": 120, "Available": 95}
        for c in cols:
            pick_tree.heading(c, text=c)
            pick_tree.column(c, width=cw2[c],
                             anchor="w" if c in ("Name", "Category") else "center")

        sb_p = ttk.Scrollbar(tree_frame, orient="vertical", command=pick_tree.yview)
        pick_tree.configure(yscrollcommand=sb_p.set)
        sb_p.pack(side="right", fill="y")
        pick_tree.pack(side="left", fill="both", expand=True)

        btn_bar = tk.Frame(picker, bg=BG_DARK, padx=20, pady=14)
        btn_bar.pack(fill="x", side="bottom")
        separator(btn_bar, BORDER).pack(fill="x", pady=(0, 10))
        make_btn(btn_bar, "+ Add Item to Cart", lambda: on_add(),
                 pad=(20, 11), font=FONT_BTN).pack(fill="x", pady=(0, 8))
        make_btn(btn_bar, "Cancel", picker.destroy,
                 color=BG_CARD, fg=TEXT_LIGHT,
                 pad=(20, 11), font=FONT_BTN).pack(fill="x")

        def populate_picker(kw=""):
            for r in pick_tree.get_children():
                pick_tree.delete(r)
            cur = self.store.inventory.head
            idx = 0
            kl  = kw.strip().lower()
            while cur:
                if kl == "" or kl in cur.name.lower() or kl in cur.item_id.lower():
                    cart_n = self.store.cart.search(cur.item_id)
                    in_c   = cart_n.quantity if cart_n else 0
                    avail  = max(0, cur.quantity - in_c)
                    price_str = (f"₱{cur.price:.2f}/10shts"
                                 if "Bond Paper" in cur.name else f"₱{cur.price:.2f}")
                    tag = "even" if idx % 2 == 0 else "odd"
                    pick_tree.insert("", "end", iid=f"p_{idx}",
                                     values=(cur.item_id, cur.name, cur.category,
                                             price_str, avail),
                                     tags=(tag,))
                    idx += 1
                cur = cur.next
            pick_tree.tag_configure("odd",  background=ROW_ODD)
            pick_tree.tag_configure("even", background=ROW_EVEN)

        pick_search.trace_add("write", lambda *a: populate_picker(pick_search.get()))
        populate_picker()

        def on_add():
            sel = pick_tree.selection()
            if not sel:
                messagebox.showwarning("No Selection",
                    "Please select an item from the list first.", parent=picker)
                return
            item_id  = str(pick_tree.item(sel[0])["values"][0]).zfill(3)
            inv_item = self.store.inventory.search(item_id)
            if inv_item is None or inv_item.quantity == 0:
                messagebox.showerror("Out of Stock",
                    f"'{inv_item.name if inv_item else item_id}' is out of stock.",
                    parent=picker)
                return
            picker.destroy()
            self._qty_dialog(item_id, inv_item, refresh_cart=True)

        pick_tree.bind("<Double-1>", lambda e: on_add())
        se.focus_set()

    def _refresh_cart(self):
        if not hasattr(self, "cart_tree") or not self.cart_tree.winfo_exists():
            return
        for row in self.cart_tree.get_children():
            self.cart_tree.delete(row)
        i = 0
        for item in self.store.cart.iter_items():
            subtotal = item["price"] * item["qty"]
            tag = "even" if i % 2 == 0 else "odd"
            self.cart_tree.insert("", "end",
                                  values=(item["item_id"], item["name"],
                                          f"₱{item['price']:.2f}", item["qty"],
                                          f"₱{subtotal:.2f}"),
                                  tags=(tag,))
            i += 1
        self.cart_tree.tag_configure("odd",  background=ROW_ODD)
        self.cart_tree.tag_configure("even", background=ROW_EVEN)

        total, discounted, final = self.store.get_final_total()
        self.lbl_subtotal.config(text=f"₱{total:.2f}")
        self.lbl_discount.config(text=f"-₱{discounted:.2f}")
        self.lbl_total.config(text=f"₱{final:.2f}")
        if self.store.promo_used:
            self.lbl_promo_status.config(
                text=f"✓  {self.store.promo_used}  ({self.store.discount}% off)",
                fg=SUCCESS)
        else:
            self.lbl_promo_status.config(text="", fg=SUCCESS)

    def _remove_selected(self):
        sel = self.cart_tree.selection()
        if not sel:
            messagebox.showwarning("No Selection",
                "Please select an item to remove.", parent=self)
            return
        item_id   = str(self.cart_tree.item(sel[0])["values"][0]).zfill(3)
        cart_item = self.store.cart.search(item_id)
        if cart_item is None:
            messagebox.showerror("Not Found",
                f"Item '{item_id}' not found in cart.", parent=self)
            return

        dlg = tk.Toplevel(self)
        dlg.title("Remove from Cart")
        dlg.resizable(False, False)
        dlg.configure(bg=BG_DARK)
        dlg.grab_set()
        center_win(dlg, 360, 280)

        tk.Frame(dlg, bg=DANGER, height=4).pack(fill="x")
        body = tk.Frame(dlg, bg=BG_DARK, padx=28, pady=20)
        body.pack(fill="both", expand=True)

        tk.Label(body, text="Remove from Cart", bg=BG_DARK, fg=DANGER,
                 font=("Georgia", 15, "bold")).pack(anchor="w")
        tk.Label(body, text=cart_item.name, bg=BG_DARK, fg=TEXT_LIGHT,
                 font=FONT_BODY).pack(anchor="w", pady=(4, 0))
        tk.Label(body, text=f"Currently in cart: {cart_item.quantity}",
                 bg=BG_DARK, fg=TEXT_DIM, font=FONT_SMALL).pack(anchor="w", pady=(2, 14))

        tk.Label(body, text="How many to remove?",
                 bg=BG_DARK, fg=TEXT_DIM, font=FONT_HEAD).pack(anchor="w")
        qty_var = tk.StringVar(value=str(cart_item.quantity))
        qty_e   = make_entry(body, width=30)
        qty_e.config(textvariable=qty_var)
        qty_e.pack(fill="x", ipady=7, pady=(4, 6))

        err_lbl = tk.Label(body, text="", bg=BG_DARK, fg=DANGER, font=FONT_SMALL)
        err_lbl.pack(anchor="w", pady=(0, 6))

        def confirm_remove():
            raw = qty_var.get().strip()
            try:
                qty = int(raw)
                if qty <= 0:
                    err_lbl.config(text="⚠  Quantity must be at least 1.")
                    return
                if qty > cart_item.quantity:
                    err_lbl.config(
                        text=f"⚠  Only {cart_item.quantity} in cart. Enter a lower number.")
                    return
            except ValueError:
                err_lbl.config(text="⚠  Please enter a whole number.")
                return

            dlg.destroy()
            if qty == cart_item.quantity:
                self.store.remove_from_cart(item_id)
            else:
                cart_item.quantity -= qty
                self.store.undo_stack.push({
                    "action"  : "REMOVE",
                    "item_id" : item_id,
                    "name"    : cart_item.name,
                    "category": cart_item.category,
                    "price"   : cart_item.price,
                    "quantity": qty,
                })
            self._refresh_cart()

        make_btn(body, "Confirm Remove", confirm_remove,
                 color=DANGER, fg=TEXT_LIGHT, pad=(12, 8)).pack(fill="x", pady=(4, 0))
        qty_e.focus_set()
        dlg.bind("<Return>", lambda e: confirm_remove())

    def _undo_action(self):
        if self.store.undo_stack.is_empty():
            messagebox.showinfo("Undo", "Nothing to undo.", parent=self)
            return
        # peek = look at top without popping
        last   = self.store.undo_stack._data[-1]
        action = last["action"]
        name   = last["name"]
        qty    = last["quantity"]
        msg = (f"Undo: remove {qty}x '{name}' from cart?"
               if action == "ADD" else
               f"Undo: add {qty}x '{name}' back to cart?")
        if messagebox.askyesno("Confirm Undo", msg, parent=self):
            self.store.undo_last_action()
            self._refresh_cart()

    def _apply_promo(self):
        code = self.promo_entry.get().strip().upper()
        if not code:
            messagebox.showwarning("Promo Code", "Please enter a promo code.", parent=self)
            return
        if self.store.promo_used:
            messagebox.showwarning("Promo Code",
                f"You can only use 1 promo code per transaction.\n"
                f"Remove '{self.store.promo_used}' first before applying a new one.",
                parent=self)
            return
        if self.store.apply_promo(code):
            self.promo_entry.delete(0, "end")
            self._refresh_cart()
        else:
            messagebox.showerror("Invalid Code",
                f"'{code}' is not a valid promo code.\n\nValid codes: SAVE10, STUDENT15, NUFV30, BACKTOSCHOOL45",
                parent=self)

    def _remove_promo(self):
        if self.store.discount == 0:
            messagebox.showinfo("Promo", "No promo code applied.", parent=self)
            return
        self.store.remove_promo()
        self._refresh_cart()

    def _checkout(self):
        if self.store.cart.is_empty():
            messagebox.showwarning("Empty Cart",
                "Your cart is empty. Add items before checking out.", parent=self)
            return
        _, _, final = self.store.get_final_total()
        method = self.pay_method.get()
        if   method == "Cash":     self._pay_cash_dialog(final)
        elif method == "Card":     self._pay_card_dialog(final)
        elif method == "E-Wallet": self._pay_ewallet_dialog(final)

    # ── PAYMENT DIALOGS ────────────────────────────────────
    def _pay_cash_dialog(self, amount_due):
        dlg = tk.Toplevel(self)
        dlg.title("Cash Payment")
        dlg.resizable(False, False)
        dlg.configure(bg=BG_DARK)
        dlg.grab_set()
        center_win(dlg, 360, 260)
        tk.Frame(dlg, bg=ACCENT, height=4).pack(fill="x")
        body = tk.Frame(dlg, bg=BG_DARK, padx=28, pady=20)
        body.pack(fill="both", expand=True)
        tk.Label(body, text="Cash Payment", bg=BG_DARK, fg=ACCENT,
                 font=("Georgia", 15, "bold")).pack(anchor="w")
        tk.Label(body, text=f"Amount Due: ₱{amount_due:.2f}",
                 bg=BG_DARK, fg=TEXT_LIGHT, font=FONT_BODY).pack(anchor="w", pady=(6, 14))
        tk.Label(body, text="Enter Cash Amount (₱)", bg=BG_DARK, fg=TEXT_DIM,
                 font=FONT_HEAD).pack(anchor="w")
        cash_var = tk.StringVar()
        cash_e   = make_entry(body, width=30)
        cash_e.config(textvariable=cash_var)
        cash_e.pack(fill="x", ipady=7, pady=(4, 8))
        err = tk.Label(body, text="", bg=BG_DARK, fg=DANGER, font=FONT_SMALL)
        err.pack(anchor="w")

        def confirm():
            try:
                cash = float(cash_var.get().strip())
                if cash < amount_due:
                    err.config(text=f"⚠  Minimum ₱{amount_due:.2f} required.")
                    return
            except ValueError:
                err.config(text="⚠  Please enter a valid amount.")
                return
            change = cash - amount_due
            dlg.destroy()
            self._finalize_payment("Cash", amount_due,
                                   extra=f"Cash: ₱{cash:.2f}  |  Change: ₱{change:.2f}")

        make_btn(body, "Confirm Payment", confirm).pack(fill="x", pady=(10, 0))
        cash_e.focus_set()
        dlg.bind("<Return>", lambda e: confirm())

    def _pay_card_dialog(self, amount_due):
        dlg = tk.Toplevel(self)
        dlg.title("Card Payment")
        dlg.resizable(False, False)
        dlg.configure(bg=BG_DARK)
        dlg.grab_set()
        center_win(dlg, 360, 260)
        tk.Frame(dlg, bg=ACCENT, height=4).pack(fill="x")
        body = tk.Frame(dlg, bg=BG_DARK, padx=28, pady=20)
        body.pack(fill="both", expand=True)
        tk.Label(body, text="Card Payment", bg=BG_DARK, fg=ACCENT,
                 font=("Georgia", 15, "bold")).pack(anchor="w")
        tk.Label(body, text=f"Amount Due: ₱{amount_due:.2f}",
                 bg=BG_DARK, fg=TEXT_LIGHT, font=FONT_BODY).pack(anchor="w", pady=(6, 14))
        tk.Label(body, text="Card Number (16 digits)", bg=BG_DARK, fg=TEXT_DIM,
                 font=FONT_HEAD).pack(anchor="w")
        card_var = tk.StringVar()
        card_e   = make_entry(body, show="●", width=30)
        card_e.config(textvariable=card_var)
        card_e.pack(fill="x", ipady=7, pady=(4, 8))
        err = tk.Label(body, text="", bg=BG_DARK, fg=DANGER, font=FONT_SMALL)
        err.pack(anchor="w")

        def confirm():
            num = card_var.get().strip().replace(" ", "")
            if len(num) != 16 or not num.isdigit():
                err.config(text="⚠  Must be exactly 16 digits.")
                return
            masked = "●●●● ●●●● ●●●● " + num[-4:]
            dlg.destroy()
            self._finalize_payment("Card", amount_due, extra=f"Card: {masked}")

        make_btn(body, "Confirm Payment", confirm).pack(fill="x", pady=(10, 0))
        card_e.focus_set()
        dlg.bind("<Return>", lambda e: confirm())

    def _pay_ewallet_dialog(self, amount_due):
        dlg = tk.Toplevel(self)
        dlg.title("E-Wallet Payment")
        dlg.resizable(False, False)
        dlg.configure(bg=BG_DARK)
        dlg.grab_set()
        center_win(dlg, 380, 320)
        tk.Frame(dlg, bg=ACCENT, height=4).pack(fill="x")
        body = tk.Frame(dlg, bg=BG_DARK, padx=28, pady=20)
        body.pack(fill="both", expand=True)
        tk.Label(body, text="E-Wallet Payment", bg=BG_DARK, fg=ACCENT,
                 font=("Georgia", 15, "bold")).pack(anchor="w")
        tk.Label(body, text=f"Amount Due: ₱{amount_due:.2f}",
                 bg=BG_DARK, fg=TEXT_LIGHT, font=FONT_BODY).pack(anchor="w", pady=(6, 12))
        tk.Label(body, text="Select E-Wallet", bg=BG_DARK, fg=TEXT_DIM, font=FONT_HEAD).pack(anchor="w")
        wallet_var = tk.StringVar(value="GCash")
        for w_name in ("GCash", "Maya", "ShopeePay"):
            tk.Radiobutton(body, text=w_name, variable=wallet_var, value=w_name,
                           bg=BG_DARK, fg=TEXT_LIGHT, selectcolor=BG_CARD,
                           activebackground=BG_DARK, font=FONT_BODY).pack(anchor="w")
        tk.Label(body, text="Reference Number (9 digits)", bg=BG_DARK, fg=TEXT_DIM,
                 font=FONT_HEAD).pack(anchor="w", pady=(10, 0))
        ref_var = tk.StringVar()
        ref_e   = make_entry(body, width=30)
        ref_e.config(textvariable=ref_var)
        ref_e.pack(fill="x", ipady=7, pady=(4, 8))
        err = tk.Label(body, text="", bg=BG_DARK, fg=DANGER, font=FONT_SMALL)
        err.pack(anchor="w")

        def confirm():
            ref = ref_var.get().strip()
            if len(ref) != 9 or not ref.isdigit():
                err.config(text="⚠  Reference number must be exactly 9 digits.")
                return
            wname = wallet_var.get()
            dlg.destroy()
            self._finalize_payment(wname, amount_due, extra=f"Ref No.: {ref}")

        make_btn(body, "Confirm Payment", confirm).pack(fill="x", pady=(10, 0))
        ref_e.focus_set()
        dlg.bind("<Return>", lambda e: confirm())

    # ── FINALIZE + RECEIPT ─────────────────────────────────
    def _finalize_payment(self, method, amount_due, extra=""):
        import datetime as dt
        now    = dt.datetime.now()
        dt_str = now.strftime("%Y-%m-%d %I:%M:%S %p")
        total, discounted, final = self.store.get_final_total()

        items_record = []
        for item_data in self.store.cart.iter_items():
            items_record.append({
                "name"    : item_data["name"],
                "qty"     : item_data["qty"],
                "subtotal": item_data["subtotal"],
            })
            inv_item = self.store.inventory.search(item_data["item_id"])
            if inv_item is not None:
                inv_item.quantity = max(0, inv_item.quantity - item_data["qty"])

        # Enqueue to history with same keys system.py uses
        self.store.history.enqueue({
            "datetime"  : dt_str,
            "method"    : method,
            "total"     : total,
            "discount"  : self.store.discount,
            "amount_due": final,
            "total_paid": final,
            "items"     : items_record,
        })
        self.store.cart.clear()
        self.store.discount   = 0
        self.store.promo_used = ""
        self.store.undo_stack.clear()

        self._show_receipt(dt_str, method, items_record,
                           total, discounted, final, extra)

    def _show_receipt(self, dt_str, method, items, total,
                      discounted, final, extra):
        dlg = tk.Toplevel(self)
        dlg.title("Receipt")
        dlg.resizable(False, False)
        dlg.configure(bg=BG_DARK)
        dlg.grab_set()
        center_win(dlg, 480, 560)

        tk.Frame(dlg, bg=ACCENT, height=5).pack(fill="x")

        canvas = tk.Canvas(dlg, bg=BG_DARK, bd=0, highlightthickness=0)
        vsb    = ttk.Scrollbar(dlg, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        body = tk.Frame(canvas, bg=BG_DARK, padx=30, pady=20)
        win_id = canvas.create_window((0, 0), window=body, anchor="nw")
        body.bind("<Configure>",
                  lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>",
                    lambda e: canvas.itemconfig(win_id, width=e.width))

        tk.Label(body, text="✦ NUMART", bg=BG_DARK, fg=ACCENT,
                 font=("Georgia", 20, "bold")).pack()
        tk.Label(body, text="Study smart. Shop smart.",
                 bg=BG_DARK, fg=TEXT_DIM, font=FONT_SUB).pack()
        separator(body, BORDER).pack(fill="x", pady=10)

        for label, val in [("Date/Time", dt_str),
                           ("Payment",   method + (f"  |  {extra}" if extra else ""))]:
            r = tk.Frame(body, bg=BG_DARK); r.pack(fill="x", pady=2)
            tk.Label(r, text=f"{label}:", bg=BG_DARK, fg=TEXT_DIM,
                     font=FONT_SMALL, width=12, anchor="w").pack(side="left")
            tk.Label(r, text=val, bg=BG_DARK, fg=TEXT_LIGHT,
                     font=FONT_SMALL, anchor="w").pack(side="left")

        separator(body, BORDER).pack(fill="x", pady=10)

        # ── item table using grid for proper column alignment ──
        tbl = tk.Frame(body, bg=BG_DARK)
        tbl.pack(fill="x")
        tbl.columnconfigure(0, weight=1)
        tbl.columnconfigure(1, minsize=50)
        tbl.columnconfigure(2, minsize=90)

        hdr_row = tk.Frame(tbl, bg=BG_CARD)
        hdr_row.grid(row=0, column=0, columnspan=3, sticky="ew")
        hdr_row.columnconfigure(0, weight=1)
        hdr_row.columnconfigure(1, minsize=50)
        hdr_row.columnconfigure(2, minsize=90)
        tk.Label(hdr_row, text="Item",     bg=BG_CARD, fg=ACCENT,
                 font=FONT_HEAD, anchor="w", padx=6, pady=4).grid(row=0, column=0, sticky="ew")
        tk.Label(hdr_row, text="Qty",      bg=BG_CARD, fg=ACCENT,
                 font=FONT_HEAD, anchor="center", padx=4, pady=4).grid(row=0, column=1, sticky="ew")
        tk.Label(hdr_row, text="Subtotal", bg=BG_CARD, fg=ACCENT,
                 font=FONT_HEAD, anchor="e", padx=6, pady=4).grid(row=0, column=2, sticky="ew")

        for r_idx, it in enumerate(items, start=1):
            bg = ROW_ODD if r_idx % 2 == 1 else ROW_EVEN
            item_row = tk.Frame(tbl, bg=bg)
            item_row.grid(row=r_idx, column=0, columnspan=3, sticky="ew")
            item_row.columnconfigure(0, weight=1)
            item_row.columnconfigure(1, minsize=50)
            item_row.columnconfigure(2, minsize=90)
            tk.Label(item_row, text=it["name"],               bg=bg, fg=TEXT_LIGHT,
                     font=FONT_SMALL, anchor="w",      padx=6, pady=3).grid(row=0, column=0, sticky="ew")
            tk.Label(item_row, text=str(it["qty"]),           bg=bg, fg=TEXT_DIM,
                     font=FONT_SMALL, anchor="center", padx=4).grid(row=0, column=1, sticky="ew")
            tk.Label(item_row, text=f"₱{it['subtotal']:.2f}", bg=bg, fg=TEXT_LIGHT,
                     font=FONT_SMALL, anchor="e",      padx=6).grid(row=0, column=2, sticky="ew")

        separator(body, BORDER).pack(fill="x", pady=10)

        # ── totals section aligned with a two-column grid ──
        totals = tk.Frame(body, bg=BG_DARK)
        totals.pack(fill="x")
        totals.columnconfigure(0, weight=1)
        totals.columnconfigure(1, minsize=90)
        for t_idx, (label, val, color, is_bold) in enumerate([
            ("Subtotal",   f"₱{total:.2f}",       TEXT_LIGHT, False),
            ("Discount",   f"-₱{discounted:.2f}",  SUCCESS,    False),
            ("TOTAL PAID", f"₱{final:.2f}",         ACCENT,     True),
        ]):
            lbl_font = FONT_HEAD if is_bold else FONT_SMALL
            val_font = ("Georgia", 12, "bold") if is_bold else FONT_SMALL
            lbl_fg   = TEXT_LIGHT if is_bold else TEXT_DIM
            tk.Label(totals, text=label, bg=BG_DARK, fg=lbl_fg,
                     font=lbl_font, anchor="w", pady=2).grid(row=t_idx, column=0, sticky="ew")
            tk.Label(totals, text=val,   bg=BG_DARK, fg=color,
                     font=val_font, anchor="e", padx=6).grid(row=t_idx, column=1, sticky="ew")

        separator(body, BORDER).pack(fill="x", pady=10)
        tk.Label(body, text="Thank you for shopping at NUmart!",
                 bg=BG_DARK, fg=TEXT_DIM, font=FONT_SUB).pack()

        def close_and_refresh():
            dlg.destroy()
            self._show_cart()

        make_btn(body, "Done  ✓", close_and_refresh).pack(fill="x", pady=(14, 0))

    # ── HISTORY ────────────────────────────────────────────
    def _show_history(self):
        self._clear_content()
        self._set_active_nav("history")
        f = self.content

        hdr = tk.Frame(f, bg=BG_DARK, pady=20, padx=30)
        hdr.pack(fill="x")
        tk.Label(hdr, text="My Transactions", bg=BG_DARK, fg=TEXT_LIGHT,
                 font=FONT_TITLE).pack(side="left")
        separator(f, BORDER).pack(fill="x", padx=30)

        scroll_area = tk.Frame(f, bg=BG_DARK)
        scroll_area.pack(fill="both", expand=True, padx=30, pady=16)

        canvas = tk.Canvas(scroll_area, bg=BG_DARK, bd=0, highlightthickness=0)
        vsb    = ttk.Scrollbar(scroll_area, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        inner  = tk.Frame(canvas, bg=BG_DARK)
        win_id = canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        if self.store.history.is_empty():
            tk.Label(inner, text="No transactions yet.",
                     bg=BG_DARK, fg=TEXT_DIM, font=FONT_BODY, pady=40).pack()
        else:
            for i, tx in enumerate(self.store.history._data, 1):
                card = tk.Frame(inner, bg=BG_CARD, pady=14, padx=18)
                card.pack(fill="x", pady=(0, 12))

                top_row = tk.Frame(card, bg=BG_CARD); top_row.pack(fill="x")
                tk.Label(top_row, text=f"Transaction #{i}",
                         bg=BG_CARD, fg=ACCENT, font=("Georgia", 12, "bold")).pack(side="left")
                tk.Label(top_row, text=tx["datetime"],
                         bg=BG_CARD, fg=TEXT_DIM, font=FONT_SMALL).pack(side="right")

                separator(card, BORDER).pack(fill="x", pady=8)

                info_row = tk.Frame(card, bg=BG_CARD); info_row.pack(fill="x")
                # Use "amount_due" key if present, else fall back to "total_paid"
                amount_due_val = tx.get("amount_due", tx.get("total_paid", tx.get("total", 0)))
                for label, val in [("Payment",    tx["method"]),
                                   ("Subtotal",   f"₱{tx['total']:.2f}"),
                                   ("Total Paid", f"₱{amount_due_val:.2f}")]:
                    col_f = tk.Frame(info_row, bg=BG_CARD, padx=12); col_f.pack(side="left")
                    tk.Label(col_f, text=label, bg=BG_CARD, fg=TEXT_DIM, font=FONT_SMALL).pack(anchor="w")
                    tk.Label(col_f, text=val,   bg=BG_CARD, fg=TEXT_LIGHT, font=FONT_BODY).pack(anchor="w")

                separator(card, BORDER).pack(fill="x", pady=8)

                hdr_row = tk.Frame(card, bg=BG_DARK); hdr_row.pack(fill="x")
                for txt, w3 in [("Name", 22), ("Qty", 6), ("Subtotal", 12)]:
                    tk.Label(hdr_row, text=txt, bg=BG_DARK, fg=ACCENT,
                             font=FONT_HEAD, width=w3, anchor="w", padx=4, pady=3).pack(side="left")
                for item in tx["items"]:
                    ir = tk.Frame(card, bg=BG_CARD); ir.pack(fill="x")
                    tk.Label(ir, text=item["name"], bg=BG_CARD, fg=TEXT_LIGHT,
                             font=FONT_SMALL, width=22, anchor="w", padx=4, pady=2).pack(side="left")
                    tk.Label(ir, text=str(item["qty"]), bg=BG_CARD, fg=TEXT_DIM,
                             font=FONT_SMALL, width=6, anchor="w", padx=4).pack(side="left")
                    tk.Label(ir, text=f"₱{item['subtotal']:.2f}", bg=BG_CARD,
                             fg=TEXT_LIGHT, font=FONT_SMALL, width=12, anchor="w", padx=4).pack(side="left")


# ─── ENTRY POINT ───────────────────────────────────────────
if __name__ == "__main__":
    NUmartApp()
