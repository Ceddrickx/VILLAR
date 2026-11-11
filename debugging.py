# add a remove() method to LinkedList in structures.py
def remove(self, item_id):
    if self.head is None:
        return None
    if self.head.item_id == item_id:
        removed = self.head
        self.head = self.head.next
        return removed
    current = self.head
    while current.next is not None:
        if current.next.item_id == item_id:
            removed = current.next
            current.next = current.next.next
            return removed
        current = current.next
    return None

# under store = NUmart()
# call store.inventory.remove("025")


###########################################################################################

# add a add_item() method to LinkedList in structures.py
def add_item(self, item_id, name, category, price, quantity, expiration="None"):
    if self.search(item_id) is not None:
        return False
    self.insert(item_id, name, category, price, quantity, expiration)
    return True

# under store = NUmart()
""" store.inventory.add_item(
    "026",
    "Scientific Calculator",
    "Tools",
    350.00,
    20,
    "None"
) """

