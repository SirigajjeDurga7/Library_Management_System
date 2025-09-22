from supabase import create_client, Client
from dotenv import load_dotenv
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

#function to search book by title
def search_by_title(title):
    resp=sb.table("books").select("*").eq("title",title).execute()
    return resp.data

#function to search book by author
def search_by_author(author):
    resp=sb.table("books").select("*").eq("author",author).execute()
    return resp.data

#function to serach book by category
def search_by_category(category):
    resp=sb.table("books").select("*").eq("category",category).execute()
    return resp.data

#main function
if __name__ == "__main__":
    print("Want to search book by:\n1.Title\n2.Author\n3.Category?(1/2/3) : ")
    ch=int(input())
    if ch==1:
        title=input("Enter book title : ")
        res=search_by_title(title)
        if res:
            print("Books found : ")
            for b in res:
                print(b)
        else:
            print("No books found with this title")
    elif ch==2:
        author=input("Enter author name : ")
        res=search_by_author(author)
        if res:
            print("Books found : ")
            for b in res:
                print(b)
        else:
            print("No books found with this author")
    elif ch==3:
        category=input("Enter book category : ")
        res=search_by_category(category)
        if res:
            print("Books found : ")
            for b in res:
                print(b)
        else:
            print("No books found in this category")
    else:
        print("Invalid choice")