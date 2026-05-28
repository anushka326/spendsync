from datetime import datetime
from mongo_schema import (
    families_collection,
    members_collection,
    expenses_collection,
    generate_id
)

from family_ai_splitter import auto_split_receipt


# -----------------------------
# CREATE FAMILY WITH MEMBERS
# -----------------------------

def create_family_with_members(data):

    family_id = generate_id()

    family = {
        "family_id": family_id,
        "family_name": data["family_name"],
        "admin_email": data["admin_email"],
        "created_at": datetime.utcnow()
    }

    families_collection.insert_one(family)

    for member in data["members"]:

        members_collection.insert_one({
            "member_id": generate_id(),
            "family_id": family_id,
            "name": member["name"],
            "email": member["email"],
            "role": member.get("role", "member"),
            "status": "invited"
        })

    return family_id


# -----------------------------
# GET FAMILY MEMBERS
# -----------------------------

def get_family_members(family_id):

    members = members_collection.find({"family_id": family_id})

    result = []

    for m in members:

        result.append({
            "member_id": m["member_id"],
            "name": m["name"],
            "email": m["email"],
            "role": m["role"],
            "status": m["status"]
        })

    return result


# -----------------------------
# STORE FAMILY EXPENSE
# -----------------------------

def store_family_expense(family_id, receipt_items):

    processed_items = auto_split_receipt(receipt_items)

    total_amount = sum(item["price"] for item in processed_items)

    expense = {

        "expense_id": generate_id(),
        "family_id": family_id,
        "items": processed_items,
        "total_amount": total_amount,
        "date": datetime.utcnow().strftime("%Y-%m-%d"),
        "time": datetime.utcnow().strftime("%H:%M")
    }

    expenses_collection.insert_one(expense)

    return expense


# -----------------------------
# MEMBER SPENDING SUMMARY
# -----------------------------

def family_expense_summary(family_id):

    expenses = expenses_collection.find({"family_id": family_id})

    summary = {}

    for exp in expenses:

        for item in exp["items"]:

            member = item["assigned_member"]

            summary.setdefault(member, 0)

            summary[member] += item["price"]

    return summary


# -----------------------------
# CATEGORY SUMMARY
# -----------------------------

def category_summary(family_id):

    expenses = expenses_collection.find({"family_id": family_id})

    categories = {}

    for exp in expenses:

        for item in exp["items"]:

            category = item["category"]

            categories.setdefault(category, 0)

            categories[category] += item["price"]

    return categories