from common import *


def runstop(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}


def mobile_header(title_bind, back=True, trail=True):
    kids = [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "10px"},
            children=(
                [
                    div(
                        styles={
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                            "width": "28px",
                            "height": "28px",
                        },
                        children=[
                            icon("lucide-arrow-right", TEXT, {"fontSize": "22px"})
                        ],
                        events=run("click", "router.back()"),
                    )
                ]
                if back
                else []
            )
            + [text(title_bind, "text-lg", TEXT, "var(--souq-weight-bold)")],
        )
    ]
    if trail:
        kids.append(
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "12px"},
                children=[
                    div(
                        styles={
                            "position": "relative",
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                            "width": "30px",
                            "height": "30px",
                        },
                        children=[
                            icon("lucide-shopping-bag", TEXT, {"fontSize": "22px"}),
                            div(
                                styles={
                                    "position": "absolute",
                                    "top": "-6px",
                                    "left": "-8px",
                                    "minWidth": "17px",
                                    "height": "17px",
                                    "borderRadius": "9999px",
                                    "backgroundColor": BLUE,
                                    "display": "flex",
                                    "alignItems": "center",
                                    "justifyContent": "center",
                                    "padding": "0px 4px",
                                },
                                children=[
                                    text("{{ cartCount }}", "text-2xs", WHITE, "var(--souq-weight-bold)")
                                ],
                            ),
                        ],
                        events=run("click", "router.push('/cart')"),
                    )
                ],
            )
        )
    return div(
        styles={
            "display": "none",
            "alignItems": "center",
            "justifyContent": "space-between",
            "padding": "12px 16px",
            "minHeight": "56px",
            "gap": "8px",
            "borderBottom": "1px solid " + BORDER,
        },
        mobile={"display": "flex"},
        children=kids,
    )


def filter_chip(label, expr, setter):
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "gap": "4px",
            "height": "34px",
            "padding": "0px 12px",
            "borderRadius": "9999px",
            "border": "1px solid " + BORDER,
            "backgroundColor": "{{ " + expr + " ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
            "color": "{{ " + expr + " ? 'var(--souq-primary)' : 'var(--souq-ink-subtle)' }}",
            "flexShrink": "0",
            "fontWeight": "var(--souq-weight-medium)",
        },
        children=[
            text(label, "text-xs", "{{ " + expr + " ? 'var(--souq-primary)' : 'var(--souq-ink-subtle)' }}", "var(--souq-weight-medium)")
        ],
        events=run("click", setter),
    )


def product_card(heart=True):
    image = div(
        styles={
            "height": "132px",
            "backgroundColor": "{{ dataItem.tone }}",
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "center",
            "position": "relative",
        },
        children=[
            block(
                "Icon",
                props={"icon": "{{ dataItem.icon }}"},
                styles={"color": "var(--souq-ink-muted)", "fontSize": "46px"},
            ),
            div(
                styles={
                    "position": "absolute",
                    "top": "8px",
                    "right": "8px",
                    "backgroundColor": ORANGE,
                    "borderRadius": "4px",
                    "padding": "2px 6px",
                },
                children=[text("{{ dataItem.discount }}", "text-2xs", WHITE, "var(--souq-weight-bold)")],
            ),
        ]
        + (
            [
                div(
                    styles={
                        "position": "absolute",
                        "top": "8px",
                        "left": "8px",
                        "width": "28px",
                        "height": "28px",
                        "borderRadius": "9999px",
                        "backgroundColor": "{{ isWishlisted(dataItem.id) ? 'var(--souq-danger-soft)' : 'var(--souq-surface)' }}",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[
                        icon(
                            "lucide-heart",
                            "{{ isWishlisted(dataItem.id) ? 'var(--souq-danger-bright)' : 'var(--souq-border-strong)' }}",
                            {"fontSize": "16px"},
                        )
                    ],
                    events=runstop("click.stop", "toggleWishlist(dataItem.id)"),
                )
            ]
            if heart
            else []
        ),
    )
    body = div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "gap": "6px",
            "padding": "10px",
        },
        children=[
            text("{{ dataItem.category }}", "text-2xs", MUTED),
            text(
                "{{ dataItem.name }}",
                "text-sm",
                TEXT,
                "var(--souq-weight-bold)",
                styles={"minHeight": "38px", "lineHeight": "1.4"},
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "4px"},
                children=[
                    icon("lucide-star", ORANGE, {"fontSize": "14px"}),
                    text(
                        "{{ dataItem.rating }} ({{ dataItem.reviews }})",
                        "text-xs",
                        MUTED,
                    ),
                ],
            ),
            text("{{ dataItem.priceLabel }} ر.ي", "text-lg", BLUE_DARK, "var(--souq-weight-bold)"),
            block(
                "Button",
                props={
                    "label": "أضف للسلة",
                    "variant": "solid",
                    "theme": "blue",
                    "size": "sm",
                },
                events=runstop("click.stop", "addToCart(dataItem)"),
            ),
        ],
    )
    return div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "borderRadius": "14px",
            "border": "1px solid " + BORDER,
            "backgroundColor": WHITE,
            "overflow": "hidden",
        },
        children=[image, body],
        events=run("click", "openProduct(dataItem)"),
    )


