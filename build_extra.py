from common import *

# ---------------- Store (vendor dashboard) ----------------
store_header = div(
    styles={
        "display": "none",
        "alignItems": "center",
        "justifyContent": "space-between",
        "padding": "14px 16px",
        "minHeight": "56px",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "10px"},
            children=[
                div(
                    styles={
                        "width": "38px",
                        "height": "38px",
                        "borderRadius": "9999px",
                        "backgroundColor": BLUE_DARK,
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[text("س", "text-base", WHITE, "700")],
                ),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
                    children=[
                        text("أهلاً بك، أحمد", "text-base", TEXT, "700"),
                        text("متجر سامسونج الرسمي", "text-xs", MUTED),
                    ],
                ),
            ],
        ),
        icon("lucide-bell", TEXT, {"fontSize": "22px"}),
    ],
)

stats = []
for value, label, color in [
    ("12", "طلبات جديدة", BLUE_DARK),
    ("48", "منتجات نشطة", GREEN),
    ("1.2M", "مبيعات الشهر", ORANGE),
]:
    stats.append(
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "4px",
                "flex": "1",
                "backgroundColor": WHITE,
                "border": "1px solid " + BORDER,
                "borderRadius": "12px",
                "padding": "14px",
                "alignItems": "center",
            },
            children=[
                text(value, "text-xl", color, "700"),
                text(label, "text-xs", MUTED, "600"),
            ],
        )
    )
stats_row = div(
    styles={"display": "flex", "gap": "8px", "padding": "16px 16px 0px"}, children=stats
)

actions = []
for ic, label, tone, script in [
    ("lucide-plus", "إضافة منتج", BLUE_DARK, None),
    ("lucide-package", "الطلبات", ORANGE, None),
    ("lucide-boxes", "المنتجات", GREEN, None),
    ("lucide-star", "التقييمات", "#8B5000", None),
    ("lucide-heart", "المفضلة", RED, "router.push('/wishlist')"),
    ("lucide-truck", "طلباتي", BLUE_DARK, "router.push('/orders')"),
]:
    actions.append(
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "8px",
                "flex": "1",
            },
            children=[
                div(
                    styles={
                        "width": "48px",
                        "height": "48px",
                        "borderRadius": "14px",
                        "backgroundColor": "#E3F2FD",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[icon(ic, tone, {"fontSize": "22px"})],
                ),
                text(label, "text-xs", TEXT, "600"),
            ],
            events=run("click", script) if script else None,
        )
    )
action_grid = div(
    styles={"display": "flex", "gap": "8px", "padding": "18px 16px"}, children=actions
)

vendor_portal = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "10px",
        "backgroundColor": BLUE_DARK,
        "borderRadius": "10px",
        "padding": "13px 14px",
        "margin": "0px 16px 4px",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "9px"},
            children=[
                icon("lucide-layout-dashboard", WHITE, {"fontSize": "20px"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
                    children=[
                        text("لوحة البائع", "text-sm", WHITE, "700"),
                        text(
                            "المنتجات، الطلبات، الموافقات والهوية",
                            "text-2xs",
                            "#BBDEFB",
                        ),
                    ],
                ),
            ],
        ),
        icon("lucide-chevron-left", WHITE, {"fontSize": "18px"}),
    ],
    events=run("click", "router.push('/vendor/dashboard')"),
)

order_card = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "10px",
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "12px",
        "backgroundColor": WHITE,
    },
    children=[
        icon("lucide-package", BLUE_DARK, {"fontSize": "20px"}),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "2px",
                "flex": "1",
            },
            children=[
                text("{{ dataItem.name }}", "text-sm", TEXT, "700"),
                text("{{ dataItem.customer }}", "text-xs", MUTED),
            ],
        ),
        div(
            styles={
                "backgroundColor": "#E3F2FD",
                "borderRadius": "4px",
                "padding": "2px 8px",
            },
            children=[text("جديد", "text-xs", BLUE_DARK, "700")],
        ),
    ],
)
orders = block(
    "Repeater",
    props={"data": "{{ orders }}", "dataKey": "name"},
    styles={"display": "flex", "flexDirection": "column", "gap": "8px"},
    slots={"default": {"slotName": "default", "slotContent": [order_card]}},
)

overview_title = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "padding": "16px 16px 0px",
    },
    children=[
        text("نظرة عامة", "text-base", TEXT, "700"),
        text("آخر 30 يوماً", "text-xs", MUTED),
    ],
)

actions_title = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "padding": "4px 16px 0px",
    },
    children=[text("إجراءات سريعة", "text-base", TEXT, "700")],
)

orders_title = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "padding": "4px 16px",
    },
    children=[
        text("أحدث الطلبات", "text-base", TEXT, "700"),
        text("عرض الكل ←", "text-xs", BLUE_DARK, "600"),
    ],
)

orders_wrap = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "padding": "0px 16px",
    },
    children=[orders],
)

