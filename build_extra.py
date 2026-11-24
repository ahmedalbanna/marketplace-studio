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
    ("{{ newOrderCount }}", "طلبات جديدة", BLUE_DARK),
    ("{{ activeProductCount }}", "منتجات نشطة", GREEN),
    ("{{ salesLabel }}", "مبيعات الشهر", ORANGE),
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
    ("lucide-plus", "إضافة منتج", BLUE_DARK, "router.push('/vendor/add-product')"),
    ("lucide-package", "الطلبات", ORANGE, "router.push('/vendor/orders')"),
    ("lucide-boxes", "المنتجات", GREEN, "router.push('/vendor/products')"),
    ("lucide-star", "التقييمات", "#8B5000", "router.push('/product?id=s24-ultra')"),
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
            events=run("click", script),
        )
    )
action_grid = div(
    styles={"display": "flex", "gap": "8px", "padding": "18px 16px"},
    mobile={
        "display": "grid",
        "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
        "gap": "12px 8px",
    },
    children=actions,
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

store_profile = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "10px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "10px"},
            children=[
                div(
                    styles={
                        "width": "44px",
                        "height": "44px",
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
                        text("متجر سامسونج الرسمي", "text-sm", TEXT, "700"),
                        text("تقييم 4.8 ★ • 1,420 تقييم", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[
                text("رصيد النقاط", "text-xs", MUTED),
                text("{{ points }}", "text-sm", BLUE_DARK, "700"),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "backgroundColor": "#E8F5E9",
                "borderRadius": "8px",
                "padding": "8px 10px",
            },
            children=[
                text("حالة المتجر", "text-xs", "#1B5E20", "700"),
                text("نشط وموثق", "text-xs", "#2E7D32", "700"),
            ],
        ),
    ],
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
                "backgroundColor": "{{ dataItem.statusBg }}",
                "borderRadius": "4px",
                "padding": "2px 8px",
            },
            children=[
                text(
                    "{{ dataItem.status }}",
                    "text-xs",
                    "{{ dataItem.statusColor }}",
                    "700",
                )
            ],
        ),
    ],
)
orders = block(
    "Repeater",
    props={"data": "{{ recentOrders }}", "dataKey": "name"},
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
        div(
            children=[text("عرض الكل ←", "text-xs", BLUE_DARK, "600")],
            events=run("click", "router.push('/vendor/orders')"),
        ),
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

store_main = div(
    styles={"display": "flex", "flexDirection": "column", "flex": "1", "minWidth": "0"},
    children=[overview_title, stats_row, actions_title, action_grid, orders_title, orders_wrap],
)

store_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "14px",
        "width": "320px",
        "flexShrink": 0,
        "position": "sticky",
        "top": "16px",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[vendor_portal, store_profile],
)

store_layout = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "24px",
        "width": "100%",
        "maxWidth": "1180px",
        "margin": "0px auto",
        "padding": "0px 0px 28px",
    },
    mobile={"flexDirection": "column", "gap": "0px"},
    children=[store_main, store_sidebar],
)