def product_grid(
    data="{{ items }}", cols=4, mobile_cols=2, empty="لا توجد منتجات مطابقة"
):
    return block(
        "Repeater",
        props={
            "data": data,
            "dataKey": "id",
            "emptyStateMessage": empty,
        },
        styles={
            "display": "grid",
            "gridTemplateColumns": "repeat(" + str(cols) + ", minmax(0, 1fr))",
            "gap": "16px",
        },
        mobile={
            "gridTemplateColumns": "repeat(" + str(mobile_cols) + ", minmax(0, 1fr))",
            "gap": "12px",
        },
        slots={"default": {"slotName": "default", "slotContent": [product_card()]}},
    )


def section_head(label, action=None):
    kids = [text(label, "text-lg", TEXT, "var(--souq-weight-bold)")]
    if action:
        kids.append(text(action, "text-sm", BLUE_DARK, "var(--souq-weight-medium)"))
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "space-between",
            "padding": "18px 0px 8px",
        },
        children=kids,
    )


# =========================================================
# Category listing page
# =========================================================
cat_banner = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "16px",
        "padding": "28px",
        "borderRadius": "16px",
        "backgroundColor": "{{ category.tone }}",
    },
    mobile={"padding": "20px 16px", "borderRadius": "0px"},
    children=[
        div(
            styles={
                "width": "72px",
                "height": "72px",
                "borderRadius": "9999px",
                "backgroundColor": WHITE,
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[
                block(
                    "Icon",
                    props={"icon": "{{ category.icon }}"},
                    styles={"color": "var(--souq-ink-strong)", "fontSize": "36px"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "4px"},
            children=[
                text("تصفح قسم", "text-xs", MUTED, "var(--souq-weight-medium)"),
                text("{{ category.label }}", "text-3xl", TEXT, "var(--souq-weight-bold)", "h1"),
                text("منتجات مختارة من متاجر موثوقة في اليمن", "text-sm", MUTED),
            ],
        ),
    ],
)

cat_search = div(
    styles={"display": "block", "padding": "16px 0px 8px"},
    mobile={"padding": "16px 16px 8px"},
    children=[
        block(
            "TextInput",
            props={
                "placeholder": "ابحث عن منتجات أو متاجر...",
                "modelValue": {"$type": "variable", "name": "search"},
            },
            styles={"width": "100%"},
        )
    ],
)

cat_nav_items = [
    ("all", "الكل", "lucide-layout-grid"),
    ("electronics", "إلكترونيات", "lucide-smartphone"),
    ("fashion", "أزياء", "lucide-shirt"),
    ("beauty", "عناية وبشرة", "lucide-sparkles"),
    ("home", "منتجات منزلية", "lucide-house"),
    ("coffee", "بن ومشروبات", "lucide-coffee"),
]

cat_sidebar_items = []
for cid, label, ic in cat_nav_items:
    selected = "activeCategory === '" + cid + "'"
    cat_sidebar_items.append(
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "9px",
                "padding": "10px 12px",
                "borderRadius": "10px",
                "backgroundColor": "{{ " + selected + " ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
                "border": "1px solid {{ " + selected + " ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
            },
            children=[
                icon(ic, "{{ " + selected + " ? 'var(--souq-primary)' : 'var(--souq-ink-subtle)' }}", {"fontSize": "18px"}),
                text(label, "text-sm", "{{ " + selected + " ? 'var(--souq-primary)' : 'var(--souq-ink)' }}", "var(--souq-weight-bold)"),
            ],
            events=run("click", "router.push('/category/" + cid + "')"),
        )
    )

cat_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "width": "220px",
        "flexShrink": 0,
        "position": "sticky",
        "top": "16px",
    },
    mobile={"display": "none"},
    children=[text("التصنيفات", "text-base", TEXT, "var(--souq-weight-bold)")] + cat_sidebar_items,
)

cat_mobile_nav = div(
    styles={"display": "none"},
    mobile={
        "display": "flex",
        "gap": "8px",
        "overflowX": "auto",
        "padding": "0px 16px 8px",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "6px",
                "height": "34px",
                "padding": "0px 10px",
                "borderRadius": "9999px",
                "border": "1px solid {{ activeCategory === '" + cid + "' ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
                "backgroundColor": "{{ activeCategory === '" + cid + "' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
                "flexShrink": 0,
            },
            children=[text(label, "text-xs", TEXT, "var(--souq-weight-medium)")],
            events=run("click", "router.push('/category/" + cid + "')"),
        )
        for cid, label, _ in cat_nav_items
    ],
)

cat_filters = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "8px",
        "padding": "8px 0px 12px",
        "overflowX": "auto",
        "flexWrap": "nowrap",
    },
    mobile={"padding": "8px 16px 12px"},
    children=[
        filter_chip("الكل", "sort === 'recommended'", "sort.value = 'recommended'"),
        filter_chip("الأقل سعراً", "sort === 'price-asc'", "sort.value = 'price-asc'"),
        filter_chip("الأعلى تقييماً", "sort === 'rating'", "sort.value = 'rating'"),
        filter_chip("شحن مجاني", "freeOnly", "freeOnly.value = !freeOnly.value"),
        filter_chip(
            "متاجر موثوقة", "verifiedOnly", "verifiedOnly.value = !verifiedOnly.value"
        ),
    ],
)

