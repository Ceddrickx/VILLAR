# 🎒 MP5 — NUmart Shopping Cart System
> **Data Structures and Algorithms | IT-252 | Term 3 | A.Y. 2025–2026**

---

## 📌 Project Overview
A terminal-based **Shopping Cart System** built in Python that simulates buyer login, item browsing, cart management, checkout, and payment for **NUmart** — a school supplies store. Each core module applies a specific data structure discussed in class.

---

## 📁 File Structure
```
shopping-cart-system/
│
├── main.py          ← Entry point — CLI menus and user interaction (run this)
├── system.py        ← Core logic — NUmart class, login, cart, promo, payment, receipt
├── structures.py    ← Data structures — LinkedList, CartLinkedList, Stack, Queue
└── README.md
```

---

## 👥 Member Distribution Summary

> **Group 4**
> Cachapero, Ecks Matthew | Feleo, Alyanna Gabrinne | Isaac, Raphael | Naelgas, Kirby Wayne | Villar, Kim Cedrick

**Coverage rule:** The line ranges below cover `main.py` lines 1-254, `structures.py` lines 1-240, and `system.py` lines 1-461 with no skipped source lines. Comments, imports, blank separators, and section markers are included in the nearest related role.

### Member 1 - Isaac, Raphael (Total: 228 lines)
**Role:** Project Lead / Inventory & Main Menu

#### `main.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `main.py` | Lines 1-31 | Sets up the CLI file, shared display helpers, and the inventory browsing screen. |
| `main.py` | Lines 209-254 | Controls the main menu loop and starts the application after login. |

#### `structures.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `structures.py` | Lines 1-5 | Documents the data-structure module and begins the inventory linked-list section. |
| `structures.py` | Lines 6-16 | Defines `ItemNode`, the inventory item node used by the catalog linked list. |
| `structures.py` | Lines 17-65 | Defines `LinkedList` operations for inserting, searching, displaying, and checking inventory items. |

#### `system.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `system.py` | Lines 1-7 | Documents the system module and imports the required libraries and data structures. |
| `system.py` | Lines 15-38 | Defines buyer accounts and initializes the `NUmart` class with inventory, cart, undo stack, and history. |
| `system.py` | Lines 39-70 | Preloads the 25 school supply items into the inventory linked list. |
| `system.py` | Lines 71-93 | Handles buyer login validation until a valid account is entered. |

### Member 2 - Naelgas, Kirby Wayne (Total: 352 lines)
**Role:** Cart Operations & Undo Feature

#### `main.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `main.py` | Lines 32-141 | Provides the shopping cart menu for adding, removing, viewing, and undoing cart actions. |

#### `structures.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `structures.py` | Lines 66-76 | Defines `CartNode`, the node structure used for each cart item. |
| `structures.py` | Lines 77-175 | Defines `CartLinkedList` operations for adding, removing, searching, displaying, totaling, iterating, and clearing cart items. |
| `structures.py` | Lines 176-196 | Defines `Stack`, the LIFO structure used to support undo operations. |

#### `system.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `system.py` | Lines 94-127 | Adds items to the cart with stock validation and undo-stack tracking. |
| `system.py` | Lines 128-154 | Removes items from the cart and records the action for undo. |
| `system.py` | Lines 155-168 | Displays cart contents with total and discount information when applicable. |
| `system.py` | Lines 169-204 | Reverses the last add or remove action using the undo stack. |

### Member 3 - Villar, Kim Cedrick (Total: 115 lines)
**Role:** Price Calculation & Promo Codes

#### `main.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `main.py` | Lines 142-190 | Provides the price summary and promo-code menu for viewing totals, applying codes, and removing codes. |

#### `system.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `system.py` | Lines 8-14 | Defines the valid promo codes and their discount percentages. |
| `system.py` | Lines 205-223 | Applies valid promo codes and updates the active discount. |
| `system.py` | Lines 224-232 | Removes the currently applied promo code and resets the discount. |
| `system.py` | Lines 233-239 | Calculates subtotal, discount amount, and final payable total. |
| `system.py` | Lines 240-263 | Displays the full price summary with promo and discount details. |

### Member 4 - Cachapero, Ecks Matthew (Total: 150 lines)
**Role:** Payment Simulation

#### `main.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `main.py` | Lines 191-201 | Opens the payment flow after showing the current price summary. |

#### `system.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `system.py` | Lines 264-305 | Handles payment method selection and routes the user to the chosen payment flow. |
| `system.py` | Lines 306-338 | Processes cash payment and computes change. |
| `system.py` | Lines 339-362 | Processes card payment with 16-digit card-number validation. |
| `system.py` | Lines 363-402 | Processes e-wallet payment through GCash, Maya, or ShopeePay reference validation. |

### Member 5 - Feleo, Alyanna Gabrinne (Total: 110 lines)
**Role:** Receipt & Transaction History

#### `main.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `main.py` | Lines 202-208 | Provides the transaction history menu and displays stored completed transactions. |

#### `structures.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `structures.py` | Lines 197-240 | Defines `Queue`, the FIFO structure used to store and display transaction history. |

#### `system.py`
| File name | Line of code | Short concise explanation |
|-----------|--------------|---------------------------|
| `system.py` | Lines 403-461 | Generates the receipt, deducts inventory quantities, stores the transaction, and resets checkout state. |

**Note:** The previous task item "Review and merge all Pull Requests" is not included because it is a GitHub activity and has no verifiable function, class, or line number in the provided Python files.

---

## 🗂️ Data Structures Used

