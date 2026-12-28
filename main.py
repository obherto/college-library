# Import the CSV library
import csv

# Function to add books
def addBooks(books):
    # Gets book details from user
    title = input("Enter book name: ").lower()
    author = input("Enter author's name: ").lower()
    genre = input("Enter book genre: ").lower()
    year = input("Enter year published: ")
    # Validates inputs
    while not year.isdigit():
        print("Year should be a number.")
        year = input("Enter year published: ")
    while True:
        try:
            price = float(input("Enter price of book: "))
            price = round(price, 2)
            if price < 0:
                print("Price cannot be negative.")
                continue
            break
        except ValueError:
            print("Needs to be a number.")

    # Adds new books to the books / library array of dictionaries
    new_book = {"title": title, "author": author, "genre": genre, "year": int(year), "price": price}
    books.append(new_book)
    return books

# Searches for book title
def searchBooks(books):
    # Gets the book title to search from user
    searchItem = input("Enter book title to search: ").lower()
    counter = 0
    # loops through each book to find 1 or multiple hits
    for book in books:
        if searchItem in book["title"]:
            print("\nBook(s) Found:") if counter < 1 else print()
            counter += 1
            # Prints found book details
            print(f"{book["title"]}, {book["author"]}, {book["genre"]}, {book["year"]}, {book["price"]}")
    if counter == 0:
        # If no book found, tell the user
        print(f"{searchItem} not found!")

# Sorts books in alphabetical order
def sortBooks(books):
    # Lambda function used to extract book title from specific dictionary
    sortedBooks = sorted(books, key=lambda x: x["title"])
    # Loops through each sorted book displaying its title
    for book in sortedBooks:
        print(book["title"])

# Function used to find oldest or newest book
def minOrMax(books, oldest):
    bookFound = books[0]

    for book in books:
        # If oldest is true it will run min operator
        if oldest:
            if book["year"] < bookFound["year"]:
                bookFound = book
        # If oldest is false it will run max operator
        else:
            if book["year"] > bookFound["year"]:
                bookFound = book

    # Display oldest or newest book details
    print(f"{bookFound['title']}, {bookFound['author']}, {bookFound['genre']}, {bookFound['year']}, {bookFound['price']}")

# Writes all the book titles to a csv file
def titleCSV(books):
    with open("titles.csv", mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Title"])
        for book in books:
            writer.writerow([book["title"]])
    print("Titles exported successfully.")

# Writes all the book publish years to a csv file
def yearsCSV(books):
    with open("years.csv", mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Year"])
        for book in books:
            writer.writerow([book["year"]])
    print("Years exported successfully.")

# Counts every book written by an author that the user inputes
def authorCount(books):
    total = 0
    author = input("Enter name of author: ").lower()
    # loops through every book checking if the authors name is equal to search query
    for book in books:
        if book["author"] == author:
            # If theres a match, add one to author total
            total += 1 
    # Display author total
    print(f"Total books by {author}: {total}")

# Main program
def main():
    # Reads all book data from CSV file
    library = readFile()
    choice = 0
    # Gets user choice for which funtion to run
    while choice != 9:
        choice = input("""
1 - Add Books
2 - Search Book
3 - Sort Books
4 - Find Oldest Book
5 - Find Newest Book
6 - Export Titles to CSV
7 - Export Years to CSV
8 - Count Titles by Author
9 - Exit Program
Enter Choice: """)
        # validates input
        while not choice.isdigit() or int(choice) < 1 or int(choice) > 9:
            print("Choice should be a number in between 1-9.")
            choice = input("Enter Choice: ")
        choice = int(choice)

        if choice == 1:
            library = addBooks(library)
        elif choice == 2:
            searchBooks(library)
        elif choice == 3:
            sortBooks(library)
        elif choice == 4:
            minOrMax(library, True)
        elif choice == 5:
            minOrMax(library, False)
        elif choice == 6:
            titleCSV(library)
        elif choice == 7:
            yearsCSV(library)
        elif choice == 8:
            authorCount(library)
        elif choice == 9:
            with open("books.csv", mode="w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Title", "Author", "Genre", "Year", "Price"])
                for book in library:
                    writer.writerow(book.values())

# Reads the csv file containing all the book data
def readFile():
    books = []
    with open("books.csv", mode="r", newline="") as file:
        reader = csv.reader(file)
        header = next(reader)
        for row in reader:
            books += [{"title": row[0], "author": row[1], "genre": row[2], "year": int(row[3]), "price": float(row[4])}]
    return books

main()