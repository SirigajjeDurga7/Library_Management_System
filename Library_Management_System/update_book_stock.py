from supabase import create_client, Client
from dotenv import load_dotenv
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def update_book_stock(id,newStock):
    resp = sb.table("books").update({"stock": newStock}).eq("book_id",id).execute()
    return resp.data

if __name__ == "__main__":
    bid = int(input("Enter book ID to update: "))
    new_stock = input("Enter new Stock: ").strip()
    result = update_book_stock(bid,new_stock)
    if result:
        print("Stock updated successfully:", result)
    else:
        print("Book stock not found or update failed.")