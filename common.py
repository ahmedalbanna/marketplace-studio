import json
from pathlib import Path

_counter = 0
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


def nid(prefix):
    global _counter
    _counter += 1
    return f"{prefix}-{_counter:02d}"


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
    visibility=None,
):
    if name == "Repeater":
        props = dict(props or {})
        props.setdefault("emptyStateMessage", "لا توجد بيانات لعرضها حالياً")
    b = {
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
    if visibility is not None:
        b["visibilityCondition"] = visibility
    return b


def div(
    styles=None, children=None, mobile=None, bid=None, events=None, visibility=None, classes=None
):
    return block(
        "div",
        bid,
        styles=styles,
        children=children,
        mobile=mobile,
        events=events,
        original="div",
        visibility=visibility,
        classes=classes,
    )


def text(
    value, size="text-sm", color=TEXT, weight=None, tag="span", styles=None, bid=None
):
    s = {"color": color}
    if weight:
        s["fontWeight"] = weight
    if styles:
        s.update(styles)
    return block(
        "TextBlock", bid, props={"text": value, "fontSize": size, "tag": tag}, styles=s
    )


def icon(name, color=TEXT, styles=None):
    s = {"color": color}
    if styles:
        s.update(styles)
    return block("Icon", props={"icon": name}, styles=s)


def run(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}

def reset_demo_button():
    return div(
        styles={
            "position": "fixed",
            "left": "var(--souq-size-16)",
            "bottom": "var(--souq-size-16)",
            "zIndex": "30",
            "display": "flex",
            "alignItems": "center",
            "gap": "var(--souq-space-2)",
            "padding": "var(--souq-space-2) var(--souq-space-3)",
            "borderRadius": "var(--souq-radius-pill)",
            "backgroundColor": WHITE,
            "border": "var(--souq-border-hairline)",
            "boxShadow": "var(--souq-elevation-2)",
        },
        mobile={"left": "var(--souq-size-12)", "bottom": "var(--souq-size-140)", "padding": "var(--souq-space-2) var(--souq-space-2)"},
        children=[
            icon("lucide-rotate-ccw", MUTED, {"fontSize": "var(--souq-icon-15)"}),
            text("إعادة تعيين", "text-2xs", MUTED, "var(--souq-weight-bold)"),
        ],
        events=run(
            "click",
            "localStorage.removeItem('souq_marketplace_state_v1'); location.reload()",
        ),
    )



def phone_shell(children, active=None, action_bar=False):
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
            "maxWidth": "var(--souq-container-wide)",
            "minHeight": "100vh",
            "backgroundColor": WHITE,
            "padding": "var(--souq-space-0) var(--souq-space-10) var(--souq-space-10)",
            "position": "relative",
        },
        mobile={
            "maxWidth": "var(--souq-phone-width)",
            "padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-35)" if action_bar else "var(--souq-space-0) var(--souq-space-0) var(--souq-space-35)",
        },
    )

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
                text(label, "text-xs", color, "var(--souq-weight-medium)"),
            ],
            events=run("click", script) if script else None,
        )

    nav = div(
        styles={
            "display": "none",
            "flexDirection": "row",
            "backgroundColor": WHITE,
            "borderTop": "var(--souq-border-hairline)",
            "boxShadow": "var(--souq-elevation-3)",
            "padding": "var(--souq-space-2) var(--souq-space-1)",
            "position": "sticky",
            "bottom": "0",
            "zIndex": "10",
        },
        mobile={
            "display": "flex",
            "position": "fixed",
            "left": "0",
            "right": "0",
            "bottom": "0",
            "zIndex": "11",
        },
        children=[
            nav_item(
                "lucide-house",
                "الرئيسية",
                BLUE_DARK if active == "home" else MUTED,
                None if active == "home" else "router.push('/home')",
            ),
            nav_item(
                "lucide-compass",
                "استكشاف",
                BLUE_DARK if active == "explore" else MUTED,
                None if active == "explore" else "router.push('/explore')",
            ),
            nav_item(
                "lucide-shopping-cart",
                "السلة",
                BLUE_DARK if active == "cart" else MUTED,
                None if active == "cart" else "router.push('/cart')",
            ),
            nav_item(
                "lucide-heart",
                "المفضلة",
                BLUE_DARK if active == "wishlist" else MUTED,
                None if active == "wishlist" else "router.push('/wishlist')",
            ),
            nav_item(
                "lucide-store",
                "المتجر",
                BLUE_DARK if active == "store" else MUTED,
                None if active == "store" else "router.push('/store')",
            ),
        ],
    )

    def top_link(label, script):
        return div(
            styles={"padding": "var(--souq-space-2) var(--souq-space-1)"},
            children=[text(label, "text-sm", MUTED, "var(--souq-weight-medium)")],
            events=run("click", script) if script else None,
        )

    desktop_bar = div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "space-between",
            "gap": "var(--souq-space-4)",
            "padding": "var(--souq-space-4) var(--souq-space-0)",
            "borderBottom": "var(--souq-border-hairline)",
        },
        mobile={"display": "none"},
        children=[
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                children=[
                    icon("lucide-store", BLUE_DARK, {"fontSize": "var(--souq-icon-24)"}),
                    div(
                        styles={
                            "display": "flex",
                            "flexDirection": "column",
                            "gap": "var(--souq-space-1)",
                        },
                        children=[
                            text("سوق اليمن", "text-base", TEXT, "var(--souq-weight-bold)"),
                            text("SOUQ YEMEN", "text-2xs", MUTED, "var(--souq-weight-medium)"),
                        ],
                    ),
                ],
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-5)"},
                children=[
                    top_link("الرئيسية", "router.push('/home')"),
                    top_link("استكشاف", "router.push('/explore')"),
                    top_link("السلة", "router.push('/cart')"),
                    top_link("المفضلة", "router.push('/wishlist')"),
                    top_link("طلباتي", "router.push('/orders')"),
                    top_link("المتجر", "router.push('/store')"),
                ],
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
                children=[
                    div(
                        styles={
                            "display": "flex",
                            "alignItems": "center",
                            "gap": "var(--souq-space-2)",
                            "backgroundColor": BG,
                            "borderRadius": "var(--souq-radius-md)",
                            "padding": "var(--souq-space-2) var(--souq-space-3)",
                            "minWidth": "var(--souq-size-240)",
                        },
                        children=[
                            text(
                                "ابحث عن منتجات أو متاجر...",
                                "text-sm",
                                LIGHT,
                                styles={"flex": "1"},
                            ),
                            icon("lucide-search", MUTED),
                        ],
                        events=run("click", "router.push('/explore')"),
                    ),
                    icon("lucide-shopping-bag", TEXT, {"fontSize": "var(--souq-icon-22)"}),
                    div(
                        styles={
                            "backgroundColor": BLUE_DARK,
                            "borderRadius": "var(--souq-radius-md)",
                            "padding": "var(--souq-space-2) var(--souq-space-4)",
                        },
                        children=[text("حسابي", "text-xs", WHITE, "var(--souq-weight-bold)")],
                        events=run("click", "router.push('/account')"),
                    ),
                ],
            ),
        ],
    )

    desktop_footer = div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "space-between",
            "gap": "var(--souq-space-6)",
            "marginTop": "var(--souq-space-10)",
            "padding": "var(--souq-space-6) var(--souq-space-0)",
            "borderTop": "var(--souq-border-hairline)",
        },
        mobile={"display": "none"},
        children=[
            text("سوق اليمن © 2026", "text-xs", MUTED),
            text("دفع آمن • توصيل سريع • دعم 24/7", "text-xs", MUTED),
            text("صنعاء، اليمن", "text-xs", MUTED),
        ],
    )

    phone["children"] = [desktop_bar] + children + [desktop_footer, nav, reset_demo_button()]
    root["children"] = [phone]
    return [root]


