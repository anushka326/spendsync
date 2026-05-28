from flask import Blueprint, request, jsonify
from datetime import datetime

from family_module import (
    create_family_with_members,
    get_family_members,
    store_family_expense,
    family_expense_summary,
    category_summary
)

from receipt_parser import extract_items_from_text
from family_ai_splitter import assign_member, categorize_item


family_routes = Blueprint("family_routes", __name__)


# ---------------------------------
# CREATE FAMILY
# ---------------------------------

@family_routes.route("/family/create", methods=["POST"])
def create_family():

    data = request.json

    family_id = create_family_with_members(data)

    return jsonify({
        "message": "Family created successfully",
        "family_id": family_id
    })


# ---------------------------------
# GET FAMILY MEMBERS
# ---------------------------------

@family_routes.route("/family/members", methods=["GET"])
def members():

    family_id = request.args.get("family_id")

    members = get_family_members(family_id)

    return jsonify(members)


# ---------------------------------
# UPLOAD RECEIPT (OCR TEXT)
# ---------------------------------

@family_routes.route("/receipt/upload_family", methods=["POST"])
def upload_receipt():

    data = request.json

    family_id = data["family_id"]
    ocr_text = data["ocr_text"]

    items = extract_items_from_text(ocr_text)

    structured_items = []

    for item in items:

        member = assign_member(item["item"])
        category = categorize_item(item["item"])

        structured_items.append({

            "item": item["item"],
            "price": item["price"],
            "assigned_member": member,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M")
        })

    expense = store_family_expense(family_id, structured_items)

    return jsonify({
        "message": "Expense stored",
        "data": expense
    })


# ---------------------------------
# FAMILY DASHBOARD
# ---------------------------------

@family_routes.route("/family/dashboard", methods=["GET"])
def dashboard():

    family_id = request.args.get("family_id")

    member_summary = family_expense_summary(family_id)

    category_data = category_summary(family_id)

    return jsonify({

        "member_spending": member_summary,
        "category_spending": category_data

    })