"""
CIS106 Final Project
Library Book Manager

APPLICATION EXPLANATION
The Library Book Manager is a program that helps a user keep track of books.
A user can add a book, see the books already saved, search for a book by its
title, or delete a book from the collection.

For each book, the program stores four pieces of information:
the title, author's name, genre, and publication year. The program keeps
these details in a list while it is running. It also saves the information
in a text file named library_books.txt so the records can be loaded again
the next time the program starts.

The menu lets the user choose what they want the program to do. The program
continues showing the menu until the user chooses Quit.
"""

# ------------------------------------------------------------
# BOOK STORAGE AND FILE NAME
# ------------------------------------------------------------

# This list holds all book records while the program is running.
# Each book is stored as a dictionary containing its title, author,
# genre, and publication year.
books = []

# This is the name of the text file where book records are saved.
# Keeping the file name in a variable makes it easier to reuse.
filename = "library_books.txt"


# ------------------------------------------------------------
# LOAD BOOKS
# ------------------------------------------------------------

def load_books():
    """
    Load book records that were saved during an earlier session.

    The program opens library_books.txt and reads it one line at a time.
    Each line contains a book's title, author, genre, and year, separated
    by the | character. The information is placed into a dictionary and
    added to the books list so it can be viewed, searched, or deleted.
    If the file does not exist yet, the program tells the user that there
    are no saved records.
    """

    try:
        # Open the saved file in read mode so its information can be retrieved.
        with open(filename, "r") as file:

            # Read each saved book record from the file.
            for line in file:
                # Remove extra spaces/newline characters and split the record
                # into separate pieces wherever the | character appears.
                information = line.strip().split("|")

                # A valid record must contain exactly four pieces of information.
                if len(information) == 4:
                    title = information[0]
                    author = information[1]
                    genre = information[2]
                    year = information[3]

                    # A dictionary keeps the four details together as one book.
                    book = {
                        "Title": title,
                        "Author": author,
                        "Genre": genre,
                        "Year": year
                    }

                    # Add the retrieved book to the collection.
                    books.append(book)

    except FileNotFoundError:
        # This can happen the first time the program is run, before a file
        # has been created. The program can still continue normally.
        print("No saved book records found.")


# ------------------------------------------------------------
# ADD A BOOK
# ------------------------------------------------------------

def add_book():
    """
    Ask the user for information about a new book and add it to the collection.

    The user enters the title, author, genre, and publication year.
    The program checks that the information is complete and that the year
    is a positive number. If the information is valid, the new book is added
    to the books list and the updated collection is saved to the text file.
    """

    print("\n--- Add a Book ---")

    # Ask the user to enter each piece of book information.
    # strip() removes extra spaces from the beginning and end of each answer.
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    genre = input("Enter book genre: ").strip()
    year = input("Enter publication year: ").strip()

    # Make sure the user did not leave any required field empty.
    if title == "" or author == "" or genre == "" or year == "":
        print("All fields are required.")
        return

    # Make sure the publication year contains digits and is greater than zero.
    if not year.isdigit() or int(year) <= 0:
        print("Please enter a valid publication year.")
        return

    # The | character separates fields in the saved text file.
    # Do not allow it inside these entries because it would confuse the file format.
    if "|" in title or "|" in author or "|" in genre:
        print("The | character is not allowed.")
        return

    # Put the user's answers together in one dictionary representing the book.
    book = {
        "Title": title,
        "Author": author,
        "Genre": genre,
        "Year": year
    }

    # Store the new book in the list so the program can use it.
    books.append(book)

    print("\nBook added successfully!")

    # Save the updated collection so the new book is not lost when the program closes.
    save_books()


# ------------------------------------------------------------
# VIEW BOOKS
# ------------------------------------------------------------

def view_books():
    """
    Display all books currently stored in the collection.

    If the list is empty, the program displays a message. Otherwise, it
    goes through the list one book at a time and displays the book number,
    title, author, genre, and publication year.
    """

    print("\n--- Library Book Collection ---")

    # Check whether there are any books to display.
    if len(books) == 0:
        print("No books available.")
        return

    # Go through the list using an index so each book can be numbered.
    for i in range(len(books)):
        print("\nBook Number:", i + 1)
        print("Title:", books[i]["Title"])
        print("Author:", books[i]["Author"])
        print("Genre:", books[i]["Genre"])
        print("Year:", books[i]["Year"])
        print("------------------------")


# ------------------------------------------------------------
# SEARCH FOR A BOOK
# ------------------------------------------------------------