cat_count = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "padding": "4px 0px 10px",
    },
    children=[
        text("النتائج", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("{{ items.length }} منتج", "text-xs", MUTED),
    ],
)

cat_main = div(
    styles={"display": "flex", "flexDirection": "column", "flex": "1", "minWidth": "0"},
    children=[cat_banner, cat_search, cat_mobile_nav, cat_filters, cat_count, product_grid()],
)

cat_layout = div(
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
    mobile={"flexDirection": "column", "padding": "0px"},
    children=[cat_main, cat_sidebar],
)

cat_tree = phone_shell([mobile_header("{{ category.label }}"), cat_layout], active="explore")

cat_script = """import { ref, computed } from "vue"
import { products, categories, formatPrice } from "@app/data.js"
import { cartCount, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup({ route, router }) {
	const id = route.params?.id || ""
	const category = computed(() => categories.find((item) => item.id === id) || categories[0])
	const activeCategory = computed(() => category.value.id)
	const search = ref("")
	const sort = ref("recommended")
	const freeOnly = ref(false)
	const verifiedOnly = ref(false)

	const items = computed(() => {
		let list = products.filter((product) => product.category === category.value.label)
		const query = search.value.trim()
		if (query) {
			list = list.filter(
				(product) => product.name.includes(query) || product.vendor.includes(query)
			)
		}
		if (freeOnly.value) list = list.filter((product) => product.freeShipping)
		if (verifiedOnly.value) list = list.filter((product) => product.verified)
		if (sort.value === "price-asc") list = [...list].sort((a, b) => a.price - b.price)
		if (sort.value === "rating") list = [...list].sort((a, b) => b.rating - a.rating)
		return list.map((product) => ({ ...product, priceLabel: formatPrice(product.price) }))
	})

	function openProduct(product) {
		router.push("/product?id=" + product.id)
	}

	return {
		category, activeCategory, search, sort, freeOnly, verifiedOnly, items,
		cartCount, addToCart, toggleWishlist, isWishlisted, openProduct,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/category_page.json",
    cat_tree,
    cat_script,
    "Category",
    "/category/:id",
    "تصفح القسم",
)


# =========================================================
# Wishlist page
# =========================================================
wish_header = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "justifyContent": "space-between",
        "gap": "16px",
        "padding": "16px 40px 8px",
    },
    mobile={"padding": "16px 16px 8px", "flexDirection": "column", "gap": "8px"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "4px"},
            children=[
                text("منتجاتك المفضلة", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
                text("{{ items.length }} منتجات محفوظة", "text-xs", MUTED),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "14px"},
            children=[
                div(
                    children=[text("متابعة التسوق ←", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "router.push('/explore')"),
                ),
                div(
                    children=[text("إضافة الكل للسلة", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "addAllToCart()"),
                ),
                div(
                    children=[text("إفراغ المفضلة", "text-xs", RED, "var(--souq-weight-bold)")],
                    events=run("click", "clearWishlist()"),
                ),
            ],
        ),
    ],
)

wish_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "12px",
        "padding": "12px 0px",
        "borderBottom": "1px solid " + BORDER,
    },
    mobile={"display": "none"},
    children=[
        div(
            styles={
                "width": "76px",
                "height": "76px",
                "borderRadius": "10px",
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
            styles={"display": "flex", "flexDirection": "column", "gap": "4px", "flex": "1"},
            children=[
                text("{{ dataItem.category }}", "text-2xs", MUTED),
                text("{{ dataItem.name }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text(
                    "★ {{ dataItem.rating }} ({{ dataItem.reviews }})",
                    "text-xs",
                    MUTED,
                ),
                text("{{ dataItem.vendor }}", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "4px", "minWidth": "120px"},
            children=[
                text("{{ dataItem.priceLabel }} ر.ي", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text("شامل الضريبة", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                block(
                    "Button",
                    props={"label": "أضف للسلة", "variant": "solid", "theme": "blue", "size": "xs"},
                    events=runstop("click.stop", "addToCart(dataItem)"),
                ),
                div(
                    styles={
                        "width": "32px",
                        "height": "32px",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[icon("lucide-trash-2", RED, {"fontSize": "18px"})],
                    events=runstop("click.stop", "toggleWishlist(dataItem.id)"),
                ),
            ],
        ),
    ],
)

wish_rows = block(
    "Repeater",
    props={"data": "{{ items }}", "dataKey": "id", "emptyStateMessage": ""},
    styles={"display": "flex", "flexDirection": "column", "padding": "0px 40px"},
    slots={"default": {"slotName": "default", "slotContent": [wish_row]}},
)

wish_mobile_grid = div(
    styles={"display": "none", "padding": "8px 16px 24px"},
    mobile={"display": "flex"},
    children=[
        product_grid(data="{{ items }}", cols=2, mobile_cols=2, empty="")
    ],
)

wish_empty = div(
    visibility="{{ items.length === 0 }}",
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center",
        "gap": "12px",
        "padding": "64px 16px",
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
            children=[icon("lucide-heart", LIGHT, {"fontSize": "28px"})],
        ),
        text("لا توجد منتجات مفضلة", "text-base", TEXT, "var(--souq-weight-bold)"),
        text("اضغط على القلب في أي منتج لحفظه هنا", "text-sm", MUTED),
        block(
            "Button",
            props={"label": "تصفح المنتجات", "variant": "solid", "theme": "blue", "size": "md"},
            events=run("click", "router.push('/explore')"),
        ),
    ],
)

wish_tree = phone_shell(
    [
        mobile_header("المفضلة", back=False),
        wish_header,
        wish_rows,
        wish_mobile_grid,
        wish_empty,
    ],
    active="home",
)

wish_script = """import { computed } from "vue"
import { products, formatPrice } from "@app/data.js"
import { wishlist, cartCount, addToCart, toggleWishlist, isWishlisted, clearWishlist } from "@app/store.js"

