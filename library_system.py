books = {"Python Basics": 5, "Maths XI": 3, "Chemistry XI": 4}

while True:
    print("\n1. Show Books  2. Issue Book  3. Return Book  4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        for book, qty in books.items():
            print(book, "-", qty)
    elif choice == "2":
        name = input("Book name: ")
        if name in books and books[name] > 0:
            books[name] -= 1
            print("Book issued")
        else:
            print("Book not available")
    elif choice == "3":
        name = input("Book name: ")
        books[name] = books.get(name, 0) + 1
        print("Book returned")
    elif choice == "4":
        break