store_tree = phone_shell(
    [
        store_header,
        overview_title,
        stats_row,
        actions_title,
        action_grid,
        vendor_portal,
        orders_title,
        orders_wrap,
    ],
    active="store",
)
store_script = """export default function setup() {
	const orders = [
		{ name: "#SOQ-1042", customer: "علي محمد • صنعاء" },
		{ name: "#SOQ-1041", customer: "منى أحمد • عدن" },
		{ name: "#SOQ-1040", customer: "خالد صالح • تعز" },
	]
	return { orders }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/store_page.json",
    store_tree,
    store_script,
    "Store",
    "/store",
    "المتجر",
)

# ---------------- Checkout ----------------
checkout_header = simple_header("إتمام الطلب")

address = div(
    styles={
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
        "margin": "16px 16px 0px",
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "10px",
    },
    children=[
        icon("lucide-map-pin", BLUE_DARK, {"fontSize": "20px"}),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "4px",
                "flex": "1",
            },
            children=[
                text("عنوان التوصيل", "text-sm", TEXT, "700"),
                text("{{ addressLabel }}", "text-xs", MUTED),
                text("{{ addressPhone }}", "text-xs", MUTED),
            ],
        ),
        div(
            styles={"padding": "4px 2px"},
            children=[text("{{ addressAction }}", "text-xs", BLUE_DARK, "700")],
            events=run("click", "router.push('/address')"),
        ),
    ],
    events=run("click", "router.push('/address')"),
)

payment = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "padding": "16px 16px 0px",
    },
    children=[
        text("طريقة الدفع", "text-base", TEXT, "700"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "10px",
                "border": "1px solid {{ payment === 'wallet' ? '#2196F3' : '#E0E0E0' }}",
                "borderRadius": "10px",
                "backgroundColor": "{{ payment === 'wallet' ? '#E3F2FD' : '#FFFFFF' }}",
                "padding": "12px",
            },
            children=[
                icon("lucide-wallet", BLUE_DARK, {"fontSize": "20px"}),
                text("المحفظة الإلكترونية", "text-sm", TEXT, "700"),
                icon(
                    "lucide-circle-check",
                    "{{ payment === 'wallet' ? '#2196F3' : 'transparent' }}",
                    {"fontSize": "18px"},
                ),
            ],
            events=run("click", "payment.value = 'wallet'"),
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "10px",
                "border": "1px solid {{ payment === 'cod' ? '#2196F3' : '#E0E0E0' }}",
                "borderRadius": "10px",
                "backgroundColor": "{{ payment === 'cod' ? '#E3F2FD' : '#FFFFFF' }}",
                "padding": "12px",
            },
            children=[
                icon("lucide-banknote", MUTED, {"fontSize": "20px"}),
                text("الدفع عند الاستلام", "text-sm", TEXT, "600"),
            ],
            events=run("click", "payment.value = 'cod'"),
        ),
    ],
)

summary = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "6px",
        "margin": "16px",
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
    },
    children=[
        text("ملخص الطلب", "text-base", TEXT, "700"),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[
                text("المنتجات ({{ cartCount }})", "text-sm", MUTED),
                text("{{ totalLabel }}", "text-sm", TEXT, "600"),
            ],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[
                text("الشحن", "text-sm", MUTED),
                text("مجاني", "text-sm", GREEN, "700"),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "justifyContent": "space-between",
                "borderTop": "1px solid " + BORDER,
                "paddingTop": "10px",
                "marginTop": "6px",
            },
            children=[
                text("الإجمالي", "text-sm", TEXT, "700"),
                text("{{ totalLabel }}", "text-lg", BLUE_DARK, "700"),
            ],
        ),
    ],
)

success = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "8px",
        "backgroundColor": "#E8F5E9",
        "borderRadius": "10px",
        "padding": "12px",
        "margin": "0px 16px",
    },
    children=[
        icon("lucide-shield-check", GREEN, {"fontSize": "18px"}),
        text(
            "دفع آمن ومحمي • استرداد كامل إن لم يصل طلبك", "text-xs", "#1B5E20", "600"
        ),
    ],
)

place = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "12px",
        "backgroundColor": WHITE,
        "borderTop": "1px solid " + BORDER,
        "padding": "12px",
        "position": "sticky",
        "bottom": "0",
        "zIndex": "10",
    },
    mobile={
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "67px",
        "zIndex": "9",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
            children=[
                text("{{ totalLabel }}", "text-lg", TEXT, "700"),
                text(
                    "{{ cartCount }} {{ cartCount === 1 ? 'منتج' : 'منتجات' }}",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        block(
            "Button",
            props={
                "label": "تأكيد الطلب",
                "variant": "solid",
                "theme": "blue",
                "size": "md",
            },
            styles={"flex": "1"},
            events=run("click", "confirmOrder()"),
        ),
    ],
)

checkout_tree = phone_shell(
    [checkout_header, address, payment, summary, success, place], action_bar=True
)
checkout_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { cartCount, cartTotal, address, placeOrder } from "@app/store.js"

export default function setup({ router }) {
	const payment = ref("wallet")
	const totalLabel = computed(() => formatPrice(cartTotal.value) + " ر.ي")
	const addressLabel = computed(() => {
		const saved = address.value
		if (!saved) return "لم تقم بإضافة عنوان توصيل بعد"
		return [saved.city, saved.district, saved.street].filter(Boolean).join("، ")
	})
	const formError = ref("")
	const addressPhone = computed(() => {
		if (formError.value) return formError.value
		return address.value ? "+967 " + (address.value.recipientPhone || "") : "أضف عنواناً لضمان وصول طلبك"
	})
	const addressAction = computed(() => (address.value ? "تغيير" : "إضافة"))

	function confirmOrder() {
		if (!address.value) {
			formError.value = "يرجى إضافة عنوان توصيل قبل تأكيد الطلب"
			router.push("/address")
			return
		}
		formError.value = ""
		const order = placeOrder()
		if (order) router.push("/orders")
	}

	return { payment, cartCount, totalLabel, addressLabel, addressPhone, addressAction, formError, confirmOrder }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/checkout_page.json",
    checkout_tree,
    checkout_script,
    "Checkout",
    "/checkout",
    "إتمام الطلب",
)
print("store and checkout page json written")
