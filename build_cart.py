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
                text("سلة التسوق", "text-lg", TEXT, "700"),
            ],
        ),
        text(
            "{{ cartCount }} {{ cartCount === 1 ? 'منتج' : 'منتجات' }}",
            "text-xs",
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
                    styles={"color": "#546E7A", "fontSize": "34px"},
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
                text("{{ dataItem.name }}", "text-sm", TEXT, "700"),
                text("{{ dataItem.vendor }}", "text-xs", MUTED),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "space-between",
                    },
                    children=[
                        text(
                            "{{ dataItem.priceLabel }} ر.ي",
                            "text-base",
                            BLUE_DARK,
                            "700",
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
                                    children=[text("+", "text-sm", BLUE_DARK, "700")],
                                    events=runstop(
                                        "click.stop",
                                        "setQty(dataItem.id, dataItem.qty + 1)",
                                    ),
                                ),
                                text("{{ dataItem.qty }}", "text-xs", TEXT, "700"),
                                div(
                                    styles={"padding": "0px 4px"},
                                    children=[text("−", "text-sm", BLUE_DARK, "700")],
                                    events=runstop(
                                        "click.stop",
                                        "setQty(dataItem.id, dataItem.qty - 1)",
                                    ),
                                ),
                            ],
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
        "emptyStateMessage": "سلتك فارغة. تصفح المنتجات وأضف ما يعجبك.",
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
        "backgroundColor": "#E8F5E9",
        "borderRadius": "10px",
        "padding": "10px 12px",
        "marginTop": "14px",
    },
    children=[
        icon("lucide-truck", GREEN, {"fontSize": "18px"}),
        text("تهانينا! طلبك مؤهل للشحن المجاني", "text-xs", "#1B5E20", "700"),
    ],
)


def summary_row(label, value, color=TEXT, weight="600"):
    return div(
        styles={
            "display": "flex",
            "justifyContent": "space-between",
            "padding": "6px 0px",
        },
        children=[text(label, "text-sm", MUTED), text(value, "text-sm", color, weight)],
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
        text("ملخص الطلب", "text-base", TEXT, "700"),
        summary_row("المجموع الفرعي", "{{ totalLabel }}"),
        summary_row("الشحن", "مجاني", GREEN, "700"),
        div(
            styles={
                "borderTop": "1px solid " + BORDER,
                "marginTop": "6px",
                "paddingTop": "10px",
            },
            children=[summary_row("الإجمالي", "{{ totalLabel }}", BLUE_DARK, "700")],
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
        text("طريقة الدفع", "text-base", TEXT, "700"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "10px",
                "border": "1px solid " + BLUE_DARK,
                "borderRadius": "10px",
                "padding": "12px",
                "backgroundColor": "#E3F2FD",
            },
            children=[
                icon("lucide-wallet", BLUE_DARK, {"fontSize": "20px"}),
                text("المحفظة الإلكترونية", "text-sm", TEXT, "700"),
                icon("lucide-circle-check", BLUE_DARK, {"fontSize": "18px"}),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "10px",
                "border": "1px solid " + BORDER,
                "borderRadius": "10px",
                "padding": "12px",
            },
            children=[
                icon("lucide-banknote", MUTED, {"fontSize": "20px"}),
                text("الدفع عند الاستلام", "text-sm", TEXT, "600"),
            ],
        ),
    ],
)

empty_cta = div(
    visibility="{{ cartCount === 0 }}",
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "padding": "18px",
        "marginTop": "16px",
    },
    events=run("click", "router.push('/explore')"),
    children=[
        block(
            "Button",
            props={"label": "تصفح المنتجات", "variant": "solid", "theme": "blue", "size": "md"},
        )
    ],
)

content = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "padding": "16px 0px",
        "maxWidth": "900px",
        "width": "100%",
        "margin": "0px auto",
    },
    mobile={"padding": "16px", "maxWidth": "none"},
    children=[items, shipping_note, summary, pay, empty_cta],
)

bottom = div(
    visibility="{{ cartCount > 0 }}",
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
                text("الإجمالي شامل الضريبة", "text-2xs", MUTED),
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

script = """import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { cart, cartCount, cartTotal, setQty, removeFromCart } from "@app/store.js"

export default function setup() {
	const items = computed(() =>
		cart.map((item) => ({ ...item, priceLabel: formatPrice(item.price) }))
	)
	const totalLabel = computed(() => formatPrice(cartTotal.value) + " ر.ي")

	return { items, cartCount, totalLabel, setQty, removeFromCart }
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
