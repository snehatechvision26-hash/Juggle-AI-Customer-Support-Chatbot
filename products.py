import os
import re


# ==========================================
# 1. LOAD PRODUCT CATALOGUE
# ==========================================

def load_products():

    file_path = os.path.join(
        os.path.dirname(__file__),
        "knowledge_base",
        "product_catalogue.txt"
    )

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    products = []

    product_blocks = re.split(
        r"### Product \d+:\s*",
        content
    )[1:]

    for block in product_blocks:

        lines = block.strip().splitlines()

        name = lines[0].strip()

        product_id = re.search(
            r"Product ID:\s*(.+)",
            block
        )

        category = re.search(
            r"Category:\s*(.+)",
            block
        )

        price = re.search(
            r"Price:\s*₹([\d,]+)",
            block
        )

        features = re.search(
            r"Features:\s*(.+)",
            block
        )

        availability = re.search(
            r"Availability:\s*(.+)",
            block
        )

        if all([product_id, category, price, features, availability]):

            products.append({
                "name": name,
                "id": product_id.group(1).strip(),
                "category": category.group(1).strip(),
                "price": int(price.group(1).replace(",", "")),
                "features": features.group(1).strip(),
                "availability": availability.group(1).strip()
            })

    return products


# ==========================================
# 2. SEARCH PRODUCTS
# ==========================================

def search_products(max_price=None, category=None):

    products = load_products()

    results = []

    for product in products:

        if max_price is not None and product["price"] > max_price:
            continue

        if category and category.lower() not in product["category"].lower():
            continue

        if product["availability"].lower() != "in stock":
            continue

        results.append(product)

    return sorted(results, key=lambda x: x["price"])


# ==========================================
# 3. DISPLAY PRODUCT RESULTS
# ==========================================

def format_products(products):

    if not products:
        return "Sorry, no matching products are currently available."

    response = "Here are the products I found:\n\n"

    for product in products:

        response += (
            f"**{product['name']}**\n"
            f"- Product ID: {product['id']}\n"
            f"- Category: {product['category']}\n"
            f"- Price: ₹{product['price']:,}\n"
            f"- Features: {product['features']}\n"
            f"- Availability: {product['availability']}\n\n"
        )

    return response