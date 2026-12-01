from common import *


def runstop(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}


def mobile_header(title_bind, back=True, trail=True):
    kids = [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
            children=(
                [
                    div(
                        styles={
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                            "width": "var(--souq-size-28)",
                            "height": "var(--souq-size-28)",
                        },
                        children=[
                            icon("lucide-arrow-right", TEXT, {"fontSize": "var(--souq-icon-22)"})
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
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
                children=[
                    div(
                        styles={
                            "position": "relative",
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                            "width": "var(--souq-size-30)",
                            "height": "var(--souq-size-30)",
                        },
                        children=[
                            icon("lucide-shopping-bag", TEXT, {"fontSize": "var(--souq-icon-22)"}),
                            div(
                                styles={
                                    "position": "absolute",
                                    "top": "calc(-1 * var(--souq-size-6))",
                                    "left": "calc(-1 * var(--souq-size-8))",
                                    "minWidth": "var(--souq-size-17)",
                                    "height": "var(--souq-size-17)",
                                    "borderRadius": "var(--souq-radius-pill)",
                                    "backgroundColor": BLUE,
                                    "display": "flex",
                                    "alignItems": "center",
                                    "justifyContent": "center",
                                    "padding": "var(--souq-space-0) var(--souq-space-1)",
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
            "padding": "var(--souq-space-3) var(--souq-space-4)",
            "minHeight": "var(--souq-size-56)",
            "gap": "var(--souq-space-2)",
            "borderBottom": "var(--souq-border-hairline)",
        },
        mobile={"display": "flex"},
        children=kids,
    )


def filter_chip(label, expr, setter):
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "gap": "var(--souq-space-1)",
            "height": "var(--souq-size-34)",
            "padding": "var(--souq-space-0) var(--souq-space-3)",
            "borderRadius": "var(--souq-radius-pill)",
            "border": "var(--souq-border-hairline)",
            "backgroundColor": "{{ " + expr + " ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
            "color": "{{ " + expr + " ? 'var(--souq-border-active-color)' : 'var(--souq-ink-subtle)' }}",
            "flexShrink": "0",
            "fontWeight": "var(--souq-weight-medium)",
        },
        children=[
            text(label, "text-xs", "{{ " + expr + " ? 'var(--souq-border-active-color)' : 'var(--souq-ink-subtle)' }}", "var(--souq-weight-medium)")
        ],
        events=run("click", setter),
    )


def product_card(heart=True):
    image = div(
        styles={
            "height": "var(--souq-size-132)",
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
                styles={"color": "var(--souq-ink-muted)", "fontSize": "var(--souq-icon-46)"},
            ),
            div(
                styles={
                    "position": "absolute",
                    "top": "var(--souq-size-8)",
                    "right": "var(--souq-size-8)",
                    "backgroundColor": ORANGE,
                    "borderRadius": "var(--souq-radius-xs)",
                    "padding": "var(--souq-space-1) var(--souq-space-2)",
                },
                children=[text("{{ dataItem.discount }}", "text-2xs", WHITE, "var(--souq-weight-bold)")],
            ),
        ]
        + (
            [
                div(
                    styles={
                        "position": "absolute",
                        "top": "var(--souq-size-8)",
                        "left": "var(--souq-size-8)",
                        "width": "var(--souq-size-28)",
                        "height": "var(--souq-size-28)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": "{{ isWishlisted(dataItem.id) ? 'var(--souq-danger-soft)' : 'var(--souq-surface)' }}",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[
                        icon(
                            "lucide-heart",
                            "{{ isWishlisted(dataItem.id) ? 'var(--souq-danger-bright)' : 'var(--souq-border-strong)' }}",
                            {"fontSize": "var(--souq-icon-16)"},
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
            "gap": "var(--souq-space-2)",
            "padding": "var(--souq-space-3)",
        },
        children=[
            text("{{ dataItem.category }}", "text-2xs", MUTED),
            text(
                "{{ dataItem.name }}",
                "text-sm",
                TEXT,
                "var(--souq-weight-bold)",
                styles={"minHeight": "var(--souq-size-38)", "lineHeight": "1.4"},
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
                children=[
                    icon("lucide-star", ORANGE, {"fontSize": "var(--souq-icon-14)"}),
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
            "borderRadius": "var(--souq-radius-3xl)",
            "border": "var(--souq-border-hairline)",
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
            "gap": "var(--souq-space-4)",
        },
        mobile={
            "gridTemplateColumns": "repeat(" + str(mobile_cols) + ", minmax(0, 1fr))",
            "gap": "var(--souq-space-3)",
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
            "padding": "var(--souq-space-5) var(--souq-space-0) var(--souq-space-2)",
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
        "gap": "var(--souq-space-4)",
        "padding": "var(--souq-space-7)",
        "borderRadius": "var(--souq-radius-4xl)",
        "backgroundColor": "{{ category.tone }}",
    },
    mobile={"padding": "var(--souq-space-5) var(--souq-space-4)", "borderRadius": "var(--souq-radius-none)"},
    children=[
        div(
            styles={
                "width": "var(--souq-size-72)",
                "height": "var(--souq-size-72)",
                "borderRadius": "var(--souq-radius-pill)",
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
                    styles={"color": "var(--souq-ink-strong)", "fontSize": "var(--souq-icon-36)"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("تصفح قسم", "text-xs", MUTED, "var(--souq-weight-medium)"),
                text("{{ category.label }}", "text-3xl", TEXT, "var(--souq-weight-bold)", "h1"),
                text("منتجات مختارة من متاجر موثوقة في اليمن", "text-sm", MUTED),
            ],
        ),
    ],
)

cat_search = div(
    styles={"display": "block", "padding": "var(--souq-space-4) var(--souq-space-0) var(--souq-space-2)"},
    mobile={"padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-2)"},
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
                "gap": "var(--souq-space-2)",
                "padding": "var(--souq-space-3) var(--souq-space-3)",
                "borderRadius": "var(--souq-radius-xl)",
                "backgroundColor": "{{ " + selected + " ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
                "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ " + selected + " ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
            },
            children=[
                icon(ic, "{{ " + selected + " ? 'var(--souq-border-active-color)' : 'var(--souq-ink-subtle)' }}", {"fontSize": "var(--souq-icon-18)"}),
                text(label, "text-sm", "{{ " + selected + " ? 'var(--souq-border-active-color)' : 'var(--souq-ink)' }}", "var(--souq-weight-bold)"),
            ],
            events=run("click", "router.push('/category/" + cid + "')"),
        )
    )

cat_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "width": "var(--souq-size-220)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
    },
    mobile={"display": "none"},
    children=[text("التصنيفات", "text-base", TEXT, "var(--souq-weight-bold)")] + cat_sidebar_items,
)

cat_mobile_nav = div(
    styles={"display": "none"},
    mobile={
        "display": "flex",
        "gap": "var(--souq-space-2)",
        "overflowX": "auto",
        "padding": "var(--souq-space-0) var(--souq-space-4) var(--souq-space-2)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "height": "var(--souq-size-34)",
                "padding": "var(--souq-space-0) var(--souq-space-3)",
                "borderRadius": "var(--souq-radius-pill)",
                "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ activeCategory === '" + cid + "' ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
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
        "gap": "var(--souq-space-2)",
        "padding": "var(--souq-space-2) var(--souq-space-0) var(--souq-space-3)",
        "overflowX": "auto",
        "flexWrap": "nowrap",
    },
    mobile={"padding": "var(--souq-space-2) var(--souq-space-4) var(--souq-space-3)"},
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
        "padding": "var(--souq-space-1) var(--souq-space-0) var(--souq-space-3)",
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
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "padding": "var(--souq-space-0)"},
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
        "gap": "var(--souq-space-4)",
        "padding": "var(--souq-space-4) var(--souq-space-10) var(--souq-space-2)",
    },
    mobile={"padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-2)", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("منتجاتك المفضلة", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
                text("{{ items.length }} منتجات محفوظة", "text-xs", MUTED),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-4)"},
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
        "gap": "var(--souq-space-3)",
        "padding": "var(--souq-space-3) var(--souq-space-0)",
        "borderBottom": "var(--souq-border-hairline)",
    },
    mobile={"display": "none"},
    children=[
        div(
            styles={
                "width": "var(--souq-size-76)",
                "height": "var(--souq-size-76)",
                "borderRadius": "var(--souq-radius-xl)",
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
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "flex": "1"},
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
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "minWidth": "var(--souq-size-120)"},
            children=[
                text("{{ dataItem.priceLabel }} ر.ي", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text("شامل الضريبة", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                block(
                    "Button",
                    props={"label": "أضف للسلة", "variant": "solid", "theme": "blue", "size": "xs"},
                    events=runstop("click.stop", "addToCart(dataItem)"),
                ),
                div(
                    styles={
                        "width": "var(--souq-size-32)",
                        "height": "var(--souq-size-32)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[icon("lucide-trash-2", RED, {"fontSize": "var(--souq-icon-18)"})],
                    events=runstop("click.stop", "toggleWishlist(dataItem.id)"),
                ),
            ],
        ),
    ],
)

wish_rows = block(
    "Repeater",
    props={"data": "{{ items }}", "dataKey": "id", "emptyStateMessage": ""},
    styles={"display": "flex", "flexDirection": "column", "padding": "var(--souq-space-0) var(--souq-space-10)"},
    slots={"default": {"slotName": "default", "slotContent": [wish_row]}},
)

wish_mobile_grid = div(
    styles={"display": "none", "padding": "var(--souq-space-2) var(--souq-space-4) var(--souq-space-6)"},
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
        "gap": "var(--souq-space-3)",
        "padding": "var(--souq-space-16) var(--souq-space-4)",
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
            children=[icon("lucide-heart", LIGHT, {"fontSize": "var(--souq-icon-28)"})],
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
        "borderRadius": "var(--souq-radius-xs)",
        "padding": "var(--souq-space-1) var(--souq-space-2)",
    },
    children=[
        text("{{ dataItem.status }}", "text-xs", "{{ dataItem.statusColor }}", "var(--souq-weight-bold)")
    ],
)

order_item_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "padding": "var(--souq-space-2) var(--souq-space-0)",
        "borderBottom": "var(--souq-border-hairline)",
    },
    children=[
        div(
            styles={
                "width": "var(--souq-size-34)",
                "height": "var(--souq-size-34)",
                "borderRadius": "var(--souq-radius-md)",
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
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "var(--souq-icon-18)"},
                )
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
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
        "gap": "var(--souq-space-2)",
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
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
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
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
                "paddingTop": "var(--souq-space-2)",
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
                "gap": "var(--souq-space-2)",
                "backgroundColor": "{{ dataItem.statusBg }}",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[
                icon("lucide-truck", "{{ dataItem.statusColor }}", {"fontSize": "var(--souq-icon-16)"}),
                text("{{ dataItem.statusNote }}", "text-xs", "{{ dataItem.statusColor }}", "var(--souq-weight-medium)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-4)"},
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
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
    slots={"default": {"slotName": "default", "slotContent": [order_card]}},
)

orders_header = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
    children=[
        text("طلباتي", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
        text("تابع حالة طلباتك من متاجر اليمن", "text-xs", MUTED),
    ],
)

orders_filters = div(
    styles={"display": "flex", "gap": "var(--souq-space-2)", "overflowX": "auto", "padding": "var(--souq-space-1) var(--souq-space-0) var(--souq-space-3)"},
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
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-xl)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-pen-line", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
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
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-warning-soft)",
        "borderRadius": "var(--souq-radius-xl)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-scale", "var(--souq-warning)", {"fontSize": "var(--souq-icon-18)"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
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
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("{{ points }}", "text-xl", BLUE_DARK, "var(--souq-weight-bold)"),
                text("نقاط المكافآت", "text-2xs", MUTED),
            ],
        ),
        icon("lucide-gift", BLUE_DARK, {"fontSize": "var(--souq-icon-24)"}),
    ],
)

orders_sidebar = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "width": "var(--souq-size-320)", "flexShrink": 0},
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
        "gap": "var(--souq-space-6)",
        "maxWidth": "var(--souq-container)",
        "width": "100%",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-6)",
    },
    mobile={"flexDirection": "column", "padding": "var(--souq-space-4)"},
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
        "borderRadius": "var(--souq-radius-pill)",
        "padding": "var(--souq-space-1) var(--souq-space-3)",
    },
    classes=["souq-badge", "souq-badge--info"],
    children=[text("{{ statusLabel }}", "text-xs", "{{ statusColor }}", "var(--souq-weight-bold)")],
)

