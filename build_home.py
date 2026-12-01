import json
from pathlib import Path

from common import nid, phone_shell

HERE = Path(__file__).parent


def block(
    name,
    bid=None,
    props=None,
    styles=None,
    mobile=None,
    children=None,
    slots=None,
    events=None,
    original=None,
    classes=None,
    block_name=None,
):
    return {
        "componentName": name,
        "componentId": bid or nid(name.lower()),
        "blockName": block_name or name.lower(),
        "attributes": {},
        "classes": classes or [],
        "componentEvents": events or {},
        "componentProps": props or {},
        "componentSlots": slots or {},
        "baseStyles": styles or {},
        "mobileStyles": mobile or {},
        "tabletStyles": {},
        "children": children or [],
        "originalElement": original,
        "parentBlock": None,
    }


def div(styles=None, children=None, mobile=None, bid=None, events=None, classes=None):
    return block(
        "div",
        bid,
        styles=styles,
        children=children,
        mobile=mobile,
        events=events,
        original="div",
        classes=classes,
    )


def text(
    value,
    size="text-sm",
    color="var(--souq-ink)",
    weight=None,
    tag="span",
    styles=None,
    bid=None,
):
    s = {"color": color}
    if weight:
        s["fontWeight"] = weight
    if styles:
        s.update(styles)
    return block(
        "TextBlock", bid, props={"text": value, "fontSize": size, "tag": tag}, styles=s
    )


def icon(name, color="var(--souq-ink)", styles=None):
    s = {"color": color}
    if styles:
        s.update(styles)
    return block("Icon", props={"icon": name}, styles=s)


def run(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}


def runstop(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}


BLUE = "var(--souq-primary)"
BLUE_DARK = "var(--souq-primary)"
GREEN = "var(--souq-success-bright)"
ORANGE = "var(--souq-warning-bright)"
RED = "var(--souq-danger-bright)"
BG = "var(--souq-surface-muted)"
WHITE = "var(--souq-surface)"
TEXT = "var(--souq-ink)"
MUTED = "var(--souq-ink-subtle)"
LIGHT = "var(--souq-ink-faint)"
BORDER = "var(--souq-border)"

root = block(
    "div",
    "root",
    styles={
        "display": "flex",
        "justifyContent": "center",
        "width": "inherit",
        "minHeight": "100%",
        "backgroundColor": BG,
        "direction": "rtl",
        "overflowX": "hidden",
    },
    original="body",
    block_name="body",
)

phone = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "width": "100%",
        "maxWidth": "var(--souq-phone-width)",
        "minHeight": "100vh",
        "backgroundColor": WHITE,
        "paddingBottom": "var(--souq-space-21)",
        "position": "relative",
    }
)

# ---- Header ----
brand = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
    children=[
        text("سوق اليمن", "text-xl", TEXT, "var(--souq-weight-bold)"),
        text("SOUQ YEMEN", "text-xs", MUTED, "var(--souq-weight-medium)"),
    ],
)

cart_badge = div(
    styles={
        "position": "absolute",
        "top": "calc(-1 * var(--souq-size-6))",
        "left": "calc(-1 * var(--souq-size-8))",
        "minWidth": "var(--souq-size-18)",
        "height": "var(--souq-size-18)",
        "borderRadius": "var(--souq-radius-pill)",
        "backgroundColor": BLUE,
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "padding": "var(--souq-space-0) var(--souq-space-1)",
    },
    children=[text("{{ cartCount }}", "text-2xs", WHITE, "var(--souq-weight-bold)")],
)

cart_btn = div(
    styles={
        "position": "relative",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "width": "var(--souq-size-32)",
        "height": "var(--souq-size-32)",
    },
    children=[icon("lucide-shopping-bag", TEXT), cart_badge],
    events=run("click", "router.push('/cart')"),
)

