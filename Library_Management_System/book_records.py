from supabase import create_client, Client
from dotenv import load_dotenv
from datetime import datetime, timezone
from datetime import timedelta
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

#function to borrow book
def borrow_book(memId,BookId):
    book_check= sb.table("books").select("*").eq("book_id", BookId).execute()
    if not book_check.data:
        print("Book ID does not exist.")
        return None
    stock = book_check.data[0]["stock"]
    if stock<=0:
        print("Book is out of stock.")
        return None
    borrow_date = datetime.now(timezone.utc)
    return_date = borrow_date + timedelta(days=30)   # 1 month later
    resp=sb.table("borrow_records").insert({"member_id":memId,"book_id":BookId,"borrow_date": borrow_date.isoformat(),"return_date": return_date.isoformat()}).execute()
    sb.table("books").update({"stock": stock - 1}).eq("book_id", BookId).execute()
    return resp.data


# function to return book
def return_book(rec_id):
    rec=sb.table("borrow_records").select("book_id").eq("record_id", rec_id).execute()
    if not rec.data:
        print("Record ID not found.")
        return None
    book_id=rec.data[0]["book_id"]
    sb.table("borrow_records").delete().eq("record_id", rec_id).execute()
    stock=sb.table("books").select("stock").eq("book_id", book_id).execute().data[0]["stock"]
    sb.table("books").update({"stock": stock + 1}).eq("book_id", book_id).execute()
    return {"status": "deleted"}

#function to view all borrowed books
def view_borrowed_books():
    resp= sb.table("borrow_records").select("*").execute()
    return resp.data

#main function
if __name__ == "__main__":
    while(True):
        print("1.Borrow Book\n2.Return book\n3.View all Borrowed Books\n4.Exit")
        ch=int(input("Enter your choice : "))
        if(ch==1):
            member_id=int(input("Enter member ID : "))
            book_id=int(input("Enter book ID : "))
            res=borrow_book(member_id,book_id)
            if(res):
                print("Book borrowed successfully:",res)
            else:
                print("Failed to borrow book.")
        elif(ch==2):
            record_id=int(input("Enter record ID : "))
            res=return_book(record_id)
            if(res):
                print("Book returned successfully:")
            else:
                print("Failed to return book.")
        elif(ch==3):
            res=view_borrowed_books()
            if(res):
                print("Borrowed Books List:")
                for book in res:
                    print(book)
            else:
                print("No borrowed books found.")
        elif(ch==4):
            print("Exiting...")
            break
        else:
            print("Invalid choice.Try agian!!")