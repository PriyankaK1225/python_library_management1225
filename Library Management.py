import pymysql

con=pymysql.connect(
        host="localhost",
        user="root",
        password="Devchai",
        database="library"
)

cursor=con.cursor()

# cursor.execute("select * from books")
# data=cursor.fetchall()
# for row in data:
#     print(row)
# con.close()
def add_book(id, title, author, published_year):
    cursor.execute("insert into books (id, title, author, published_year) values (%s, %s, %s, %s)", 
                   (id, title, author, published_year))
    con.commit()
    print("Book added successfully.")

def view_books():
    cursor.execute("select * from books")
    data = cursor.fetchall()
    for row in data:
        print(row)  

def update_book(id, title=None, author=None, published_year=None):
    updates = []
    params = []
    if title:
        updates.append("title=%s")
        params.append(title)
    if author:
        updates.append("author=%s")
        params.append(author)
    if published_year:
        updates.append("published_year=%s")
        params.append(published_year)
    params.append(id)
    sql = "update books set " + ", ".join(updates) + " where id=%s"
    cursor.execute(sql, tuple(params))
    con.commit()
    print("Book updated successfully.") 
def delete_book(id):
    cursor.execute("delete from books where id=%s", (id,))
    con.commit()
    print("Book deleted successfully.")
# Example usage:
# add_book(1, "1984", "George Orwell", 1949)
# view_books()
# update_book(1, author="Orwell")   
# delete_book(1)
#Menu-driven interface
def menu():
    while True:
        print("\nLibrary Management System")
        print("1. Add Book")
        print("2. View Books")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Exit")
        choice = input("Enter your choice: ")
        
        if choice == '1' or choice.lower() == 'add':
            id = int(input("Enter Book ID: "))
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            published_year = int(input("Enter published_year: "))
            add_book(id, title, author, published_year)
        elif choice == '2':
            view_books()
        elif choice == '3' or choice.lower() == 'update':
            id = int(input("Enter Book ID to update: "))
            title = input("Enter new Title (leave blank to skip): ")
            author = input("Enter new Author (leave blank to skip): ")
            published_year_input = input("Enter new published_year (leave blank to skip): ")
            published_year = int(published_year_input) if published_year_input else None
            update_book(id, title if title else None, author if author else None, published_year)
        elif choice == '4'or choice.lower() == 'delete':
            id = int(input("Enter Book ID to delete: "))
            delete_book(id)
        elif choice == '5' or choice.lower() == 'exit':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
menu()

if __name__ == "__main__":
    con.close() 


# # CSV import
# import csv
# import pymysql

# con=pymysql.connect(
#         host="localhost",   
#         user="root",    
#         password="Devchai",
#         database="library"
# )
# cursor=con.cursor()


# def add_books_bulk(records):
#     """
#     records: list of tuples (id, title, author, published_year)
#     """
#     sql = "INSERT INTO books (id, title, author, published_year) VALUES (%s, %s, %s, %s)"
#     cursor.executemany(sql, records)
#     con.commit()
#     print(f"{cursor.rowcount} books added.")

# def add_books_from_csv(path):
#     records = []
#     with open(path, newline='', encoding='utf-8') as f:
#         reader = csv.DictReader(f)
#         for r in reader:
#             records.append((int(r['id']), r['title'], r['author'], int(r['published_year'])))
#     add_books_bulk(records)

# # JSON import
# import json
# def add_books_from_json(path):
#     with open(path, encoding='utf-8') as f:
#         data = json.load(f)  # expect a list of objects
#     records = [(int(d['id']), d['title'], d['author'], int(d['published_year'])) for d in data]
#     add_books_bulk(records)

# sample = [
#      (11, 'Book A', 'Author A', 2001),
#      (12, 'Book B', 'Author B', 2002),

#     (4, 'Pride and Prejudice', 'Jane Austen', 1813),
#   (5, 'The Catcher in the Rye', 'J.D. Salinger', 1951),
#   (6, 'The Hobbit', 'J.R.R. Tolkien', 1937),
#   (7, 'Fahrenheit 451', 'Ray Bradbury', 1953),
#   (8, 'Moby-Dick', 'Herman Melville', 1851),
#   (9, 'The Alchemist', 'Paulo Coelho', 1988),
#   (10, 'Sapiens', 'Yuval Noah Harari', 2011)
# ]
# add_books_bulk(sample)
# # add_books_from_csv('books.csv')
# # add_books_from_json('books.json')
# con.close()
