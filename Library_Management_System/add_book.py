from supabase import create_client, Client
from dotenv import load_dotenv
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def add_book(title,author,category,stock):
    newBook={"title" : title, "author" : author,"category" :category,"stock" :stock}
    resp= sb.table("books").insert(newBook).execute()
    return resp.data

if __name__ == "__main__":
    name=input("Enter Book title : ")
    author=input("Enter Author name : ")   
    category=input("Enter category of book : ")
    stock=int(input("Enter stock : "))
    newBook = add_book(name,author,category,stock)
    if newBook:
        print("New Book added:", newBook)
    else:
        print("Failed to add new Book.")
