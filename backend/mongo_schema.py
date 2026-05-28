from pymongo import MongoClient
import uuid
from datetime import datetime

client = MongoClient("mongodb://localhost:27017")

db = client["snapbudget"]

families_collection = db["families"]
members_collection = db["members"]
expenses_collection = db["family_expenses"]


def generate_id():
    return str(uuid.uuid4())


def create_family_record(family_name, admin_user):

    family = {
        "family_id": generate_id(),
        "family_name": family_name,
        "admin_user": admin_user,
        "members": [],
        "created_at": datetime.utcnow()
    }

    families_collection.insert_one(family)

    return family


def add_member_record(family_id, name, role, email):

    member = {
        "member_id": generate_id(),
        "family_id": family_id,
        "name": name,
        "role": role,
        "email": email
    }

    members_collection.insert_one(member)

    families_collection.update_one(
        {"family_id": family_id},
        {"$push": {"members": member["member_id"]}}
    )

    return member