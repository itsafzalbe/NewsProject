from datetime import datetime
import psycopg2

class ConnectData:
    def __init__(self, dbname, user, password, host='localhost', port=5433):
        self.connection = psycopg2.connect(
            dbname=dbname,
            user=user,
            password=password,
            host=host,
            port=port
        )
        self.cursor = self.connection.cursor()

    # ------------------------------------------------------------------------------------------------
    def add_category(self, title):
        query = """
        INSERT INTO categories (category_title)
        VALUES (%s);
        """
        self.cursor.execute(query, (title,))
        self.connection.commit()
        print("Added!!!")

    def show_categories(self):
        query = """
        SELECT * FROM categories
        ORDER BY category_id;
        """
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        print("\nCATEGORIES")
        for row in rows:
            print(f"{row[0]}. {row[1]}")
        print()

    def delete_category(self, cat_id):
        query_news = """
        DELETE FROM news
        WHERE category_id = %s;
        """
        self.cursor.execute(query_news, (cat_id,))
        query_cat = """
        DELETE FROM categories
        WHERE category_id = %s;
        """
        self.cursor.execute(query_cat, (cat_id,))

        self.connection.commit()
        print(f"Category with the ID: {cat_id} is deleted!!!")

    def edit_category(self, cat_id, new_title):
        query = """
        SELECT category_title FROM categories 
        WHERE category_id = %s;
        """
        self.cursor.execute(query,(cat_id,))
        result = self.cursor.fetchone()
        if not result:
            print("Not Found.")
            return
        old_title = result[0]
        print(f"Old name: {old_title}")
        query = """
        UPDATE categories 
        SET category_title = %s 
        WHERE category_id = %s;
        """

        self.cursor.execute(query, (new_title, cat_id))
        self.connection.commit()
        print("Updated!!!")

    # ------------------------------------------------------------------------------------------------

    def add_news(self, category_id, title, content):
        query = """
        SELECT category_id FROM categories 
        WHERE category_id = %s;
        """
        self.cursor.execute(query, (category_id,))
        s = self.cursor.fetchone()
        if not s:
            print("Category Not Found. Add Category First")
            return
        created_date = datetime.now()

        query = """
        INSERT INTO news (category_id, news_title, news_content, created_date)
        VALUES (%s, %s, %s, %s);
        """
        self.cursor.execute(query, (category_id, title, content, created_date))
        self.connection.commit()
        print("Added!!!")

    def delete_news(self, news_id):
        query = """
        DELETE FROM news
        WHERE news_id = %s;
        """

        self.cursor.execute(query, (news_id,))
        self.connection.commit()
        print(f"News with the ID: {news_id} is deleted!!!")


    def show_news(self):
        query = """
        SELECT * FROM news
        ORDER BY news_id;
        """
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        print("\n---NEWS---")
        for row in rows:
            print(f"\nID: {row[0]}")
            print(f"Category ID: {row[1]}")
            print(f"Title: {row[2]}")
            print(f"Content: {row[3]}")
            print(f"Created: {row[4]}")
            if row[5]:
                print(f"Updated: {row[5]}")

    def edit_news(self, news_id, new_title, updated_content):
        query = """
        SELECT new_id FROM news
        WHERE news_id = %s;
        """
        self.cursor.execute(query, (news_id,))
        result = self.cursor.fetchone()

        if not result:
            print("No news found with this ID")
            return
        updated_date = datetime.now()
        query_update = """
        UPDATE news
        SET news_title = %s, news_content = %s, updated_date = %s
        WHERE news_id = %s;
        """

        self.cursor.execute(query_update, (new_title, updated_content, updated_date, news_id))
        self.connection.commit()
        print("Updated!")


    def close(self):
        self.cursor.close()
        self.connection.close()
        print("Connection ended.")