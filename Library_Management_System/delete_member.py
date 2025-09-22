from supabase import create_client, Client
from dotenv import load_dotenv
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def delete_member(id):
        resp=sb.table("members").delete().eq("member_id",id).execute()
        return resp.data

if __name__ == "__main__":
    id=int(input("Enter id of member to be deleted  : "))  
    confirm = input(f"Are you sure you want to delete member {id}? (yes/no): ").strip().lower()
    if confirm == "yes": 
        delMem= delete_member(id)
        if delMem:
            print("Member deleted ",delMem)
        else:
            print("Failed to delete member.")
    else:
         print("Deletion cancelled")