store_tree = phone_shell([store_header, store_layout], active="store")
store_script = """import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorOrders, vendorProducts, orders, points } from "@app/store.js"

export default function setup() {
	const statusMap = {
		new: ["جديد", "#E3F2FD", "#2196F3"],
		preparing: ["قيد التجهيز", "#FFF3E0", "#E65100"],
		shipped: ["تم الشحن", "#E8F5E9", "#2E7D32"],
		delivered: ["تم التسليم", "#E8F5E9", "#2E7D32"],
	}
	const newOrderCount = computed(() => vendorOrders.filter((order) => order.status === 'new').length)
	const activeProductCount = computed(() => vendorProducts.filter((product) => product.status === 'active').length)
	const salesLabel = computed(() => formatPrice(orders.reduce((sum, order) => sum + Number(order.total || 0), 0)))
	const recentOrders = computed(() =>
		vendorOrders.slice(0, 3).map((order) => {
			const status = statusMap[order.status] || [order.status, "#F5F5F5", "#757575"]
			return {
				name: order.id,
				customer: order.customer + " • " + order.city,
				status: status[0],
				statusBg: status[1],
				statusColor: status[2],
			}
		})
	)
	return { newOrderCount, activeProductCount, salesLabel, recentOrders, points }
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
                text("المحفظة الإلكترونية", "text-sm", TEXT, "700", styles={"flex": "1"}),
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
                text("الدفع عند الاستلام", "text-sm", TEXT, "600", styles={"flex": "1"}),
                icon(
                    "lucide-circle-check",
                    "{{ payment === 'cod' ? '#2196F3' : 'transparent' }}",
                    {"fontSize": "18px"},
                ),
            ],
            events=run("click", "payment.value = 'cod'"),
        ),
    ],
)

checkout_item_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "8px",
        "padding": "6px 0px",
        "borderBottom": "1px solid " + BORDER,
    },
    children=[
        div(
            styles={
                "width": "36px",
                "height": "36px",
                "borderRadius": "8px",
                "backgroundColor": "{{ dataItem.tone }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": 0,
            },
            children=[
                block(
                    "Icon",
                    props={"icon": "{{ dataItem.icon }}"},
                    styles={"color": "#546E7A", "fontSize": "18px"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px", "flex": "1"},
            children=[
                text("{{ dataItem.name }}", "text-xs", TEXT, "700"),
                text("الكمية {{ dataItem.qty }}", "text-2xs", MUTED),
            ],
        ),
        text("{{ dataItem.lineTotal }} ر.ي", "text-xs", BLUE_DARK, "700"),
    ],
)

checkout_items = block(
    "Repeater",
    props={"data": "{{ checkoutItems }}", "dataKey": "id", "emptyStateMessage": ""},
    styles={"display": "flex", "flexDirection": "column", "marginBottom": "8px"},
    slots={"default": {"slotName": "default", "slotContent": [checkout_item_row]}},
)

summary = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "6px",
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
    },
    children=[
        text("ملخص الطلب", "text-base", TEXT, "700"),
        checkout_items,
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
        "display": "none",
        "alignItems": "center",
        "gap": "12px",
        "backgroundColor": WHITE,
        "borderTop": "1px solid " + BORDER,
        "padding": "12px",
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "67px",
        "zIndex": "9",
    },
    mobile={"display": "flex"},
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

checkout_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "14px",
        "width": "340px",
        "flexShrink": 0,
        "position": "sticky",
        "top": "16px",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[
        summary,
        success,
        div(
            styles={"display": "flex", "marginTop": "4px"},
            mobile={"display": "none"},
            children=[
                block(
                    "Button",
                    props={"label": "تأكيد الطلب", "variant": "solid", "theme": "blue", "size": "md"},
                    styles={"width": "100%"},
                    events=run("click", "confirmOrder()"),
                )
            ],
        ),
    ],
)

checkout_main = div(
    styles={"display": "flex", "flexDirection": "column", "flex": "1", "minWidth": "0"},
    children=[address, payment],
)

checkout_content = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "24px",
        "width": "100%",
        "maxWidth": "1180px",
        "margin": "0px auto",
        "padding": "24px 0px",
    },
    mobile={"flexDirection": "column-reverse", "gap": "0px", "padding": "0px", "maxWidth": "none"},
    children=[checkout_sidebar, checkout_main],
)

checkout_tree = phone_shell([checkout_header, checkout_content, place], action_bar=True)

checkout_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { cart, cartCount, cartTotal, address, placeOrder } from "@app/store.js"

export default function setup({ router }) {
	const payment = ref("wallet")
	const totalLabel = computed(() => formatPrice(cartTotal.value) + " ر.ي")
	const checkoutItems = computed(() =>
		cart.map((item) => ({
			...item,
			lineTotal: formatPrice(Number(item.price || 0) * Number(item.qty || 0)),
		}))
	)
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

	return {
		payment, cartCount, totalLabel, checkoutItems, addressLabel,
		addressPhone, addressAction, formError, confirmOrder,
	}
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
