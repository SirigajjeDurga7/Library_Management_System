from supabase import create_client, Client
from dotenv import load_dotenv
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def add_member(name,mail):
    newMember={"name" : name, "email" : mail}
    resp= sb.table("members").insert(newMember).execute()
    return resp.data

if __name__ == "__main__":
    name=input("Enter name : ")
    mail=input("Enter mail Id : ")   
    member_added = add_member(name, mail)
    if member_added:
        print("New member added:", member_added)
    else:
        print("Failed to add new member.")