| Data Structure | Defined In | Purpose |
|----------------|------------|---------|
| `LinkedList` | `structures.py` | Inventory catalog (25 items) |
| `CartLinkedList` | `structures.py` | Shopping cart items |
| `Stack` | `structures.py` | Undo last cart action (LIFO) |
| `Queue` | `structures.py` | Transaction history (FIFO) |

---

## 🛠️ System Features
- ✅ Buyer login with username/password and 3-attempt limit
- ✅ Browse 25 pre-loaded school supply items
- ✅ Add and remove items from cart with stock validation
- ✅ Undo last cart action
- ✅ Apply and remove promo codes (SAVE10, STUDENT15, NUFV30, BACKTOSCHOOL45)
- ✅ Full price summary with discount breakdown
- ✅ Cash, Card, and E-Wallet (GCash, Maya, ShopeePay) payment simulation
- ✅ Formatted receipt generation on terminal
- ✅ Transaction history stored and viewable per session
- ✅ Input validation and error handling throughout

---

## 💳 Promo Codes
| Code | Discount |
|------|----------|
| `SAVE10` | 10% off |
| `STUDENT15` | 15% off |
| `NUFV30` | 30% off |
| `BACKTOSCHOOL45` | 45% off |

---

## 📅 Presentation Details
- **Dates:** June 1 – June 2
- **Language:** Python only
- **Interface:** Terminal / Command Line (PyCharm or VS Code)

---

## ❓ Common Q&A Your Professor Might Ask

**Q1: Why use a Singly Linked List for the inventory instead of a Python list or dictionary?**
A linked list demonstrates the data structure concept directly — each `ItemNode` holds a pointer to the next node. Traversal, insertion at the tail, and deletion by ID are all done manually without built-in shortcuts. This shows the underlying mechanics of a linked list rather than just using Python's native structures.

**Q2: Why are there two separate linked lists — `LinkedList` and `CartLinkedList`?**
They serve different purposes. `LinkedList` is the inventory — it is built at startup and only searched or displayed during shopping. `CartLinkedList` needs to add items, merge quantities when the same item is added twice, remove items, compute totals, and clear itself after checkout. Keeping them separate means each class is focused on its own behavior, and changes to cart logic don't touch inventory logic.

**Q3: How does `add_item` in `CartLinkedList` handle adding the same item twice?**
It calls `search()` first. If the item already exists in the cart, it just adds the new quantity to the existing node's `quantity` field — no new node is created. Only if the item is not yet in the cart does it append a new `CartNode`.

**Q4: How does `add_to_cart` in `system.py` prevent a user from exceeding available stock across multiple add actions?**
It checks `already_in_cart = cart_item.quantity if cart_item else 0` and then computes `total_requested = already_in_cart + quantity`. If `total_requested > item.quantity` in inventory, it calculates the remaining available and returns `"maxed"` or `False` accordingly. This means even if the user adds 5 units, goes back, and tries to add 5 more when only 8 exist, the second add is blocked.

**Q5: Why does `remove_from_cart` save item details before calling `remove_item`?**
Once a node is removed from the cart, its data is gone. The undo action dict needs `category` and `price` to reconstruct the exact cart entry if the user undoes the removal. Saving them before the removal ensures undo can restore the original values even if the inventory item was edited between the removal and the undo.

**Q6: Why does the undo feature use a Stack instead of a list or queue?**
Stack is LIFO — last in, first out. The most recently performed action should always be the first one that can be undone. A queue would undo in the wrong order — it would try to reverse the oldest action first. A stack's `pop()` naturally gives back the last pushed action.

**Q7: What happens if the user undoes an add that was partially filled — e.g., they added 3 units and the stack says to undo 3, but they manually removed 2 in between?**
`undo_last_action` checks `cart_item.quantity` against the undo quantity. If the current cart quantity is greater than the quantity to undo, it subtracts; if it is equal or less, it removes the item entirely. This prevents the cart from going to a negative quantity.

**Q8: Why does transaction history use a Queue?**
Queue is FIFO — first in, first out. Transactions should be displayed in the order they happened, oldest first. The Queue's `enqueue` adds to the back and `display` reads from index 0 forward, preserving chronological order naturally.

**Q9: Why does `get_final_total` return three values instead of just the final?**
All three values — `total`, `discounted`, and `final` — are needed in different places. `display_price_summary` shows all three. `process_payment` needs `final` for the Amount Due display. `_generate_receipt` needs all three to print the full receipt breakdown. Returning them together avoids recomputing the same values multiple times.

**Q10: How does the promo code system prevent a user from applying two codes at once?**
`menu_price_summary` checks `store.promo_used` before calling `apply_promo`. If a code is already applied, it tells the user to remove it first. `apply_promo` itself also only sets `promo_used` when a code is valid, so the state always reflects at most one active promo.

**Q11: What does `max(0, inv_item.quantity - item_data["qty"])` protect against in `_generate_receipt`?**
It ensures inventory quantity can never go below zero. Without the `max(0, ...)` guard, a race condition or a logic bug could result in a negative stock number. The guard clamps the result to zero as a minimum, which is valid boundary protection.

**Q12: What happens to the undo stack after a successful checkout?**
`_generate_receipt` replaces `self.undo_stack` with a fresh `Stack()` at line 474. This makes sense because the cart was cleared — there is nothing in the cart to undo anymore, and keeping old actions would be confusing or incorrect for the next transaction.

**Q13: Why does `buyer_login` decrement attempts on a wrong-length password rather than just warning?**
Because a wrong-length password is an incorrect login attempt — it fails the format check which is part of the credential validation. The code on lines 87–94 explicitly decrements `attempts` and prints remaining count, treating it the same as wrong credentials.
ENDOFFILE
echo "Done"