def search_book():
    """
    Find a book by using its title.

    The user enters all or part of a title. The program checks the title
    of each book in the collection and displays the details of any matches.
    The search ignores uppercase and lowercase differences. If no matching
    title is found, the program displays a message.
    """

    print("\n--- Search for a Book ---")

    # Ask the user which book title they want to find.
    title = input("Enter book title: ").strip()

    # A search cannot be completed if the user enters nothing.
    if title == "":
        print("Please enter a book title.")
        return

    # This variable keeps track of whether a matching book is found.
    # It starts as False and changes to True when a match is found.
    found = False

    # Check each book in the collection.
    for book in books:

        # Convert both titles to lowercase so the search is not affected
        # by differences such as "python" and "Python".
        # Using 'in' also allows the user to search with part of a title.
        if title.lower() in book["Title"].lower():

            print("\nBook Found!")
            print("Title:", book["Title"])
            print("Author:", book["Author"])
            print("Genre:", book["Genre"])
            print("Year:", book["Year"])

            # Record that at least one matching book was found.
            found = True

    # If found is still False after checking every book, there was no match.
    if found == False:
        print("\nBook not found.")


# ------------------------------------------------------------
# DELETE A BOOK
# ------------------------------------------------------------

def delete_book():
    """
    Remove a selected book from the collection.

    The program first displays the available books with numbers.
    The user enters the number beside the book they want to remove.
    The program checks that the number is valid, removes that book,
    and saves the updated collection to the text file.
    """

    print("\n--- Delete a Book ---")

    # There is nothing to delete if the collection is empty.
    if len(books) == 0:
        print("No books available to delete.")
        return

    # Show the numbered collection so the user can choose the correct book.
    view_books()

    try:
        # Convert the user's choice to an integer because book numbers are numeric.
        number = int(input("\nEnter book number to delete: "))

        # Check that the number is within the range of books in the list.
        if number >= 1 and number <= len(books):

            # List positions begin at 0, but the displayed book numbers begin at 1.
            # Subtract 1 to remove the book selected by the user.
            removed_book = books.pop(number - 1)

            print("\nBook deleted successfully!")
            print("Deleted Book:", removed_book["Title"])

            # Save the collection so the deleted book does not return next time.
            save_books()

        else:
            # The number is outside the range of books displayed.
            print("Invalid book number.")

    except ValueError:
        # This message appears if the user enters letters or other non-number text.
        print("Please enter a valid number.")


# ------------------------------------------------------------
# SAVE BOOKS
# ------------------------------------------------------------

def save_books():
    """
    Write the current book collection to library_books.txt.

    The file is opened in write mode, and each book is written on its own
    line. The title, author, genre, and year are separated by | characters.
    This lets load_books() separate the information when the program runs
    again. If the file cannot be written, the program displays an error.
    """

    try:
        # Open the file in write mode. This updates the file with the current
        # collection so deleted books are not left in the saved records.
        with open(filename, "w") as file:

            # Write each book's four details to the file.
            for book in books:

                file.write(
                    book["Title"] + "|" +
                    book["Author"] + "|" +
                    book["Genre"] + "|" +
                    book["Year"] + "\n"
                )

        print("Book records saved successfully.")

    except OSError:
        # An error message is shown if the file cannot be created or updated.
        print("Error saving book records.")


# ------------------------------------------------------------
# DISPLAY THE MENU
# ------------------------------------------------------------

def menu():
    """
    Show the choices available in the Library Book Manager.

    The menu gives each task a number. The user types a number to choose
    whether to add, view, search, or delete books, save the collection,
    or quit the program.
    """

    print("\n================================")
    print("       LIBRARY BOOK MANAGER")
    print("================================")
    print("1. Add a Book")
    print("2. View Books")
    print("3. Search for a Book")
    print("4. Delete a Book")
    print("5. Save Books to File")
    print("6. Quit")
    print("================================")


# ------------------------------------------------------------
# MAIN FUNCTION
# ------------------------------------------------------------

def main():
    """
    Start and control the Library Book Manager.

    First, load_books() retrieves any book records saved from an earlier
    session. Then the program repeatedly displays the menu and asks the
    user to choose an action. The matching function runs for each choice.
    The loop continues until the user chooses option 6 to quit.
    """

    # Load previously saved books before showing the menu.
    load_books()

    # Start with an empty choice so the menu loop can begin.
    choice = ""

    # Keep running the menu until the user chooses option 6.
    while choice != "6":

        # Display the available actions.
        menu()

        # Ask the user to select a menu option.
        choice = input("Enter your choice (1-6): ")

        # Run the function that matches the user's selection.
        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            delete_book()

        elif choice == "5":
            save_books()

        elif choice == "6":
            # Save one final time before closing so the latest records are kept.
            save_books()
            print("\nThank you for using Library Book Manager!")
            print("Goodbye!")

        else:
            # Tell the user when the entry is not one of the menu choices.
            print("\nInvalid choice. Please try again.")


# ------------------------------------------------------------
# START THE APPLICATION
# ------------------------------------------------------------

# This check makes sure main() runs when this Python file is started directly.
# It also prevents the application from starting automatically if this file
# is imported into another Python program.
if __name__ == "__main__":
    main()