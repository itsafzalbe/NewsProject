from postgreSQL import ConnectData

db = ConnectData(
    dbname='ForNewsProject',
    user='postgres',
    password='123',
    host='localhost',
    port=5433
)

def category_menu():
    while True:
        print("\nCATEGORY MENU")
        print("1. Show Categories \n2. Add Category \n3. Delete Category \n4. Edit Category \n5. Back to main menu")
        choice = input("Your choice: ")
        if choice == '1':
            db.show_categories()
        elif choice == '2':
            title = input("Enter category title: ")
            db.add_category(title)
        elif choice == '3':
            cat_id = input("Enter category ID to delete: ")
            db.delete_category(cat_id)
        elif choice == '4':
            cat_id = input("Enter category ID: ")
            new_title = input("Enter new title: ")
            db.edit_category(cat_id, new_title)
        else:
            break

def news_menu():
    while True:
        print("\nNEWS MENU")
        print("1. Show News \n2. Add News \n3. Edit News \n4. Delete News \n5. Back to main menu")
        n_choice = input("Your choice: ")
        if n_choice == '1':
            db.show_news()
        elif n_choice == '2':
            cat_id = input("Enter category ID: ")
            title = input("Enter news title: ")
            content = input("Enter news content: ")
            db.add_news(cat_id, title, content)
        elif n_choice == '3':
            news_id = input("Enter news ID: ")
            title = input("Enter new title: ")
            content = input("Enter new content: ")
            db.edit_news(news_id, title, content)
        elif n_choice == '4':
            news_id = input("Enter news ID: ")
            db.delete_news(news_id)
        else:
            break

def main_menu():
    while True:
        print("\nMAIN MENU")
        print("1. Categories \n2. News \n3. Quit")
        choice = input("Your choice: ")
        if choice == "1":
            category_menu()
        elif choice == "2":
            news_menu()
        else:
            db.close()
            print("Exiting!!!")
            break


if __name__ == "__main__":
    main_menu()
