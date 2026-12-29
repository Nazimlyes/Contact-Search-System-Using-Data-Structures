class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Node:
    def __init__(self, contact):
        self.contact = contact
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, contact):
        node = Node(contact)
        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

    def show(self, reverse=False):
        if not self.head:
            print("No contacts.")
            return
        cur = self.tail if reverse else self.head
        while cur:
            print(cur.contact)
            cur = cur.prev if reverse else cur.next


def has_substring(text, sub):
    t, p = text.lower(), sub.lower()
    if not p:
        return True
    for i in range(len(t) - len(p) + 1):
        if all(t[i + j] == p[j] for j in range(len(p))):
            return True
    return False


class ContactBook:
    def __init__(self):
        self.dll = DoublyLinkedList()
        self.by_name = {}

    def add(self, name, phone):
        key = name.strip().lower()
        if key in self.by_name:
            print("Contact already exists.")
            return
        contact = Contact(name.strip(), phone.strip())
        self.dll.append(contact)
        self.by_name[key] = contact
        print("Contact added.")

    def search_keyword(self, kw):
        found = False
        cur = self.dll.head
        while cur:
            if has_substring(cur.contact.name, kw):
                print(f"Match found: {cur.contact}")
                found = True
            cur = cur.next
        if not found:
            print("No match found.")

    def search_exact(self, name):
        contact = self.by_name.get(name.strip().lower())
        print(f"Contact found: {contact}" if contact else "Contact not found.")


def main():
    book = ContactBook()
    while True:
        print("\n1. Add Contact\n2. Search by Keyword\n3. Search by Exact Name\n4. View All (Forward)\n5. View All (Backward)\n6. Exit")
        opt = input("\nEnter option: ").strip()
        if opt == "1":
            book.add(input("Name: "), input("Phone: "))
        elif opt == "2":
            book.search_keyword(input("Search keyword: "))
        elif opt == "3":
            book.search_exact(input("Exact name: "))
        elif opt == "4":
            book.dll.show(reverse=False)
        elif opt == "5":
            book.dll.show(reverse=True)
        elif opt == "6":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()