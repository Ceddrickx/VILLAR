# widgets.py
# Group 4 - MP5
# Reusable widget factory functions for NUmart GUI

import tkinter as tk
from constants import (
    ACCENT, ACCENT2, BG_PANEL, BG_CARD, BG_DARK,
    TEXT_LIGHT, TEXT_DIM, TEXT_DARK, BORDER, DANGER,
    FONT_BTN, FONT_SMALL
)


def make_btn(parent, text, cmd, color=ACCENT, fg=TEXT_DARK,
             font=FONT_BTN, pad=(16, 8)):
    """Standard NUmart gold button with hover effect."""
    b = tk.Button(parent, text=text, command=cmd,
                  bg=color, fg=fg, font=font,
                  relief="flat", cursor="hand2",
                  activebackground=ACCENT2, activeforeground=TEXT_DARK,
                  padx=pad[0], pady=pad[1], bd=0)
    b.bind("<Enter>", lambda e: b.config(bg=ACCENT2))
    b.bind("<Leave>", lambda e: b.config(bg=color))
    return b


def make_entry(parent, show=None, width=28):
    """Plain styled entry (used for simple inline inputs)."""
    return tk.Entry(parent, bg="#1e3a5f", fg=TEXT_LIGHT,
                    insertbackground=ACCENT, font=("Courier New", 10),
                    relief="flat", bd=0, highlightthickness=1,
                    highlightbackground=BORDER, highlightcolor=ACCENT,
                    width=width, show=show)


def make_bordered_entry(parent, icon, show=None, border_color=None):
    """
    Gold-bordered icon entry — matches the LoginWindow field style.
    Returns (outer_frame, entry_widget).
    Pack outer_frame yourself after calling this.
    """
    if border_color is None:
        border_color = ACCENT
    outer = tk.Frame(parent, bg=border_color, padx=2, pady=2)
    inner = tk.Frame(outer, bg=BG_PANEL)
    inner.pack(fill="both", expand=True)
    tk.Label(inner, text=icon, bg=BG_PANEL, fg=border_color,
             font=("Segoe UI Emoji", 14), padx=10).pack(side="left")
    tk.Frame(inner, bg=BORDER, width=1).pack(side="left", fill="y", pady=6)
    entry = tk.Entry(inner, bg=BG_PANEL, fg=TEXT_LIGHT,
                     insertbackground=ACCENT, font=("Helvetica", 11),
                     relief="flat", bd=0, show=show)
    entry.pack(side="left", fill="both", expand=True, ipady=10, padx=10)
    return outer, entry


def make_bordered_entry_with_toggle(parent, icon, border_color=None):
    """
    Gold-bordered icon entry with an eye-toggle button (for masked inputs).
    Returns (outer_frame, entry_widget).
    Pack outer_frame yourself after calling this.
    """
    if border_color is None:
        border_color = ACCENT
    outer = tk.Frame(parent, bg=border_color, padx=2, pady=2)
    inner = tk.Frame(outer, bg=BG_PANEL)
    inner.pack(fill="both", expand=True)
    tk.Label(inner, text=icon, bg=BG_PANEL, fg=border_color,
             font=("Segoe UI Emoji", 14), padx=10).pack(side="left")
    tk.Frame(inner, bg=BORDER, width=1).pack(side="left", fill="y", pady=6)
    entry = tk.Entry(inner, bg=BG_PANEL, fg=TEXT_LIGHT,
                     insertbackground=ACCENT, font=("Helvetica", 11),
                     relief="flat", bd=0, show="●")
    entry.pack(side="left", fill="both", expand=True, ipady=10, padx=10)
    _state = [False]
    def _toggle():
        _state[0] = not _state[0]
        entry.config(show="" if _state[0] else "●")
    eye_btn = tk.Button(inner, text="👁", bg=BG_PANEL, fg=border_color,
                        font=("Segoe UI Emoji", 13), relief="flat", bd=0,
                        cursor="hand2", activebackground=BG_PANEL,
                        command=_toggle, padx=8)
    eye_btn.pack(side="right", padx=4)
    return outer, entry


def make_section_label(parent, text, bg=None):
    """Canonical bold field label for use above any entry widget."""
    if bg is None:
        bg = BG_DARK
    return tk.Label(parent, text=text, bg=bg, fg=TEXT_LIGHT,
                    font=("Georgia", 11, "bold"))


def make_amount_card(parent, amount):
    """
    Elevated 'AMOUNT DUE' display card for payment dialogs.
    Returns the card frame — pack it yourself.
    """
    card = tk.Frame(parent, bg=BG_CARD, padx=14, pady=10)
    tk.Label(card, text="AMOUNT DUE", bg=BG_CARD, fg=TEXT_DIM,
             font=("Courier New", 8, "bold")).pack(anchor="w")
    tk.Label(card, text=f"₱{amount:.2f}", bg=BG_CARD, fg=ACCENT,
             font=("Georgia", 20, "bold")).pack(anchor="w")
    return card


def make_empty_state(parent, icon, title, subtitle):
    """
    Polished empty-state card with icon, heading, and subtext.
    Returns the card frame — pack it yourself.
    """
    card = tk.Frame(parent, bg=BG_CARD, padx=40, pady=40)
    tk.Label(card, text=icon, bg=BG_CARD,
             font=("Segoe UI Emoji", 36)).pack(pady=(0, 12))
    tk.Label(card, text=title, bg=BG_CARD, fg=TEXT_LIGHT,
             font=("Georgia", 14, "bold")).pack()
    tk.Label(card, text=subtitle, bg=BG_CARD, fg=TEXT_DIM,
             font=FONT_SMALL).pack(pady=(4, 0))
    return card


def separator(parent, color=BORDER):
    """1px horizontal divider line."""
    return tk.Frame(parent, bg=color, height=1)


def center_win(win, w, h):
    """Center a Toplevel window on screen."""
    win.update_idletasks()
    sw = win.winfo_screenwidth()
    sh = win.winfo_screenheight()
    win.geometry(f"{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}")


def bind_mousewheel(canvas):
    """Bind mousewheel scrolling to a canvas on all platforms."""
    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
    def _on_button4(event):
        canvas.yview_scroll(-1, "units")
    def _on_button5(event):
        canvas.yview_scroll(1, "units")
    canvas.bind("<MouseWheel>", _on_mousewheel)
    canvas.bind("<Button-4>",   _on_button4)
    canvas.bind("<Button-5>",   _on_button5)
