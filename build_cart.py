from common import *


def runstop(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}


HEADER = div(
    styles={
        "display": "none",
        "alignItems": "center",
        "justifyContent": "space-between",
        "padding": "14px 16px",
        "minHeight": "56px",
        "gap": "8px",
        "borderBottom": "1px solid " + BORDER,
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "10px"},
            children=[
                icon("lucide-arrow-right", TEXT, {"fontSize": "22px"}),
                text("سلة التسوق", "text-xl", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        text(
            "{{ cartCount }} {{ cartCount === 1 ? 'منتج' : 'منتجات' }}",
            "text-sm",
            MUTED,
        ),
    ],
)

cart_card = div(
    styles={
        "display": "flex",
        "gap": "12px",
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "10px",
        "backgroundColor": WHITE,
    },
    children=[
        div(
            styles={
                "width": "76px",
                "height": "76px",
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
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "34px"},
                )
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "6px",
                "flex": "1",
            },
            children=[
                text("{{ dataItem.name }}", "text-base", TEXT, "var(--souq-weight-bold)"),
                div(
                    visibility="{{ !!dataItem.variant }}",
                    children=[
                        text("{{ dataItem.variant }}", "text-xs", BLUE_DARK, "var(--souq-weight-medium)")
                    ],
                ),
                text("{{ dataItem.vendor }}", "text-sm", MUTED),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "space-between",
                    },
                    children=[
                        text(
                            "{{ dataItem.priceLabel }} ر.ي",
                            "text-lg",
                            BLUE_DARK,
                            "var(--souq-weight-bold)",
                        ),
                        text(
                            "{{ formatLineTotal(dataItem) }} ر.ي",
                            "text-sm",
                            TEXT,
                            "var(--souq-weight-bold)",
                        ),
                    ],
                ),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "10px",
                        "border": "1px solid " + BORDER,
                        "borderRadius": "8px",
                        "padding": "2px 8px",
                    },
                    children=[
                        div(
                            styles={"padding": "0px 4px"},
                            children=[text("+", "text-base", BLUE_DARK, "var(--souq-weight-bold)")],
                            events=runstop(
                                "click.stop",
                                "setQty(dataItem.id, dataItem.qty + 1)",
                            ),
                        ),
                        text("{{ dataItem.qty }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        div(
                            styles={"padding": "0px 4px"},
                            children=[text("−", "text-base", BLUE_DARK, "var(--souq-weight-bold)")],
                            events=runstop(
                                "click.stop",
                                "setQty(dataItem.id, dataItem.qty - 1)",
                            ),
                        ),
                    ],
                ),
                    ],
                ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "width": "28px",
                "height": "28px",
            },
            children=[icon("lucide-trash-2", RED, {"fontSize": "18px"})],
            events=runstop("click.stop", "removeFromCart(dataItem.id)"),
        ),
    ],
)

items = block(
    "Repeater",
    props={
        "data": "{{ items }}",
        "dataKey": "id",
        "emptyStateMessage": "",
    },
    styles={"display": "flex", "flexDirection": "column", "gap": "10px"},
    slots={"default": {"slotName": "default", "slotContent": [cart_card]}},
)

shipping_note = div(
    visibility="{{ cartCount > 0 }}",
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "8px",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "10px",
        "padding": "10px 12px",
        "marginTop": "14px",
    },
    children=[
        icon("lucide-truck", GREEN, {"fontSize": "18px"}),
        text("تهانينا! طلبك مؤهل للشحن المجاني", "text-sm", "var(--souq-success-dark)", "var(--souq-weight-bold)"),
    ],
)


def summary_row(label, value, color=TEXT, weight="var(--souq-weight-medium)"):
    return div(
        styles={
            "display": "flex",
            "justifyContent": "space-between",
            "padding": "6px 0px",
        },
        children=[text(label, "text-base", MUTED), text(value, "text-base", color, weight)],
    )


summary = div(
    visibility="{{ cartCount > 0 }}",
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "4px",
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
        "marginTop": "14px",
    },
    children=[
        text("ملخص الطلب", "text-lg", TEXT, "var(--souq-weight-bold)"),
        summary_row("المجموع الفرعي", "{{ totalLabel }}"),
        summary_row("الشحن", "مجاني", GREEN, "var(--souq-weight-bold)"),
        div(
            styles={
                "borderTop": "1px solid " + BORDER,
                "marginTop": "6px",
                "paddingTop": "10px",
            },
            children=[summary_row("الإجمالي", "{{ totalLabel }}", BLUE_DARK, "var(--souq-weight-bold)")],
        ),
    ],
)

