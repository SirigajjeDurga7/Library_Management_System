from supabase import create_client, Client
from dotenv import load_dotenv
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

#function to list all books with available stock
def list_books_stock():
    resp = sb.table("books").select("book_id, title, stock").execute()
    return resp.data

#main function
if __name__ == "__main__":
    books = list_books_stock()
    if books:
        print("Books with available stock:")
        for book in books:
            print(book)
    else:
        print("No books found or unable to fetch")
        