detail_header = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "justifyContent": "space-between",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("#{{ orderId }}", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
                text("{{ orderDate }}", "text-xs", MUTED),
                detail_status,
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "alignItems": "flex-end", "gap": "var(--souq-space-1)"},
            children=[
                text("{{ totalLabel }}", "text-xl", BLUE_DARK, "var(--souq-weight-bold)"),
                text("شامل الضريبة", "text-2xs", MUTED),
            ],
        ),
    ],
)

timeline_row = div(
    styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-3)"},
    children=[
        div(
            styles={
                "width": "var(--souq-size-22)",
                "height": "var(--souq-size-22)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": "{{ dataItem.done ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[
                icon(
                    "{{ dataItem.done ? 'lucide-check' : 'lucide-clock' }}",
                    "{{ dataItem.done ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}",
                    {"fontSize": "var(--souq-icon-13)"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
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
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
    slots={"default": {"slotName": "default", "slotContent": [timeline_row]}},
)

detail_item_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "padding": "var(--souq-space-2) var(--souq-space-0)",
        "borderBottom": "var(--souq-border-hairline)",
    },
    children=[
        div(
            styles={
                "width": "var(--souq-size-40)",
                "height": "var(--souq-size-40)",
                "borderRadius": "var(--souq-radius-md)",
                "backgroundColor": "{{ dataItem.tone }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[
                block(
                    "Icon",
                    props={"icon": "{{ dataItem.icon }}"},
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "var(--souq-icon-20)"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "flex": "1", "minWidth": "0"},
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
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        text("تتبع الشحنة", "text-base", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "justifyContent": "center",
                "gap": "var(--souq-space-2)",
                "height": "var(--souq-size-150)",
                "borderRadius": "var(--souq-radius-xl)",
                "backgroundColor": BG,
                "border": "var(--souq-border-dashed)",
            },
            children=[
                icon("lucide-map-pin", BLUE_DARK, {"fontSize": "var(--souq-icon-30)"}),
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
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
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
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    children=[
        block("Button", props={"label": "إعادة الطلب", "variant": "solid", "theme": "blue", "size": "md"}, events=run("click", "reorder()")),
        block("Button", props={"label": "تتبع المرتجعات", "variant": "outline", "theme": "blue", "size": "md"}, events=run("click", "openReturns()")),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)"},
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
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        text("إثبات التسليم", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("{{ proofLabel }}", "text-xs", MUTED),
        text("{{ proofDetail }}", "text-2xs", LIGHT),
    ],
)

detail_empty = div(
    styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "var(--souq-space-3)", "padding": "var(--souq-space-16) var(--souq-space-4)"},
    visibility="{{ !order }}",
    children=[
        icon("lucide-package", LIGHT, {"fontSize": "var(--souq-icon-36)"}),
        text("الطلب غير موجود", "text-base", TEXT, "var(--souq-weight-bold)"),
        div(children=[text("العودة لطلباتي ←", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")], events=run("click", "router.push('/orders')")),
    ],
)

detail_main = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-4)", "flex": "1", "minWidth": "0"},
    visibility="{{ !!order }}",
    children=[
        detail_header,
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-4)"},
            children=[text("مسار الطلب", "text-base", TEXT, "var(--souq-weight-bold)"), detail_timeline],
        ),
        detail_tracking,
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-4)"},
            children=[text("المنتجات", "text-base", TEXT, "var(--souq-weight-bold)"), detail_items],
        ),
    ],
)

detail_side = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-4)", "width": "var(--souq-size-320)", "flexShrink": 0},
    mobile={"width": "100%"},
    visibility="{{ !!order }}",
    children=[detail_info, detail_proof, detail_actions],
)

