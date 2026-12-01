import json
from pathlib import Path

HERE = Path(__file__).parent

for name in [
    "home",
    "explore",
    "product",
    "cart",
    "store",
    "checkout",
    "category",
    "wishlist",
    "orders",
    "vendor",
    "login",
    "otp",
    "register",
    "address",
    "review",
    "vendor_dashboard",
    "vendor_products",
    "vendor_orders",
    "vendor_add",
    "vendor_approval",
    "vendor_kyc",
    "admin_dashboard",
    "dispute_form",
    "dispute_resolution",
    "admin_kyc",
    "admin_approval",
    "order_detail",
    "checkout_success",
    "admin_disputes",
    "account",
    "addresses",
    "forgot_password",
    "reset_password",
    "store_detail",
    "reviews",
    "notifications",
    "vendor_earnings",
    "returns",
    "messages",
    "admin_payouts",
    "admin_returns",
    "disputes",
    "dispute_detail",
]:
    page = json.loads((HERE / f"{name}_page.json").read_text(encoding="utf-8"))
    update = {
        "blocks": page["blocks"],
        "draft_blocks": page["draft_blocks"],
        "script": page["script"],
    }
    (HERE / f"{name}_update.json").write_text(
        json.dumps(update, ensure_ascii=True, indent=2), encoding="utf-8"
    )
    print(f"{name}_update.json written")