pay = div(
    visibility="{{ cartCount > 0 }}",
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "10px",
        "marginTop": "16px",
    },
    children=[
        text("طريقة الدفع", "text-lg", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "10px",
                "border": "1px solid {{ payment === 'wallet' ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
                "borderRadius": "10px",
                "padding": "12px",
                "backgroundColor": "{{ payment === 'wallet' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
            },
            children=[
                icon("lucide-wallet", BLUE_DARK, {"fontSize": "20px"}),
                text("المحفظة الإلكترونية", "text-base", TEXT, "var(--souq-weight-bold)", styles={"flex": "1"}),
                div(
                    visibility="{{ payment === 'wallet' }}",
                    children=[icon("lucide-circle-check", BLUE_DARK, {"fontSize": "18px"})],
                ),
            ],
            events=run("click", "payment.value = 'wallet'"),
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "10px",
                "border": "1px solid {{ payment === 'cod' ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
                "borderRadius": "10px",
                "padding": "12px",
                "backgroundColor": "{{ payment === 'cod' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
            },
            children=[
                icon("lucide-banknote", MUTED, {"fontSize": "20px"}),
                text("الدفع عند الاستلام", "text-base", TEXT, "var(--souq-weight-medium)", styles={"flex": "1"}),
                div(
                    visibility="{{ payment === 'cod' }}",
                    children=[icon("lucide-circle-check", BLUE_DARK, {"fontSize": "18px"})],
                ),
            ],
            events=run("click", "payment.value = 'cod'"),
        ),
        div(
            styles={"display": "flex", "marginTop": "14px"},
            mobile={"display": "none"},
            children=[
                block(
                    "Button",
                    props={"label": "إتمام الطلب", "variant": "solid", "theme": "blue", "size": "md"},
                    styles={"width": "100%"},
                    events=run("click", "router.push('/checkout')"),
                )
            ],
        ),
    ],
)

empty_state = div(
    visibility="{{ cartCount === 0 }}",
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center",
        "gap": "12px",
        "padding": "64px 0px",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "width": "64px",
                "height": "64px",
                "borderRadius": "9999px",
                "backgroundColor": BG,
            },
            children=[icon("lucide-shopping-cart", LIGHT, {"fontSize": "28px"})],
        ),
        text("سلتك فارغة", "text-lg", TEXT, "var(--souq-weight-bold)"),
        text("ابدأ بالتصفح وأضف منتجاتك المفضلة إلى السلة", "text-base", MUTED),
        block(
            "Button",
            props={"label": "تصفح المنتجات", "variant": "solid", "theme": "blue", "size": "md"},
            events=run("click", "router.push('/explore')"),
        ),
    ],
)

items_header = div(
    visibility="{{ cartCount > 0 }}",
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "8px",
        "marginBottom": "12px",
    },
    children=[
        text("عناصر السلة ({{ cartCount }})", "text-lg", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "12px"},
            children=[
                div(
                    children=[text("متابعة التسوق ←", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "router.push('/explore')"),
                ),
                div(
                    children=[text("إفراغ السلة", "text-sm", RED, "var(--souq-weight-bold)")],
                    events=run("click", "clearCart()"),
                ),
            ],
        ),
    ],
)

items_column = div(
    styles={"display": "flex", "flexDirection": "column", "flex": "1", "minWidth": "0"},
    children=[items_header, items, shipping_note, empty_state],
)

sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "width": "320px",
        "flexShrink": 0,
        "position": "sticky",
        "top": "16px",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[summary, pay],
)

content = div(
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
    mobile={"flexDirection": "column-reverse", "gap": "0px", "padding": "16px", "maxWidth": "none"},
    children=[sidebar, items_column],
)

bottom = div(
    visibility="{{ cartCount > 0 }}",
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
                text("{{ totalLabel }}", "text-xl", TEXT, "var(--souq-weight-bold)"),
                text("الإجمالي شامل الضريبة", "text-xs", MUTED),
            ],
        ),
        block(
            "Button",
            props={
                "label": "إتمام الطلب",
                "variant": "solid",
                "theme": "blue",
                "size": "md",
            },
            styles={"flex": "1"},
            events=run("click", "router.push('/checkout')"),
        ),
    ],
)

tree = phone_shell([HEADER, content, bottom], active="cart", action_bar=True)

script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { cart, cartCount, cartTotal, setQty, removeFromCart, clearCart } from "@app/store.js"

export default function setup() {
	const payment = ref("wallet")
	const items = computed(() =>
		cart.map((item) => ({ ...item, priceLabel: formatPrice(item.price) }))
	)
	const totalLabel = computed(() => formatPrice(cartTotal.value) + " ر.ي")
	function formatLineTotal(item) {
		return formatPrice(Number(item.price || 0) * Number(item.qty || 1))
	}

	return { payment, items, cartCount, totalLabel, formatLineTotal, setQty, removeFromCart, clearCart }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/cart_page.json",
    tree,
    script,
    "Cart",
    "/cart",
    "سلة التسوق",
)
print("cart page json written")