detail_content = div(
    styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-6)", "maxWidth": "var(--souq-container)", "width": "100%", "margin": "var(--souq-space-0) auto", "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)"},
    mobile={"flexDirection": "column", "padding": "var(--souq-space-4)"},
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
        styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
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
        "borderRadius": "var(--souq-radius-md)",
        "padding": "var(--souq-space-2) var(--souq-space-3)",
    },
    children=[text("{{ errorMessage }}", "text-xs", RED, "var(--souq-weight-medium)")],
    visibility="{{ errorMessage }}",
)

vendor_benefits = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-4xl)",
        "padding": "var(--souq-space-5)",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-sparkles", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                text("لماذا تبيع في سوق اليمن؟", "text-base", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
            children=[
                div(
                    styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-2)"},
                    children=[
                        icon(ic, GREEN, {"fontSize": "var(--souq-icon-17)"}),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "var(--souq-space-1)",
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
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-4xl)",
        "padding": "var(--souq-space-5)",
    },
    children=[
        text("ماذا يحدث بعد الطلب؟", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                text("1", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
                text("مراجعة أولية خلال يومي عمل", "text-xs", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                text("2", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
                text("توثيق الهوية والبنك عبر KYC", "text-xs", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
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
        "gap": "var(--souq-space-4)",
        "maxWidth": "100%",
        "width": "100%",
        "margin": "var(--souq-space-0)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-4xl)",
        "padding": "var(--souq-space-5)",
        "marginTop": "var(--souq-space-0)",
    },
    mobile={"margin": "var(--souq-space-4)", "padding": "var(--souq-space-4)"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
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
        "gap": "var(--souq-space-3)",
        "maxWidth": "var(--souq-form-width)",
        "width": "100%",
        "margin": "var(--souq-space-10) auto",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "var(--souq-radius-4xl)",
        "padding": "var(--souq-space-8) var(--souq-space-5)",
        "textAlign": "center",
    },
    mobile={"margin": "var(--souq-space-6) var(--souq-space-4)"},
    children=[
        icon("lucide-circle-check", GREEN, {"fontSize": "var(--souq-icon-56)"}),
        text("تم استلام طلبك من {{ storeName }}!", "text-xl", "var(--souq-success-dark)", "var(--souq-weight-bold)", "h2"),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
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
        "gap": "var(--souq-space-4)",
        "flex": "1",
        "minWidth": "0",
    },
    children=[vendor_form],
)

vendor_side = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "flex": "1",
        "minWidth": "var(--souq-size-300)",
    },
    children=[vendor_benefits, vendor_steps],
)

vendor_apply_layout = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container-mid)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "padding": "var(--souq-space-4) var(--souq-space-0) var(--souq-space-7)"},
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