export default function setup({ router }) {
	const items = computed(() =>
		wishlist
			.map((id) => products.find((product) => product.id === id))
			.filter(Boolean)
			.map((product) => ({ ...product, priceLabel: formatPrice(product.price) }))
	)

	function openProduct(product) {
		router.push("/product?id=" + product.id)
	}
	function addAllToCart() {
		items.value.forEach((product) => addToCart(product))
	}

	return {
		items, cartCount, addToCart, toggleWishlist, isWishlisted,
		openProduct, addAllToCart, clearWishlist,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/wishlist_page.json",
    wish_tree,
    wish_script,
    "Wishlist",
    "/wishlist",
    "المفضلة",
)


# =========================================================
# Orders page
# =========================================================
order_status = div(
    styles={
        "backgroundColor": "{{ dataItem.statusBg }}",
        "borderRadius": "4px",
        "padding": "3px 8px",
    },
    children=[
        text("{{ dataItem.status }}", "text-xs", "{{ dataItem.statusColor }}", "var(--souq-weight-bold)")
    ],
)

order_item_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "10px",
        "padding": "8px 0px",
        "borderBottom": "1px solid " + BORDER,
    },
    children=[
        div(
            styles={
                "width": "34px",
                "height": "34px",
                "borderRadius": "8px",
                "backgroundColor": "{{ dataItem.tone }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[
                block(
                    "Icon",
                    props={"icon": "{{ dataItem.icon }}"},
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "18px"},
                )
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "2px",
                "flex": "1",
                "minWidth": "0",
            },
            children=[
                text("{{ dataItem.name }}", "text-xs", TEXT, "var(--souq-weight-medium)"),
                text("الكمية {{ dataItem.qty }}", "text-2xs", MUTED),
            ],
        ),
        text("{{ dataItem.price }} ر.ي", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
    ],
)

order_items = block(
    "Repeater",
    props={"data": "{{ dataItem.items }}", "dataKey": "id"},
    styles={"display": "flex", "flexDirection": "column"},
    slots={"default": {"slotName": "default", "slotContent": [order_item_row]}},
)

