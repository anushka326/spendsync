import re

def extract_items_from_text(text):

    lines = text.split("\n")

    items = []

    for line in lines:

        match = re.search(r'([A-Za-z ]+)\s+(\d+\.\d+)', line)

        if match:

            name = match.group(1).strip()
            price = float(match.group(2))

            items.append({
                "item": name,
                "price": price
            })

    return items