search_btn = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "width": "var(--souq-size-32)",
        "height": "var(--souq-size-32)",
    },
    children=[icon("lucide-search", TEXT)],
    events=run("click", "router.push('/explore')"),
)

header = div(
    styles={
        "display": "none",
        "alignItems": "center",
        "justifyContent": "space-between",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "gap": "var(--souq-space-2)",
        "minHeight": "var(--souq-size-56)",
    },
    mobile={"display": "flex"},
    children=[
        brand,
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
            children=[cart_btn, search_btn],
        ),
    ],
)

# ---- Search row ----
filter_btn = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "width": "var(--souq-size-44)",
        "height": "var(--souq-size-44)",
        "borderRadius": "var(--souq-radius-md)",
        "backgroundColor": "var(--souq-primary-soft)",
        "flexShrink": 0,
    },
    children=[icon("lucide-sliders-horizontal", BLUE_DARK)],
    events=run("click", "router.push('/explore')"),
)

search_box = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "height": "var(--souq-size-44)",
        "flex": "1",
        "borderRadius": "var(--souq-radius-md)",
        "backgroundColor": BG,
        "padding": "var(--souq-space-0) var(--souq-space-3)",
    },
    children=[
        text("ابحث عن منتجات أو متاجر...", "text-sm", LIGHT, styles={"flex": "1"}),
        icon("lucide-search", MUTED),
    ],
    events=run("click", "router.push('/explore')"),
)

search_row = div(
    styles={"display": "none", "gap": "var(--souq-space-2)", "padding": "var(--souq-space-0) var(--souq-space-4) var(--souq-space-3)"},
    mobile={"display": "flex"},
    children=[filter_btn, search_box],
)

# ---- Hero ----
hero_badge = div(
    styles={
        "alignSelf": "flex-start",
        "backgroundColor": "var(--souq-primary-light)",
        "borderRadius": "var(--souq-radius-pill)",
        "padding": "var(--souq-space-1) var(--souq-space-3)",
    },
    children=[text("ضمان لك ولا للبيع", "text-sm", "var(--souq-primary-dark)", "var(--souq-weight-medium)")],
)

hero_cta = div(
    styles={"backgroundColor": WHITE, "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-3) var(--souq-space-5)"},
    children=[text("تصفح العروض", "text-base", BLUE_DARK, "var(--souq-weight-bold)")],
    events=run("click", "router.push('/explore')"),
)

hero_cta2 = div(
    styles={
        "backgroundColor": GREEN,
        "borderRadius": "var(--souq-radius-md)",
        "padding": "var(--souq-space-3) var(--souq-space-5)",
    },
    children=[text("كن شريكاً", "text-base", WHITE, "var(--souq-weight-bold)")],
    events=run("click", "router.push('/vendor/apply')"),
)

hero_image = div(
    styles={
        "display": "flex",
        "width": "42%",
        "height": "var(--souq-size-260)",
        "borderRadius": "var(--souq-radius-2xl)",
        "backgroundColor": "var(--souq-primary-dark)",
        "alignItems": "center",
        "justifyContent": "center",
        "position": "relative",
        "flexShrink": 0,
    },
    mobile={"display": "none"},
    children=[
        icon("lucide-shopping-basket", "var(--souq-primary-soft)", {"fontSize": "var(--souq-icon-90)"}),
        div(
            styles={
                "position": "absolute",
                "bottom": "var(--souq-size-12)",
                "right": "var(--souq-size-12)",
                "backgroundColor": WHITE,
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[text("تشكيلة واسعة من المنتجات", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")],
        ),
    ],
)

hero_text = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "flex": "1"},
    children=[
        hero_badge,
        text(
            "سوق اليمن • من قلب اليمن للجميع",
            "text-lg",
            "var(--souq-primary-soft)",
            "var(--souq-weight-medium)",
        ),
        text(
            "سوّق من أفضل المتاجر في اليمن",
            "text-3xl",
            WHITE,
            "var(--souq-weight-bold)",
            "h1",
            {"lineHeight": "1.3"},
        ),
        text(
            "تسوّق بثقة وسهولة من أفضل المتاجر، مع توصيل موثوق لكافة المناطق.",
            "text-base",
            "var(--souq-primary-soft)",
            styles={"lineHeight": "1.7"},
        ),
        div(
            styles={
                "display": "flex",
                "gap": "var(--souq-space-2)",
                "alignItems": "center",
                "marginTop": "var(--souq-space-1)",
            },
            children=[hero_cta, hero_cta2],
        ),
    ],
)

hero = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "center",
        "gap": "var(--souq-space-6)",
        "margin": "var(--souq-space-0)",
        "padding": "var(--souq-space-8)",
        "borderRadius": "var(--souq-radius-4xl)",
        "backgroundColor": BLUE_DARK,
    },
    mobile={
        "flexDirection": "column",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
        "padding": "var(--souq-space-6) var(--souq-space-5)",
        "gap": "var(--souq-space-3)",
    },
    children=[hero_image, hero_text],
)