order_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "border": "1px solid " + BORDER,
        "borderRadius": "14px",
        "padding": "14px",
        "backgroundColor": WHITE,
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
                    children=[
                        text("{{ dataItem.id }}", "text-base", TEXT, "var(--souq-weight-bold)"),
                        text("{{ dataItem.date }}", "text-2xs", MUTED),
                    ],
                ),
                order_status,
            ],
        ),
        order_items,
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "paddingTop": "6px",
            },
            children=[
                text("الإجمالي", "text-xs", MUTED),
                text("{{ dataItem.total }} ر.ي", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "8px",
                "backgroundColor": "{{ dataItem.statusBg }}",
                "borderRadius": "8px",
                "padding": "8px 10px",
            },
            children=[
                icon("lucide-truck", "{{ dataItem.statusColor }}", {"fontSize": "16px"}),
                text("{{ dataItem.statusNote }}", "text-xs", "{{ dataItem.statusColor }}", "var(--souq-weight-medium)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "14px"},
            children=[
                div(
                    children=[text("إعادة الطلب ←", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "reorderOrder(dataItem.id)"),
                ),
                div(
                    children=[text("تفاصيل الطلب ←", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "router.push('/orders/' + dataItem.id)"),
                ),
                div(
                    children=[text("المرتجعات", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "router.push('/returns?id=' + dataItem.id)"),
                ),
                div(
                    children=[text("فتح نزاع", "text-xs", RED, "var(--souq-weight-bold)")],
                    events=run("click", "router.push('/dispute/new')"),
                ),
            ],
        ),
    ],
)

orders_list = block(
    "Repeater",
    props={
        "data": "{{ displayedOrders }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد طلبات في هذا التصنيف",
    },
    styles={"display": "flex", "flexDirection": "column", "gap": "12px"},
    slots={"default": {"slotName": "default", "slotContent": [order_card]}},
)

orders_header = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "4px"},
    children=[
        text("طلباتي", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
        text("تابع حالة طلباتك من متاجر اليمن", "text-xs", MUTED),
    ],
)

orders_filters = div(
    styles={"display": "flex", "gap": "8px", "overflowX": "auto", "padding": "4px 0px 12px"},
    children=[
        filter_chip("الكل ({{ allCount }})", "filter === 'all'", "filter.value = 'all'"),
        filter_chip("قيد التجهيز", "filter === 'preparing'", "filter.value = 'preparing'"),
        filter_chip("تم التسليم", "filter === 'delivered'", "filter.value = 'delivered'"),
    ],
)

review_card = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "10px",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "10px",
        "padding": "10px 12px",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                icon("lucide-pen-line", BLUE_DARK, {"fontSize": "18px"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
                    children=[
                        text("استلمت طلبك؟ شاركنا رأيك", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        text("احصل على 50 نقطة عند كتابة تقييم", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
        text("اكتب تقييماً ←", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
    ],
    events=run("click", "openReview()"),
)

dispute_card = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "10px",
        "backgroundColor": "var(--souq-warning-soft)",
        "borderRadius": "10px",
        "padding": "10px 12px",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                icon("lucide-scale", "var(--souq-warning)", {"fontSize": "18px"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
                    children=[
                        text("لديك مشكلة في طلبك؟", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        text("افتح نزاعاً واطلب تحكيماً من المنصة", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
        text("فتح نزاع ←", "text-xs", "var(--souq-warning)", "var(--souq-weight-bold)"),
    ],
    events=run("click", "openDispute()"),
)

points_card = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "12px",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
            children=[
                text("{{ points }}", "text-xl", BLUE_DARK, "var(--souq-weight-bold)"),
                text("نقاط المكافآت", "text-2xs", MUTED),
            ],
        ),
        icon("lucide-gift", BLUE_DARK, {"fontSize": "24px"}),
    ],
)

orders_sidebar = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "12px", "width": "320px", "flexShrink": 0},
    mobile={"width": "100%"},
    children=[review_card, dispute_card, points_card],
)

orders_main = div(
    styles={"display": "flex", "flexDirection": "column", "flex": "1", "minWidth": "0"},
    children=[orders_header, orders_filters, orders_list],
)

orders_content = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "24px",
        "maxWidth": "1180px",
        "width": "100%",
        "margin": "0px auto",
        "padding": "20px 40px 24px",
    },
    mobile={"flexDirection": "column", "padding": "16px"},
    children=[orders_sidebar, orders_main],
)

orders_tree = phone_shell(
    [mobile_header("طلباتي", back=False), orders_content], active="store"
)

orders_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { orders, cartCount, points, reorderOrder } from "@app/store.js"

export default function setup({ router }) {
	const filter = ref("all")
	const allCount = computed(() => orders.length)
	const preparingCount = computed(() => orders.filter((order) => order.status === 'جاري التجهيز').length)
	const deliveredCount = computed(() => orders.filter((order) => order.status === 'تم التسليم').length)
	const displayedOrders = computed(() =>
		orders
			.map((order) => {
				const preparing = order.status === 'جاري التجهيز'
				return {
					...order,
					total: formatPrice(order.total),
					items: order.items.map((item) => ({ ...item, price: formatPrice(item.price) })),
					statusColor: preparing ? 'var(--souq-warning)' : 'var(--souq-success)',
					statusBg: preparing ? 'var(--souq-warning-soft)' : 'var(--souq-success-soft)',
					statusNote: preparing ? 'جاري تجهيز طلبك • سيصلك قريباً' : 'تم تسليم الطلب • شكراً لتسوقك',
				}
			})
			.filter((order) => {
				if (filter.value === 'preparing') return order.status === 'جاري التجهيز'
				if (filter.value === 'delivered') return order.status === 'تم التسليم'
				return true
			})
	)
	const reviewProductId = computed(() => orders[0]?.items?.[0]?.id || 's24-ultra')

	function openReview() {
		router.push('/review/' + reviewProductId.value)
	}
	function openDispute() {
		router.push('/dispute/new')
	}

	return {
		filter, allCount, preparingCount, deliveredCount, displayedOrders,
		cartCount, points, reorderOrder, openReview, openDispute,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/orders_page.json",
    orders_tree,
    orders_script,
    "Orders",
    "/orders",
    "طلباتي",
)


# =========================================================
# Order detail + tracking
# =========================================================
detail_status = div(
    styles={
        "backgroundColor": "{{ statusBg }}",
        "borderRadius": "9999px",
        "padding": "4px 10px",
    },
    children=[text("{{ statusLabel }}", "text-xs", "{{ statusColor }}", "var(--souq-weight-bold)")],
)

detail_header = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "justifyContent": "space-between",
        "gap": "10px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "14px",
        "padding": "16px",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "4px"},
            children=[
                text("#{{ orderId }}", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
                text("{{ orderDate }}", "text-xs", MUTED),
                detail_status,
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "alignItems": "flex-end", "gap": "2px"},
            children=[
                text("{{ totalLabel }}", "text-xl", BLUE_DARK, "var(--souq-weight-bold)"),
                text("شامل الضريبة", "text-2xs", MUTED),
            ],
        ),
    ],
)

