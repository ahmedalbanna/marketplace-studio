from common import *


def runstop(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}


HEADER = div(
    styles={
        "display": "none",
        "alignItems": "center",
        "justifyContent": "space-between",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "minHeight": "var(--souq-size-56)",
        "gap": "var(--souq-space-2)",
        "borderBottom": "var(--souq-border-hairline)",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
            children=[
                icon("lucide-arrow-right", TEXT, {"fontSize": "var(--souq-icon-22)"}),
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
        "gap": "var(--souq-space-3)",
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
        "backgroundColor": WHITE,
    },
    children=[
        div(
            styles={
                "width": "var(--souq-size-76)",
                "height": "var(--souq-size-76)",
                "borderRadius": "var(--souq-radius-md)",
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
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "var(--souq-icon-34)"},
                )
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-2)",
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
                        "gap": "var(--souq-space-3)",
                        "border": "var(--souq-border-hairline)",
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-1) var(--souq-space-2)",
                    },
                    children=[
                        div(
                            styles={"padding": "var(--souq-space-0) var(--souq-space-1)"},
                            children=[text("+", "text-base", BLUE_DARK, "var(--souq-weight-bold)")],
                            events=runstop(
                                "click.stop",
                                "setQty(dataItem.id, dataItem.qty + 1)",
                            ),
                        ),
                        text("{{ dataItem.qty }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        div(
                            styles={"padding": "var(--souq-space-0) var(--souq-space-1)"},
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
                "width": "var(--souq-size-28)",
                "height": "var(--souq-size-28)",
            },
            children=[icon("lucide-trash-2", RED, {"fontSize": "var(--souq-icon-18)"})],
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
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
    slots={"default": {"slotName": "default", "slotContent": [cart_card]}},
)

shipping_note = div(
    visibility="{{ cartCount > 0 }}",
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "var(--souq-radius-xl)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
        "marginTop": "var(--souq-space-4)",
    },
    classes=["souq-alert", "souq-alert--success"],
    children=[
        icon("lucide-truck", GREEN, {"fontSize": "var(--souq-icon-18)"}),
        text("تهانينا! طلبك مؤهل للشحن المجاني", "text-sm", "var(--souq-success-dark)", "var(--souq-weight-bold)"),
    ],
)


def summary_row(label, value, color=TEXT, weight="var(--souq-weight-medium)"):
    return div(
        styles={
            "display": "flex",
            "justifyContent": "space-between",
            "padding": "var(--souq-space-2) var(--souq-space-0)",
        },
        children=[text(label, "text-base", MUTED), text(value, "text-base", color, weight)],
    )


summary = div(
    visibility="{{ cartCount > 0 }}",
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-1)",
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
        "marginTop": "var(--souq-space-4)",
    },
    children=[
        text("ملخص الطلب", "text-lg", TEXT, "var(--souq-weight-bold)"),
        summary_row("المجموع الفرعي", "{{ totalLabel }}"),
        summary_row("الشحن", "مجاني", GREEN, "var(--souq-weight-bold)"),
        div(
            styles={
                "borderTop": "var(--souq-border-hairline)",
                "marginTop": "var(--souq-space-2)",
                "paddingTop": "var(--souq-space-3)",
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
        "gap": "var(--souq-space-3)",
        "marginTop": "var(--souq-space-4)",
    },
    children=[
        text("طريقة الدفع", "text-lg", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-3)",
                "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ payment === 'wallet' ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
                "borderRadius": "var(--souq-radius-xl)",
                "padding": "var(--souq-space-3)",
                "backgroundColor": "{{ payment === 'wallet' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
            },
            children=[
                icon("lucide-wallet", BLUE_DARK, {"fontSize": "var(--souq-icon-20)"}),
                text("المحفظة الإلكترونية", "text-base", TEXT, "var(--souq-weight-bold)", styles={"flex": "1"}),
                div(
                    visibility="{{ payment === 'wallet' }}",
                    children=[icon("lucide-circle-check", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"})],
                ),
            ],
            events=run("click", "payment.value = 'wallet'"),
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-3)",
                "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ payment === 'cod' ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
                "borderRadius": "var(--souq-radius-xl)",
                "padding": "var(--souq-space-3)",
                "backgroundColor": "{{ payment === 'cod' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
            },
            children=[
                icon("lucide-banknote", MUTED, {"fontSize": "var(--souq-icon-20)"}),
                text("الدفع عند الاستلام", "text-base", TEXT, "var(--souq-weight-medium)", styles={"flex": "1"}),
                div(
                    visibility="{{ payment === 'cod' }}",
                    children=[icon("lucide-circle-check", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"})],
                ),
            ],
            events=run("click", "payment.value = 'cod'"),
        ),
        div(
            styles={"display": "flex", "marginTop": "var(--souq-space-4)"},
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
        "gap": "var(--souq-space-3)",
        "padding": "var(--souq-space-16) var(--souq-space-0)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "width": "var(--souq-size-64)",
                "height": "var(--souq-size-64)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": BG,
            },
            children=[icon("lucide-shopping-cart", LIGHT, {"fontSize": "var(--souq-icon-28)"})],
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
        "gap": "var(--souq-space-2)",
        "marginBottom": "var(--souq-space-3)",
    },
    children=[
        text("عناصر السلة ({{ cartCount }})", "text-lg", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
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
        "width": "var(--souq-size-320)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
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
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-6) var(--souq-space-0)",
    },
    mobile={"flexDirection": "column-reverse", "gap": "var(--souq-space-0)", "padding": "var(--souq-space-4)", "maxWidth": "none"},
    children=[sidebar, items_column],
)

bottom = div(
    visibility="{{ cartCount > 0 }}",
    styles={
        "display": "none",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "borderTop": "var(--souq-border-hairline)",
        "padding": "var(--souq-space-3)",
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "var(--souq-size-67)",
        "zIndex": "9",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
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