def section_title(label, action=None, sub=None, action_route=None):
    right = div(
        styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
        children=[text(label, "text-xl", TEXT, "var(--souq-weight-medium)")]
        + ([text(sub, "text-xs", MUTED)] if sub else []),
    )
    kids = [right]
    if action:
        kids.append(
            div(
                children=[text(action, "text-base", BLUE_DARK, "var(--souq-weight-medium)")],
                events=run("click", "router.push('%s')" % action_route) if action_route else None,
            )
        )
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "space-between",
            "gap": "var(--souq-space-2)",
            "padding": "var(--souq-space-6) var(--souq-space-0) var(--souq-space-3)",
        },
        mobile={"padding": "var(--souq-space-5) var(--souq-space-4) var(--souq-space-2)"},
        children=kids,
    )


# ---- Categories ----
cat_cards = []
for cat in [
    {"id": "electronics", "label": "إلكترونيات", "icon": "lucide-smartphone", "tone": "var(--souq-primary-soft)", "count": 2},
    {"id": "fashion", "label": "أزياء", "icon": "lucide-shirt", "tone": "var(--souq-success-soft)", "count": 1},
    {"id": "beauty", "label": "عناية وبشرة", "icon": "lucide-sparkles", "tone": "var(--souq-warning-soft)", "count": 1},
    {"id": "home", "label": "منتجات منزلية", "icon": "lucide-house", "tone": "var(--souq-accent-purple-soft)", "count": 1},
    {"id": "coffee", "label": "بن ومشروبات", "icon": "lucide-coffee", "tone": "var(--souq-surface-warm)", "count": 1},
]:
    circle = div(
        styles={
            "width": "var(--souq-size-64)",
            "height": "var(--souq-size-64)",
            "borderRadius": "var(--souq-radius-pill)",
            "backgroundColor": cat["tone"],
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "center",
        },
        children=[icon(cat["icon"], "var(--souq-ink-strong)", {"fontSize": "var(--souq-icon-28)"})],
    )
    cat_cards.append(
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "minWidth": "var(--souq-size-76)",
            },
            children=[circle, text(cat["label"], "text-sm", TEXT, "var(--souq-weight-medium)"), text(str(cat["count"]) + (" منتج" if cat["count"] == 1 else " منتجات"), "text-xs", MUTED)],
            events=run("click", "router.push('/category/%s')" % cat["id"]),
        )
    )

category_row = div(
    styles={
        "display": "flex",
        "justifyContent": "center",
        "gap": "var(--souq-space-4)",
        "padding": "var(--souq-space-1) var(--souq-space-0) var(--souq-space-2)",
        "overflowX": "auto",
    },
    mobile={"justifyContent": "flex-start", "gap": "var(--souq-space-2)", "padding": "var(--souq-space-1) var(--souq-space-4) var(--souq-space-2)"},
    children=cat_cards,
)