timeline_row = div(
    styles={"display": "flex", "alignItems": "flex-start", "gap": "10px"},
    children=[
        div(
            styles={
                "width": "22px",
                "height": "22px",
                "borderRadius": "9999px",
                "backgroundColor": "{{ dataItem.done ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[
                icon(
                    "{{ dataItem.done ? 'lucide-check' : 'lucide-clock' }}",
                    "{{ dataItem.done ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}",
                    {"fontSize": "13px"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
            children=[
                text("{{ dataItem.title }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ dataItem.detail }}", "text-xs", MUTED),
            ],
        ),
    ],
)

detail_timeline = block(
    "Repeater",
    props={"data": "{{ timeline }}", "dataKey": "title"},
    styles={"display": "flex", "flexDirection": "column", "gap": "12px"},
    slots={"default": {"slotName": "default", "slotContent": [timeline_row]}},
)

detail_item_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "10px",
        "padding": "9px 0px",
        "borderBottom": "1px solid " + BORDER,
    },
    children=[
        div(
            styles={
                "width": "40px",
                "height": "40px",
                "borderRadius": "8px",
                "backgroundColor": "{{ dataItem.tone }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[
                block(
                    "Icon",
                    props={"icon": "{{ dataItem.icon }}"},
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "20px"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px", "flex": "1", "minWidth": "0"},
            children=[
                text("{{ dataItem.name }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("الكمية {{ dataItem.qty }}", "text-xs", MUTED),
            ],
        ),
        text("{{ dataItem.priceLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
    ],
)

detail_items = block(
    "Repeater",
    props={"data": "{{ items }}", "dataKey": "id"},
    styles={"display": "flex", "flexDirection": "column"},
    slots={"default": {"slotName": "default", "slotContent": [detail_item_row]}},
)

detail_tracking = div(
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
        text("تتبع الشحنة", "text-base", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "justifyContent": "center",
                "gap": "6px",
                "height": "150px",
                "borderRadius": "10px",
                "backgroundColor": BG,
                "border": "1px dashed " + BORDER,
            },
            children=[
                icon("lucide-map-pin", BLUE_DARK, {"fontSize": "30px"}),
                text("{{ trackingLabel }}", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
                text("{{ courierLabel }}", "text-xs", MUTED),
            ],
        ),
    ],
)


detail_info = div(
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
        text("تفاصيل الطلب", "text-base", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("طريقة الدفع", "text-sm", MUTED), text("{{ paymentLabel }}", "text-sm", TEXT, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("عنوان التوصيل", "text-sm", MUTED), text("{{ addressLabel }}", "text-sm", TEXT, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("شركة التوصيل", "text-sm", MUTED), text("{{ courierLabel }}", "text-sm", TEXT, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("حالة الدفع", "text-sm", MUTED), text("{{ codLabel }}", "text-sm", TEXT, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("رقم التتبع", "text-sm", MUTED), text("{{ trackingLabel }}", "text-sm", BLUE_DARK, "var(--souq-weight-bold)", styles={"direction": "ltr"})],
        ),
    ],
)

detail_actions = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "8px"},
    children=[
        block("Button", props={"label": "إعادة الطلب", "variant": "solid", "theme": "blue", "size": "md"}, events=run("click", "reorder()")),
        block("Button", props={"label": "تتبع المرتجعات", "variant": "outline", "theme": "blue", "size": "md"}, events=run("click", "openReturns()")),
        div(
            styles={"display": "flex", "gap": "8px"},
            children=[
                block("Button", props={"label": "اكتب تقييماً", "variant": "outline", "theme": "blue", "size": "md"}, styles={"flex": "1"}, events=run("click", "openReview()")),
                block("Button", props={"label": "فتح نزاع", "variant": "outline", "theme": "red", "size": "md"}, styles={"flex": "1"}, events=run("click", "openDispute()")),
            ],
        ),
    ],
)

detail_proof = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "6px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
    },
    children=[
        text("إثبات التسليم", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("{{ proofLabel }}", "text-xs", MUTED),
        text("{{ proofDetail }}", "text-2xs", LIGHT),
    ],
)

detail_empty = div(
    styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "10px", "padding": "64px 16px"},
    visibility="{{ !order }}",
    children=[
        icon("lucide-package", LIGHT, {"fontSize": "36px"}),
        text("الطلب غير موجود", "text-base", TEXT, "var(--souq-weight-bold)"),
        div(children=[text("العودة لطلباتي ←", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")], events=run("click", "router.push('/orders')")),
    ],
)

detail_main = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "14px", "flex": "1", "minWidth": "0"},
    visibility="{{ !!order }}",
    children=[
        detail_header,
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "10px", "backgroundColor": WHITE, "border": "1px solid " + BORDER, "borderRadius": "12px", "padding": "14px"},
            children=[text("مسار الطلب", "text-base", TEXT, "var(--souq-weight-bold)"), detail_timeline],
        ),
        detail_tracking,
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "4px", "backgroundColor": WHITE, "border": "1px solid " + BORDER, "borderRadius": "12px", "padding": "14px"},
            children=[text("المنتجات", "text-base", TEXT, "var(--souq-weight-bold)"), detail_items],
        ),
    ],
)

detail_side = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "14px", "width": "320px", "flexShrink": 0},
    mobile={"width": "100%"},
    visibility="{{ !!order }}",
    children=[detail_info, detail_proof, detail_actions],
)

detail_content = div(
    styles={"display": "flex", "alignItems": "flex-start", "gap": "24px", "maxWidth": "1180px", "width": "100%", "margin": "0px auto", "padding": "20px 40px 28px"},
    mobile={"flexDirection": "column", "padding": "16px"},
    children=[detail_main, detail_side, detail_empty],
)

detail_tree = phone_shell(
    [mobile_header("تفاصيل الطلب"), detail_content], active="store"
)

