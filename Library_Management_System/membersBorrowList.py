from supabase import create_client, Client
from dotenv import load_dotenv
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)


# function to show all members and their borrowed books
def showList():
    resp = sb.table("members").select(
        "member_id, name, email, borrow_records(record_id, borrow_date, return_date, books(title, author, category))"
    ).execute()
    return resp.data

# main function
if __name__ == "__main__":
    members=showList()
    if members:
        print("Members and their borrowed books:")
        for m in members:
            print(m)
    else:
        print("No members found.")