# ---- Deal card ----
deal_badge = div(
    styles={
        "alignSelf": "flex-start",
        "backgroundColor": "var(--souq-danger-soft)",
        "borderRadius": "var(--souq-radius-xs)",
        "padding": "var(--souq-space-1) var(--souq-space-2)",
    },
    children=[text("خصم 50% - لفترة محدودة", "text-sm", RED, "var(--souq-weight-bold)")],
)

deal_price = div(
    styles={"display": "flex", "alignItems": "baseline", "gap": "var(--souq-space-2)"},
    children=[
        text("24,000 ر.ي", "text-base", LIGHT, styles={"textDecoration": "line-through"}),
        text("12,000 ر.ي", "text-2xl", RED, "var(--souq-weight-bold)"),
    ],
)

progress = div(
    styles={
        "height": "var(--souq-size-6)",
        "backgroundColor": BG,
        "borderRadius": "var(--souq-radius-pill)",
        "overflow": "hidden",
    },
    children=[
        div(
            styles={
                "width": "78%",
                "height": "100%",
                "backgroundColor": ORANGE,
                "borderRadius": "var(--souq-radius-pill)",
            }
        )
    ],
)

deal_info = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)", "flex": "1"},
    children=[
        deal_badge,
        text("سماعات لاسلكية بعزل للصوت", "text-xl", TEXT, "var(--souq-weight-medium)", styles={"lineHeight": "1.3"}),
        text("محافظة صنعاء", "text-sm", MUTED),
        deal_price,
        progress,
        text("بقي 3 فقط!", "text-sm", ORANGE, "var(--souq-weight-medium)"),
    ],
)

deal_image = div(
    styles={
        "width": "var(--souq-size-112)",
        "height": "var(--souq-size-112)",
        "borderRadius": "var(--souq-radius-2xl)",
        "backgroundColor": "var(--souq-surface-alt)",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "flexShrink": 0,
    },
    children=[icon("lucide-headphones", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-48)"})],
)

deal_card = div(
    styles={
        "display": "flex",
        "gap": "var(--souq-space-3)",
        "alignItems": "center",
        "margin": "var(--souq-space-1) var(--souq-space-0)",
        "padding": "var(--souq-space-3)",
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-4xl)",
        "backgroundColor": WHITE,
    },
    mobile={"margin": "var(--souq-space-1) var(--souq-space-4)"},
    children=[deal_info, deal_image],
    events=run("click", "router.push('/product?id=earbuds')"),
)

# ---- Product grid ----
product_image = div(
    styles={
        "height": "var(--souq-size-150)",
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
            styles={"color": "var(--souq-ink-muted)", "fontSize": "var(--souq-icon-52)"},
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
            events={
                "click.stop": {
                    "action": "Run Script",
                    "event": "click.stop",
                    "script": "toggleWishlist(dataItem.id)",
                }
            },
        ),
    ],
)

product_body = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "padding": "var(--souq-space-3)",
    },
    children=[
        text("{{ dataItem.category }}", "text-xs", MUTED),
        text(
            "{{ dataItem.name }}",
            "text-base",
            TEXT,
            "var(--souq-weight-medium)",
            styles={
                "minHeight": "var(--souq-size-44)",
                "lineHeight": "1.4",
            },
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
            children=[
                icon("lucide-star", ORANGE, {"fontSize": "var(--souq-icon-14)"}),
                text(
                    "{{ dataItem.rating }} ({{ dataItem.reviews }})", "text-sm", MUTED
                ),
            ],
        ),
        text("{{ dataItem.priceLabel }} ر.ي", "text-xl", BLUE_DARK, "var(--souq-weight-bold)"),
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

product_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "borderRadius": "var(--souq-radius-2xl)",
        "border": "var(--souq-border-hairline)",
        "backgroundColor": WHITE,
        "overflow": "hidden",
    },
    children=[product_image, product_body],
    events=run("click", "router.push('/product?id=' + dataItem.id)"),
)