def simple_header(title, icon_left="lucide-arrow-right"):
    return div(
        styles={
            "display": "none",
            "alignItems": "center",
            "justifyContent": "space-between",
            "padding": "var(--souq-space-4) var(--souq-space-4)",
            "minHeight": "var(--souq-size-56)",
            "gap": "var(--souq-space-2)",
            "borderBottom": "var(--souq-border-hairline)",
            "boxShadow": "var(--souq-elevation-1)",
        },
        mobile={"display": "flex"},
        children=[
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                children=[
                    icon(icon_left, TEXT, {"fontSize": "var(--souq-icon-22)"}),
                    text(title, "text-lg", TEXT, "var(--souq-weight-bold)"),
                ],
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
                children=[
                    div(
                        styles={
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                            "width": "var(--souq-size-28)",
                            "height": "var(--souq-size-28)",
                        },
                        children=[
                            icon("lucide-user-round", TEXT, {"fontSize": "var(--souq-icon-21)"})
                        ],
                        events=run("click", "router.push('/account')"),
                    ),
                    icon("lucide-shopping-bag", TEXT, {"fontSize": "var(--souq-icon-22)"}),
                ],
            ),
        ],
    )


def write_page(path, tree, script, title, route, tab_title=None):
    page = {
        "studio_app": "marketplace",
        "page_title": title,
        "tab_title": tab_title or title,
        "route": route,
        "published": 1,
        "allow_guest": 0,
        "blocks": json.dumps(tree, separators=(",", ":")),
        "draft_blocks": json.dumps(tree, separators=(",", ":")),
        "resources": [],
        "variables": [],
        "script": 'import "@app/theme.css"\n' + script,
    }
    Path(path).write_text(json.dumps(page, indent=2), encoding="utf-8")
