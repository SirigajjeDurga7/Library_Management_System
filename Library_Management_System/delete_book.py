from supabase import create_client, Client
from dotenv import load_dotenv
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def delete_book(id):
        resp=sb.table("books").delete().eq("book_id",id).execute()
        return resp.data

if __name__ == "__main__":
    id=int(input("Enter id of book to be deleted  : "))  
    confirm = input(f"Are you sure you want to delete book {id}? (yes/no): ").strip().lower()
    if confirm == "yes": 
        delBook= delete_book(id)
        if delBook:
            print("Book deleted ",delBook)
        else:
            print("Failed to delete Book.")
    else:
         print("Deletion cancelled")