import re


child_keywords = [
    "toy", "game", "chocolate", "candy", "doll"
]

mother_keywords = [
    "saree", "cosmetics", "vegetables", "groceries",
    "kitchen", "makeup", "detergent"
]

father_keywords = [
    "petrol", "fuel", "car", "service", "shirt",
    "men", "towel", "shaving"
]

shared_keywords = [
    "restaurant", "family dinner", "pizza",
    "burger", "snacks"
]


def assign_member(item_name):

    item = item_name.lower()

    for word in child_keywords:
        if word in item:
            return "Child"

    for word in mother_keywords:
        if word in item:
            return "Mother"

    for word in father_keywords:
        if word in item:
            return "Father"

    for word in shared_keywords:
        if word in item:
            return "Family"

    return "Family"


def categorize_item(item):

    item = item.lower()

    if "vegetable" in item or "grocery" in item:
        return "Grocery"

    if "petrol" in item or "fuel" in item:
        return "Transport"

    if "toy" in item:
        return "Kids"

    if "restaurant" in item:
        return "Food"

    return "Other"


def auto_split_receipt(receipt_items):

    result = []

    for item in receipt_items:

        name = item["item"]
        price = item["price"]

        member = assign_member(name)

        category = categorize_item(name)

        result.append({
            "item_name": name,
            "price": price,
            "category": category,
            "assigned_member": member
        })

    return result