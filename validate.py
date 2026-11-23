import json
from pathlib import Path

HERE = Path(__file__).parent


def walk(node, ids):
    ids.append(node.get("componentId"))
    for child in node.get("children", []):
        walk(child, ids)
    for slot in node.get("componentSlots", {}).values():
        for child in slot.get("slotContent", []):
            walk(child, ids)


for name in [
    "home_page.json",
    "explore_page.json",
    "product_page.json",
    "cart_page.json",
    "store_page.json",
    "checkout_page.json",
    "category_page.json",
    "wishlist_page.json",
    "orders_page.json",
    "vendor_page.json",
    "login_page.json",
    "otp_page.json",
    "register_page.json",
    "address_page.json",
    "review_page.json",
    "vendor_dashboard_page.json",
    "vendor_products_page.json",
    "vendor_orders_page.json",
    "vendor_add_page.json",
    "vendor_approval_page.json",
    "vendor_kyc_page.json",
    "admin_dashboard_page.json",
    "dispute_form_page.json",
    "dispute_resolution_page.json",
    "admin_kyc_page.json",
    "admin_approval_page.json",
]:
    page = json.loads((HERE / name).read_text(encoding="utf-8"))
    ids = []
    for root in json.loads(page["blocks"]):
        walk(root, ids)
    dupes = {i for i in ids if ids.count(i) > 1}
    script = page.get("script", "")
    print(
        f"{name}: blocks={len(ids)} unique={len(set(ids))} dupes={sorted(dupes)} script={len(script)}"
    )
    if script:
        (HERE / f"{name}.mjs").write_text(script, encoding="utf-8")