detail_script = """import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { orders, reorderOrder, address } from "@app/store.js"

export default function setup({ route, router }) {
	const orderId = route.params?.id || orders[0]?.id || ""
	const order = computed(() => orders.find((item) => item.id === orderId) || null)
	const status = computed(() => order.value?.status || "")
	const statusLabel = computed(() => status.value === 'تم التسليم' ? 'تم التسليم' : status.value === 'جاري التجهيز' ? 'قيد التجهيز' : status.value || 'طلب جديد')
	const statusColor = computed(() => status.value === 'تم التسليم' ? 'var(--souq-success)' : 'var(--souq-warning)')
	const statusBg = computed(() => status.value === 'تم التسليم' ? 'var(--souq-success-soft)' : 'var(--souq-warning-soft)')
	const totalLabel = computed(() => formatPrice(order.value?.total || 0) + " ر.ي")
	const orderDate = computed(() => order.value?.date || "—")
	const paymentLabel = computed(() => order.value?.payment || "الدفع عند الاستلام")
\tconst addressLabel = computed(() => {
\t\tconst saved = order.value?.address || address.value
\t\tif (!saved) return "لم يتم حفظ عنوان"
\t\treturn [saved.city, saved.district, saved.street].filter(Boolean).join("، ")
\t})
\tconst courierLabel = computed(() => order.value?.courier || "سوق اليمن إكسبريس")
\tconst codLabel = computed(() => order.value?.cod ? "الدفع عند الاستلام" : (order.value?.paymentLabel || "دفع إلكتروني"))
\tconst proofLabel = computed(() => order.value?.proofOfDelivery ? "تم رفع إثبات التسليم" : "لا يوجد إثبات تسليم بعد")
\tconst proofDetail = computed(() => order.value?.proofOfDelivery || "سيظهر الإثبات بعد اكتمال التسليم")
	const trackingLabel = computed(() => order.value?.tracking || "TRK-" + orderId.slice(-6))
	const items = computed(() => (order.value?.items || []).map((item) => ({ ...item, priceLabel: formatPrice(item.price) })))
\tconst timeline = computed(() => {
\t\tif (Array.isArray(order.value?.timeline) && order.value.timeline.length) return order.value.timeline
\t\tconst delivered = status.value === 'تم التسليم'
\t\tconst preparing = delivered || status.value === 'جاري التجهيز'
\t\treturn [
\t\t\t{ title: 'تم استلام الطلب', detail: orderDate.value, done: true },
\t\t\t{ title: 'جاري التجهيز', detail: preparing ? 'تم تأكيد الطلب من المتجر' : 'بانتظار المتجر', done: preparing },
\t\t\t{ title: 'تم الشحن', detail: preparing ? 'الشحنة في الطريق' : 'لم يتم الشحن بعد', done: delivered },
\t\t\t{ title: 'تم التسليم', detail: delivered ? 'تم استلام الطلب بنجاح' : 'بانتظار التوصيل', done: delivered },
\t\t]
\t})

	function reorder() {
		if (order.value) reorderOrder(order.value.id)
		router.push('/cart')
	}
	function openReview() {
		const id = order.value?.items?.[0]?.id || 's24-ultra'
		router.push('/review/' + id)
	}
	function openDispute() {
		router.push('/dispute/new')
	}
\tfunction openReturns() {
\t\trouter.push('/returns?id=' + (order.value?.id || orderId))
\t}

	return {
		order, orderId, orderDate, statusLabel, statusColor, statusBg,
\t\ttotalLabel, paymentLabel, addressLabel, trackingLabel, items, timeline,
\t\tcourierLabel, codLabel, proofLabel, proofDetail,
\t\treorder, openReview, openDispute, openReturns,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/order_detail_page.json",
    detail_tree,
    detail_script,
    "Order Detail",
    "/orders/:id",
    "تفاصيل الطلب",
)


# =========================================================
# Vendor application page
# =========================================================
def form_field(label, placeholder, variable):
    return div(
        styles={"display": "flex", "flexDirection": "column", "gap": "6px"},
        children=[
            text(label, "text-sm", TEXT, "var(--souq-weight-bold)"),
            block(
                "TextInput",
                props={
                    "placeholder": placeholder,
                    "modelValue": {"$type": "variable", "name": variable},
                },
                styles={"width": "100%"},
            ),
        ],
    )


vendor_error = div(
    styles={
        "backgroundColor": "var(--souq-danger-soft)",
        "borderRadius": "8px",
        "padding": "8px 10px",
    },
    children=[text("{{ errorMessage }}", "text-xs", RED, "var(--souq-weight-medium)")],
    visibility="{{ errorMessage }}",
)

vendor_benefits = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "12px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "16px",
        "padding": "18px",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                icon("lucide-sparkles", BLUE_DARK, {"fontSize": "18px"}),
                text("لماذا تبيع في سوق اليمن؟", "text-base", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "10px"},
            children=[
                div(
                    styles={"display": "flex", "alignItems": "flex-start", "gap": "9px"},
                    children=[
                        icon(ic, GREEN, {"fontSize": "17px"}),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "2px",
                            },
                            children=[
                                text(title, "text-xs", TEXT, "var(--souq-weight-bold)"),
                                text(detail, "text-2xs", MUTED),
                            ],
                        ),
                    ],
                )
                for ic, title, detail in [
                    (
                        "lucide-users",
                        "جمهور واسع",
                        "مشترٍ من جميع المحافظات والمدن",
                    ),
                    (
                        "lucide-layout-dashboard",
                        "لوحة بائع كاملة",
                        "منتجات وطلبات وشحنات في مكان واحد",
                    ),
                    (
                        "lucide-badge-check",
                        "مسار توثيق واضح",
                        "KYC واعتماد المنتجات خطوة بخطوة",
                    ),
                    (
                        "lucide-wallet",
                        "تسويات موثوقة",
                        "تحويلات بنكية محلية ومتابعة مالية",
                    ),
                ]
            ],
        ),
    ],
)

vendor_steps = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "10px",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "16px",
        "padding": "18px",
    },
    children=[
        text("ماذا يحدث بعد الطلب؟", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                text("1", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
                text("مراجعة أولية خلال يومي عمل", "text-xs", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                text("2", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
                text("توثيق الهوية والبنك عبر KYC", "text-xs", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                text("3", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
                text("تفعيل المتجر وبدء إضافة المنتجات", "text-xs", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

vendor_form = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "16px",
        "maxWidth": "100%",
        "width": "100%",
        "margin": "0px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "16px",
        "padding": "20px",
        "marginTop": "0px",
    },
    mobile={"margin": "16px", "padding": "16px"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "4px"},
            children=[
                text("انضم كبائع", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
                text("أخبرنا عن متجرك وسنتواصل معك خلال يومين عمل", "text-xs", MUTED),
            ],
        ),
        form_field("اسم المتجر", "مثال: متجر سامسونج الرسمي", "storeName"),
        form_field("اسم المالك", "الاسم الكامل", "ownerName"),
        form_field("رقم الهاتف", "+967 7xx xxx xxx", "phone"),
        form_field("المدينة", "صنعاء / عدن / تعز...", "city"),
        form_field("نوع المنتجات", "إلكترونيات، أزياء، بن...", "category"),
        vendor_error,
        block(
            "Button",
            props={
                "label": "إرسال الطلب",
                "variant": "solid",
                "theme": "blue",
                "size": "md",
            },
            events=run("click", "submitApplication()"),
        ),
    ],
    visibility="{{ !submitted }}",
)

vendor_success = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center",
        "gap": "10px",
        "maxWidth": "560px",
        "width": "100%",
        "margin": "40px auto",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "16px",
        "padding": "32px 20px",
        "textAlign": "center",
    },
    mobile={"margin": "24px 16px"},
    children=[
        icon("lucide-circle-check", GREEN, {"fontSize": "56px"}),
        text("تم استلام طلبك من {{ storeName }}!", "text-xl", "var(--souq-success-dark)", "var(--souq-weight-bold)", "h2"),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "3px",
                "backgroundColor": WHITE,
                "borderRadius": "12px",
                "padding": "12px",
                "width": "100%",
            },
            children=[
                text("{{ ownerName }} • {{ city }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                text("{{ phone }}", "text-2xs", MUTED, styles={"direction": "ltr"}),
                text("{{ category }}", "text-2xs", MUTED),
            ],
        ),
        text("سنتواصل معك قريباً على رقم الهاتف الذي أدخلته.", "text-sm", "var(--souq-success)"),
        block(
            "Button",
            props={
                "label": "العودة للرئيسية",
                "variant": "outline",
                "theme": "green",
                "size": "md",
            },
            events=run("click", "router.push('/home')"),
        ),
    ],
    visibility="{{ submitted }}",
)

vendor_form_column = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "16px",
        "flex": "1",
        "minWidth": "0",
    },
    children=[vendor_form],
)

vendor_side = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "16px",
        "flex": "1",
        "minWidth": "300px",
    },
    children=[vendor_benefits, vendor_steps],
)

vendor_apply_layout = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "24px",
        "width": "100%",
        "maxWidth": "1120px",
        "margin": "0px auto",
        "padding": "20px 40px 28px",
    },
    mobile={"flexDirection": "column", "padding": "16px 0px 28px"},
    visibility="{{ !submitted }}",
    children=[vendor_form_column, vendor_side],
)

vendor_tree = phone_shell(
    [mobile_header("كن شريكاً", back=False), vendor_apply_layout, vendor_success],
    active="store",
)

vendor_script = """import { ref } from "vue"
import { cartCount } from "@app/store.js"

export default function setup() {
	const storeName = ref("")
	const ownerName = ref("")
	const phone = ref("")
	const city = ref("")
	const category = ref("")
	const submitted = ref(false)
	const errorMessage = ref("")

	function submitApplication() {
		errorMessage.value = ""
		if (!storeName.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم المتجر"
			return
		}
		if (!ownerName.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم المالك"
			return
		}
		if (phone.value.replace(/\\D/g, "").length < 9) {
			errorMessage.value = "يرجى إدخال رقم هاتف صحيح"
			return
		}
		if (!city.value.trim()) {
			errorMessage.value = "يرجى إدخال المدينة"
			return
		}
		if (!category.value.trim()) {
			errorMessage.value = "يرجى تحديد نوع المنتجات"
			return
		}
		submitted.value = true
	}

	return {
		storeName, ownerName, phone, city, category,
		submitted, errorMessage, submitApplication, cartCount,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/vendor_page.json",
    vendor_tree,
    vendor_script,
    "Vendor Apply",
    "/vendor/apply",
    "كن شريكاً",
)

print("flow pages json written")