product_grid = block(
    "Repeater",
    props={"data": "{{ featured }}", "dataKey": "id"},
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(4, minmax(0, 1fr))",
        "gap": "var(--souq-space-4)",
        "padding": "var(--souq-space-0)",
    },
    mobile={
        "gridTemplateColumns": "repeat(2, minmax(0, 1fr))",
        "gap": "var(--souq-space-3)",
        "padding": "var(--souq-space-0) var(--souq-space-4)",
    },
    slots={"default": {"slotName": "default", "slotContent": [product_card]}},
)

# ---- Trust strip ----
trust_items = []
for ic, label in [
    ("lucide-shield-check", "دفع آمن"),
    ("lucide-truck", "توصيل سريع"),
    ("lucide-headset", "دعم 24/7"),
]:
    trust_items.append(
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                icon(ic, BLUE_DARK, {"fontSize": "var(--souq-icon-22)"}),
                text(label, "text-sm", MUTED, "var(--souq-weight-medium)"),
            ],
        )
    )

trust = div(
    styles={
        "display": "flex",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-5) var(--souq-space-0) var(--souq-space-2)",
        "padding": "var(--souq-space-3) var(--souq-space-2)",
        "borderRadius": "var(--souq-radius-2xl)",
        "backgroundColor": BG,
    },
    mobile={"margin": "var(--souq-space-5) var(--souq-space-4) var(--souq-space-2)"},
    children=trust_items,
)


# ---- Bottom nav ----
def nav_item(ic, label, color, script=None):
    return div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "alignItems": "center",
            "gap": "var(--souq-space-1)",
            "flex": "1",
            "padding": "var(--souq-space-1) var(--souq-space-0)",
        },
        children=[
            icon(ic, color, {"fontSize": "var(--souq-icon-22)"}),
            text(label, "text-sm", color, "var(--souq-weight-medium)"),
        ],
        events=run("click", script) if script else None,
    )


bottom_nav = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "backgroundColor": WHITE,
        "borderTop": "var(--souq-border-hairline)",
        "padding": "var(--souq-space-2) var(--souq-space-1)",
        "position": "sticky",
        "bottom": "0",
        "zIndex": "10",
    },
    children=[
        nav_item("lucide-house", "الرئيسية", BLUE_DARK),
        nav_item("lucide-compass", "استكشاف", MUTED, "router.push('/explore')"),
        nav_item("lucide-shopping-cart", "السلة", MUTED, "router.push('/cart')"),
        nav_item("lucide-store", "المتجر", MUTED, "router.push('/store')"),
    ],
)

tree = phone_shell(
    [
        header,
        search_row,
        hero,
        section_title("التصنيفات الشائعة", "عرض الكل", action_route="/explore"),
        category_row,
        section_title("عروض حصرية وخصومات"),
        deal_card,
        section_title(
            "منتجات مميزة",
            "عرض الكل",
            "مختارة من أفضل المتاجر اليمنية",
            "/explore",
        ),
        product_grid,
        trust,
    ],
    active="home",
)

script = """import { products, formatPrice } from "@app/data.js"
import { cartCount, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup() {
	const featured = products.map((product) => ({
		...product,
		priceLabel: formatPrice(product.price),
	}))

	return { featured, cartCount, addToCart, toggleWishlist, isWishlisted }
}
"""

page = {
    "studio_app": "marketplace",
    "page_title": "Home",
    "tab_title": "سوق اليمن",
    "route": "/home",
    "published": 1,
    "allow_guest": 0,
    "blocks": json.dumps(tree, separators=(",", ":")),
    "draft_blocks": json.dumps(tree, separators=(",", ":")),
    "resources": [],
    "variables": [],
    "script": 'import "@app/theme.css"\n' + script,
}
(HERE / "home_page.json").write_text(json.dumps(page, indent=2), encoding="utf-8")
print("home page json written")
