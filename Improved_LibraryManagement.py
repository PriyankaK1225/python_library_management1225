# Try-catch blocks added for better error handling and robustness
# Class-based structure for better organization and reusability
import pymysql
import csv
import json

class LibraryManager:
    def __init__(self, host="localhost", user="root", password="Devchai", database="library", port=3306):
        try:
            self.con = pymysql.connect(
                host=host, user=user, password=password, database=database, port=port, connect_timeout=5
            )
            self.cursor = self.con.cursor()
            print("Connected to database:", database)
        except Exception as e:
            print("Failed to connect to database:", e)
            self.con = None
            self.cursor = None

    def add_book(self, id, title, author, published_year):
        if not self.cursor:
            print("No DB connection.")
            return
        try:
            sql = "INSERT INTO books (id, title, author, published_year) VALUES (%s, %s, %s, %s)"
            self.cursor.execute(sql, (id, title, author, published_year))
            self.con.commit()
            print("Book added.")
        except Exception as e:
            if self.con:
                self.con.rollback()
            print("Add failed:", e)
#Using bulk insert for CSV and JSON imports 

    # def add_books_bulk(self, records):
    #     if not self.cursor:
    #         print("No DB connection.")
    #         return
    #     try:
    #         sql = "INSERT INTO books (id, title, author, published_year) VALUES (%s, %s, %s, %s)"
    #         self.cursor.executemany(sql, records)
    #         self.con.commit()
    #         print(f"{self.cursor.rowcount} books added.")
    #     except Exception as e:
    #         if self.con:
    #             self.con.rollback()
    #         print("Bulk insert failed:", e)

    # def add_books_from_csv(self, path):
    #     records = []
    #     with open(path, newline='', encoding='utf-8') as f:
    #         reader = csv.DictReader(f)
    #         for r in reader:
    #             records.append((int(r['id']), r['title'], r['author'], int(r['published_year'])))
    #     self.add_books_bulk(records)

    # def add_books_from_json(self, path):
    #     with open(path, encoding='utf-8') as f:
    #         data = json.load(f)
    #     records = [(int(d['id']), d['title'], d['author'], int(d['published_year'])) for d in data]
    #     self.add_books_bulk(records)

    def view_books(self, limit=None):
        if not self.cursor:
            print("No DB connection.")
            return
        try:
            sql = "SELECT id, title, author, published_year FROM books"
            if limit:
                sql += " LIMIT %s"
                self.cursor.execute(sql, (limit,))
            else:
                self.cursor.execute(sql)
            rows = self.cursor.fetchall()
            if not rows:
                print("No books found.")
            for r in rows:
                print(r)
            return rows
        except Exception as e:
            print("Query failed:", e)
            return []

    def update_book(self, id, title=None, author=None, published_year=None):
        if not self.cursor:
            print("No DB connection.")
            return
        updates = []
        params = []
        if title:
            updates.append("title=%s"); params.append(title)
        if author:
            updates.append("author=%s"); params.append(author)
        if published_year is not None:
            updates.append("published_year=%s"); params.append(published_year)
        if not updates:
            print("No fields provided to update.")
            return
        params.append(id)
        sql = "UPDATE books SET " + ", ".join(updates) + " WHERE id=%s"
        try:
            self.cursor.execute(sql, tuple(params))
            self.con.commit()
            if self.cursor.rowcount == 0:
                print("No book found with id", id)
            else:
                print("Book updated.")
        except Exception as e:
            if self.con:
                self.con.rollback()
            print("Update failed:", e)

    def delete_book(self, id):
        if not self.cursor:
            print("No DB connection.")
            return
        try:
            self.cursor.execute("DELETE FROM books WHERE id=%s", (id,))
            self.con.commit()
            if self.cursor.rowcount == 0:
                print("No book found with id", id)
            else:
                print("Book deleted.")
        except Exception as e:
            if self.con:
                self.con.rollback()
            print("Delete failed:", e)

    def close(self):
        try:
            if self.cursor:
                self.cursor.close()
            if self.con:
                self.con.close()
            print("Connection closed.")
        except Exception as e:
            print("Error closing connection:", e)


def menu(manager: LibraryManager):
    if not manager.cursor:
        print("Cannot start menu: no DB connection.")
        return
    while True:
        print("\nLibrary Management System")
        print("1. Add Book")
        print("2. View Books")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == '1' or choice.lower() == 'add':
                id = int(input("ID: "))
                title = input("Title: ")
                author = input("Author: ")
                year = int(input("Published Year: "))
                manager.add_book(id, title, author, year)
            elif choice == '2' or choice.lower() == 'view':
                manager.view_books()
            elif choice == '3' or choice.lower() == 'update':
                id = int(input("ID to update: "))
                title = input("New Title (leave blank): ") or None
                author = input("New Author (leave blank): ") or None
                y = input("New Year (leave blank): ")
                year = int(y) if y.strip() else None
                manager.update_book(id, title, author, year)
            elif choice == '4' or choice.lower() == 'delete':
                id = int(input("ID to delete: "))
                manager.delete_book(id)
            # elif choice == '5'  or choice.lower() == 'CSV Path':
            #     path = input("CSV path: ")
            #     manager.add_books_from_csv(path)
            elif choice == '54' or choice.lower() == 'exit':
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid numeric input.")
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    mgr = LibraryManager()
    try:
        menu(mgr)
    finally:
        mgr.close()
