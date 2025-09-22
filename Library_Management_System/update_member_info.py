from supabase import create_client, Client
from dotenv import load_dotenv
import os
 
load_dotenv()
 
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def update_memberName(id,name):
    resp = sb.table("members").update({"name": name}).eq("member_id",id).execute()
    return resp.data

def update_memberMail(id,mail):
    resp = sb.table("members").update({"email": mail}).eq("member_id",id).execute()
    return resp.data 

def update_member(id,name,mail):
    resp = sb.table("members").update({"name": name,"email": mail}).eq("member_id",id).execute()
    return resp.data

if __name__ == "__main__":
    id= int(input("Enter member ID to update : "))
    confirm = input(f"Do you want to update name or email of member ?(name/email/both) ").strip().lower()
    if(confirm=="name"):
        new_name= input("Enter new name : ").strip()
        result = update_memberName(id,new_name)
        if result:
            print("Member name updated successfully:", result)
        else:
            print("Member name not found or update failed.")
    if(confirm=="email"):
        new_mail=input("Enter new mail : ").strip()
        result = update_memberMail(id,new_mail)
        if result:
            print("Member mail updated successfully:", result)
        else:
            print("Member mail not found or update failed.")
    if(confirm=="both"):
        new_name= input("Enter new name : ").strip()
        new_mail=input("Enter new mail : ").strip()
        result = update_member(id,new_name,new_mail)
        if result:
            print("Member details updated successfully:", result)
        else:
            print("Member details not found or update failed.")