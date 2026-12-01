from common import *


VENDOR_NAV = [
    ("lucide-layout-dashboard", "الرئيسية", "dashboard", "/vendor/dashboard"),
    ("lucide-package", "المنتجات", "products", "/vendor/products"),
    ("lucide-truck", "الطلبات", "orders", "/vendor/orders"),
    ("lucide-shield-check", "المراجعة", "approval", "/vendor/approval"),
    ("lucide-badge-check", "الهوية", "kyc", "/vendor/kyc"),
]


def vendor_shell(children, active=None):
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
        mobile={"maxWidth": "var(--souq-phone-width)", "padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-21)"},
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
                icon(ic, color, {"fontSize": "var(--souq-icon-21)"}),
                text(label, "text-xs", color, "var(--souq-weight-medium)"),
            ],
            events=run("click", script) if script else None,
        )

    nav = div(
        styles={
            "display": "none",
            "backgroundColor": WHITE,
            "borderTop": "var(--souq-border-hairline)",
            "boxShadow": "var(--souq-elevation-3)",
            "padding": "var(--souq-space-2) var(--souq-space-1)",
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
                ic,
                label,
                BLUE_DARK if active == key else MUTED,
                None if active == key else f"router.push('{route}')",
            )
            for ic, label, key, route in VENDOR_NAV
        ],
    )

    def top_link(label, route):
        return div(
            styles={"padding": "var(--souq-space-2) var(--souq-space-1)"},
            children=[text(label, "text-sm", MUTED, "var(--souq-weight-medium)")],
            events=run("click", f"router.push('{route}')"),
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
                            text("لوحة البائع", "text-base", TEXT, "var(--souq-weight-bold)"),
                            text("SOUQ YEMEN SELLER", "text-2xs", MUTED, "var(--souq-weight-medium)"),
                        ],
                    ),
                ],
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-4)"},
                children=[top_link(label, route) for _, label, _, route in VENDOR_NAV]
                + [top_link("المتجر", "/store")],
            ),
            div(
                styles={
                    "backgroundColor": BLUE_DARK,
                    "borderRadius": "var(--souq-radius-md)",
                    "padding": "var(--souq-space-2) var(--souq-space-4)",
                },
                children=[text("متجر محمد للإلكترونيات", "text-xs", WHITE, "var(--souq-weight-bold)")],
                events=run("click", "router.push('/vendor/dashboard')"),
            ),
        ],
    )
    footer = div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "space-between",
            "marginTop": "var(--souq-space-10)",
            "padding": "var(--souq-space-6) var(--souq-space-0)",
            "borderTop": "var(--souq-border-hairline)",
        },
        mobile={"display": "none"},
        children=[
            text("سوق اليمن © 2026", "text-xs", MUTED),
            text("مركز البائعين • دعم 24/7", "text-xs", MUTED),
        ],
    )
    phone["children"] = [desktop_bar] + children + [footer, nav, reset_demo_button()]
    root["children"] = [phone]
    return [root]


def vendor_header(title):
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
        children=[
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
                            icon("lucide-arrow-right", TEXT, {"fontSize": "var(--souq-icon-22)"})
                        ],
                        events=run("click", "router.back()"),
                    ),
                    text(title, "text-lg", TEXT, "var(--souq-weight-bold)"),
                ],
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
                children=[
                    div(children=[icon("lucide-bell", TEXT, {"fontSize": "var(--souq-icon-21)"})], events=run("click", "router.push('/notifications')")),
                    div(
                        styles={
                            "width": "var(--souq-size-30)",
                            "height": "var(--souq-size-30)",
                            "borderRadius": "var(--souq-radius-pill)",
                            "backgroundColor": BLUE_DARK,
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                        },
                        children=[text("م", "text-xs", WHITE, "var(--souq-weight-bold)")],
                        events=run("click", "router.push('/vendor/dashboard')"),
                    ),
                ],
            ),
        ],
    )


def card(children, margin="var(--souq-space-0) var(--souq-space-4)", padding="var(--souq-space-4)"):
    return div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "gap": "var(--souq-space-3)",
            "backgroundColor": WHITE,
            "border": "var(--souq-border-hairline)",
            "borderRadius": "var(--souq-radius-3xl)",
            "padding": padding,
            "margin": margin,
        },
        children=children,
    )


def page(children, max_width="var(--souq-panel-width)"):
    return div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "gap": "var(--souq-space-4)",
            "width": "100%",
            "maxWidth": max_width,
            "margin": "var(--souq-space-0) auto",
            "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)",
        },
        mobile={"padding": "var(--souq-space-4) var(--souq-space-0) var(--souq-space-7)"},
        children=children,
    )


def wide_button(label, script, theme="blue", outline=False):
    return block(
        "Button",
        props={
            "label": label,
            "variant": "outline" if outline else "solid",
            "theme": theme,
            "size": "md",
        },
        styles={"width": "100%", "minHeight": "var(--souq-size-46)"},
        events=run("click", script),
    )


def chip(label, expr, script):
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "center",
            "height": "var(--souq-size-34)",
            "padding": "var(--souq-space-0) var(--souq-space-3)",
            "borderRadius": "var(--souq-radius-pill)",
            "flexShrink": "0",
            "backgroundColor": "{{ " + expr + " ? 'var(--souq-border-active-color)' : 'var(--souq-surface)' }}",
            "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ " + expr + " ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
        },
        children=[
            text(label, "text-xs", "{{ " + expr + " ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}", "var(--souq-weight-medium)")
        ],
        events=run("click", script),
    )


def chip_row(children):
    return div(
        styles={
            "display": "flex",
            "gap": "var(--souq-space-2)",
            "overflowX": "auto",
            "padding": "var(--souq-space-1) var(--souq-space-4)",
        },
        children=children,
    )


def field(label, variable, placeholder, input_type=None, icon_name=None):
    props = {
        "placeholder": placeholder,
        "modelValue": {"$type": "variable", "name": variable},
    }
    if input_type:
        props["type"] = input_type
    inner = [block("TextInput", props=props, styles={"flex": "1", "width": "100%"})]
    if icon_name:
        inner.insert(0, icon(icon_name, MUTED, {"fontSize": "var(--souq-icon-19)"}))
    return div(
        styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
        children=[
            text(label, "text-sm", TEXT, "var(--souq-weight-bold)"),
            div(
                styles={
                    "display": "flex",
                    "alignItems": "center",
                    "gap": "var(--souq-space-2)",
                    "backgroundColor": "var(--souq-surface-muted)",
                    "borderRadius": "var(--souq-radius-xl)",
                    "padding": "var(--souq-space-0) var(--souq-space-3)",
                    "minHeight": "var(--souq-size-48)",
                },
                children=inner,
            ),
        ],
    )


# ========================================================= Dashboard
vendor_profile = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-3) var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "width": "var(--souq-size-46)",
                "height": "var(--souq-size-46)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": "var(--souq-success-soft-2)",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[text("م", "text-lg", "var(--souq-success)", "var(--souq-weight-bold)")],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        text("متجر محمد للإلكترونيات", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        icon("lucide-badge-check", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                    ],
                ),
                text("تقييم المتجر 4.9 ★ (156) • صنعاء، اليمن", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "alignItems": "center",
            },
            children=[
                text("98.4%", "text-sm", GREEN, "var(--souq-weight-bold)"),
                text("الالتزام", "text-2xs", MUTED),
            ],
        ),
    ],
)

dash_actions = div(
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(4, minmax(0,1fr))",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "justifyContent": "center",
                "gap": "var(--souq-space-2)",
                "minHeight": "var(--souq-size-84)",
                "borderRadius": "var(--souq-radius-2xl)",
                "backgroundColor": tone,
            },
            children=[
                icon(ic, color, {"fontSize": "var(--souq-icon-22)"}),
                text(label, "text-2xs", TEXT, "var(--souq-weight-bold)"),
            ],
            events=run("click", f"router.push('{route}')"),
        )
        for ic, label, tone, color, route in [
            (
                "lucide-plus-circle",
                "إضافة منتج",
                "var(--souq-primary-soft)",
                BLUE_DARK,
                "/vendor/add-product",
            ),
            ("lucide-boxes", "المنتجات", "var(--souq-success-soft)", GREEN, "/vendor/products"),
            ("lucide-truck", "الطلبات", "var(--souq-warning-soft)", ORANGE, "/vendor/orders"),
            ("lucide-wallet", "الأرباح", "var(--souq-accent-purple-soft)", "var(--souq-accent-purple)", "/vendor/earnings"),
        ]
    ],
)

wallet_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": BLUE_DARK,
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("أرباح متاحة للسحب", "text-xs", "var(--souq-primary-soft)"),
                div(
                    styles={
                        "backgroundColor": "var(--souq-success-bright)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "padding": "var(--souq-space-1) var(--souq-space-2)",
                    },
                    children=[text("+14%", "text-2xs", WHITE, "var(--souq-weight-bold)")],
                ),
            ],
        ),
        text("{{ salesLabel }} ر.ي", "text-2xl", WHITE, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "flex",
                "alignItems": "flex-end",
                "gap": "var(--souq-space-2)",
                "height": "var(--souq-size-52)",
                "direction": "ltr",
            },
            children=[
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-24)",
                        "backgroundColor": "var(--souq-primary-light)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-40)",
                        "backgroundColor": "var(--souq-primary-light)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-32)",
                        "backgroundColor": "var(--souq-primary-light)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-50)",
                        "backgroundColor": "var(--souq-primary-light)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-38)",
                        "backgroundColor": "var(--souq-primary-light)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-30)",
                        "backgroundColor": "var(--souq-primary-light)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "justifyContent": "space-between",
                "direction": "ltr",
            },
            children=[
                text("الأحد", "text-2xs", "var(--souq-primary-soft)"),
                text("الاثنين", "text-2xs", "var(--souq-primary-soft)"),
                text("الثلاثاء", "text-2xs", "var(--souq-primary-soft)"),
                text("الأربعاء", "text-2xs", WHITE, "var(--souq-weight-bold)"),
                text("الخميس", "text-2xs", "var(--souq-primary-soft)"),
                text("الجمعة", "text-2xs", "var(--souq-primary-soft)"),
            ],
        ),
    ],
)

fulfillment = div(
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-2)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        icon("lucide-hourglass", ORANGE, {"fontSize": "var(--souq-icon-16)"}),
                        text("الطلبات الواردة", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={"display": "flex", "alignItems": "baseline", "gap": "var(--souq-space-2)"},
                    children=[
                        text("{{ newOrderCount }}", "text-xl", ORANGE, "var(--souq-weight-bold)"),
                        text("بانتظار التنفيذ", "text-2xs", MUTED),
                    ],
                ),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "var(--souq-space-2)",
                        "borderTop": "var(--souq-border-hairline)",
                        "paddingTop": "var(--souq-space-2)",
                    },
                    children=[
                        icon("lucide-package", MUTED, {"fontSize": "var(--souq-icon-15)"}),
                        text("{{ preparingCount }} جاري التجهيز", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-2)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        icon("lucide-circle-check", GREEN, {"fontSize": "var(--souq-icon-16)"}),
                        text("تم التسليم", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={"display": "flex", "alignItems": "baseline", "gap": "var(--souq-space-2)"},
                    children=[
                        text("{{ deliveredCount }}", "text-xl", GREEN, "var(--souq-weight-bold)"),
                        text("طلب مكتمل", "text-2xs", MUTED),
                    ],
                ),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "var(--souq-space-2)",
                        "borderTop": "var(--souq-border-hairline)",
                        "paddingTop": "var(--souq-space-2)",
                    },
                    children=[
                        icon("lucide-star", ORANGE, {"fontSize": "var(--souq-icon-15)"}),
                        text("98% رضا العملاء", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
    ],
)

review_banners = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "gap": "var(--souq-space-3)",
                "backgroundColor": "var(--souq-warning-soft)",
                "borderRadius": "var(--souq-radius-xl)",
                "padding": "var(--souq-space-3) var(--souq-space-3)",
            },
            classes=["souq-alert", "souq-alert--warning"],
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        icon("lucide-shield-alert", ORANGE, {"fontSize": "var(--souq-icon-19)"}),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                text("منتجات بانتظار المراجعة", "text-xs", TEXT, "var(--souq-weight-bold)"),
                                text("{{ approvalBannerText }}", "text-2xs", MUTED),
                            ],
                        ),
                    ],
                ),
                text("مراجعة ←", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
            events=run("click", "router.push('/vendor/approval')"),
        ),
        div(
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
                        icon("lucide-badge-check", BLUE_DARK, {"fontSize": "var(--souq-icon-19)"}),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                text("توثيق الهوية", "text-xs", TEXT, "var(--souq-weight-bold)"),
                                text("{{ kycLabel }}", "text-2xs", MUTED),
                            ],
                        ),
                    ],
                ),
                text("عرض ←", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
            events=run("click", "router.push('/vendor/kyc')"),
        ),
    ],
)

dash_order_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("#{{ dataItem.id }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ dataItem.time }}", "text-2xs", MUTED),
            ],
        ),
        text("{{ dataItem.customer }} • {{ dataItem.city }}", "text-xs", MUTED),
        text("{{ dataItem.product }}", "text-xs", TEXT, "var(--souq-weight-medium)"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "gap": "var(--souq-space-2)",
            },
            children=[
                text("{{ dataItem.totalLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
                div(
                    styles={"display": "flex", "gap": "var(--souq-space-2)"},
                    visibility="{{ dataItem.status === 'new' }}",
                    children=[
                        div(
                            styles={
                                "border": "var(--souq-border-hairline)",
                                "borderRadius": "var(--souq-radius-md)",
                                "padding": "var(--souq-space-2) var(--souq-space-3)",
                            },
                            children=[text("رفض", "text-xs", RED, "var(--souq-weight-bold)")],
                            events=run("click", "rejectOrder(dataItem.id)"),
                        ),
                        div(
                            styles={
                                "backgroundColor": BLUE_DARK,
                                "borderRadius": "var(--souq-radius-md)",
                                "padding": "var(--souq-space-2) var(--souq-space-3)",
                            },
                            children=[text("قبول", "text-xs", WHITE, "var(--souq-weight-bold)")],
                            events=run("click", "acceptOrder(dataItem.id)"),
                        ),
                    ],
                ),
            ],
        ),
    ],
)

dash_orders = block(
    "Repeater",
    props={
        "data": "{{ recentOrders }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد طلبات حالياً",
    },
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    slots={"default": {"slotName": "default", "slotContent": [dash_order_card]}},
)

dash_section_title = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        text("أحدث الطلبات", "text-base", TEXT, "var(--souq-weight-bold)"),
        text("عرض الكل ←", "text-xs", BLUE_DARK, "var(--souq-weight-medium)"),
    ],
    events=run("click", "router.push('/vendor/orders')"),
)

dash_status_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-badge-check", BLUE_DARK, {"fontSize": "var(--souq-icon-20)"}),
                text("حالة التوثيق", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        text("{{ kycLabel }}", "text-xs", MUTED),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "borderTop": "var(--souq-border-hairline)",
                "paddingTop": "var(--souq-space-3)",
            },
            children=[
                text("نقاط المكافآت", "text-xs", MUTED),
                text("{{ points }}", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

dash_intro = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "flexWrap": "wrap",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "margin": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-0)",
    },
    mobile={"margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("نظرة عامة على متجرك", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "تابع الطلبات، الأرباح، وحالة المنتجات والتوثيق من مكان واحد",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": WHITE,
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[
                icon("lucide-bell", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text("{{ newOrderCount }} طلبات جديدة", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

dash_main = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-4)", "flex": "1", "minWidth": "0"},
    children=[
        dash_actions,
        wallet_card,
        fulfillment,
        review_banners,
        dash_section_title,
        div(styles={"margin": "var(--souq-space-0) var(--souq-space-4)"}, children=[dash_orders]),
    ],
)

dash_product_card = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-boxes", BLUE_DARK, {"fontSize": "var(--souq-icon-19)"}),
                text("أداء المنتجات", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                div(
                    styles={
                        "display": "flex",
                        "flexDirection": "column",
                        "alignItems": "center",
                        "gap": "var(--souq-space-1)",
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-xl)",
                        "padding": "var(--souq-space-3)",
                    },
                    children=[
                        text(value, "text-sm", color, "var(--souq-weight-bold)"),
                        text(label, "text-2xs", MUTED),
                    ],
                )
                for value, label, color in [
                    ("{{ activeProductsCount }}", "نشطة", GREEN),
                    ("{{ pendingProductsCount }}", "مراجعة", ORANGE),
                    ("{{ outOfStockCount }}", "نفدت", RED),
                ]
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "borderTop": "var(--souq-border-hairline)",
                "paddingTop": "var(--souq-space-3)",
            },
            children=[
                text("إدارة المنتجات", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
                text("←", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
            events=run("click", "router.push('/vendor/products')"),
        ),
    ]
)

dash_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-320)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[vendor_profile, dash_status_card, dash_product_card],
)
dash_layout = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column-reverse", "padding": "var(--souq-space-4)"},
    children=[dash_main, dash_sidebar],
)

dash_tree = phone_shell(
    [vendor_header("لوحة البائع"), dash_intro, dash_layout], active="dashboard"
)

dash_script = """import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorProducts, vendorOrders, kycStatus, points, setVendorOrderStatus } from "@app/store.js"

export default function setup() {
	const recentOrders = computed(() =>
		vendorOrders.slice(0, 3).map((order) => ({ ...order, totalLabel: formatPrice(order.total) }))
	)
	const pendingApprovalCount = computed(() => vendorProducts.filter((p) => p.status === 'pending_admin').length)
	const newOrderCount = computed(() => vendorOrders.filter((order) => order.status === 'new').length)
	const preparingCount = computed(() => vendorOrders.filter((order) => order.status === 'preparing').length)
	const deliveredCount = computed(() => vendorOrders.filter((order) => order.status === 'delivered').length)
	const salesLabel = computed(() => formatPrice(vendorOrders.filter((o) => o.status !== 'rejected').reduce((sum, order) => sum + Number(order.total || 0), 0)))
	const activeProductsCount = computed(() => vendorProducts.filter((p) => p.status === 'active').length)
	const pendingProductsCount = computed(() => vendorProducts.filter((p) => p.status === 'pending_admin').length)
	const outOfStockCount = computed(() => vendorProducts.filter((p) => Number(p.stock || 0) === 0).length)
	const approvalBannerText = computed(() =>
		pendingApprovalCount.value ? pendingApprovalCount.value + ' منتجات بانتظار موافقة المنصة' : 'لا توجد منتجات بانتظار الموافقة'
	)
	const kycLabel = computed(() => {
		if (kycStatus.value === 'approved') return 'تم توثيق المتجر بنجاح'
		if (kycStatus.value === 'rejected') return 'تم رفض التوثيق - يرجى تحديث المستندات'
		if (kycStatus.value === 'needs_info') return 'تطلب المنصة معلومات إضافية'
		if (kycStatus.value === 'pending_admin') return 'طلب التوثيق قيد مراجعة المنصة'
		return 'لم يتم إرسال طلب التوثيق'
	})
	function acceptOrder(id) { setVendorOrderStatus(id, 'preparing') }
	function rejectOrder(id) { setVendorOrderStatus(id, 'rejected') }
	return {
		recentOrders, pendingApprovalCount, newOrderCount, preparingCount,
		deliveredCount, salesLabel, approvalBannerText, kycLabel, points,
		activeProductsCount, pendingProductsCount, outOfStockCount,
		acceptOrder, rejectOrder,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/vendor_dashboard_page.json",
    dash_tree,
    dash_script,
    "Vendor Dashboard",
    "/vendor/dashboard",
    "لوحة البائع",
)


# ========================================================= Products
prod_stats = div(
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("{{ totalCount }}", "text-xl", BLUE_DARK, "var(--souq-weight-bold)"),
                text("إجمالي المنتجات", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("{{ activeCount }}", "text-xl", GREEN, "var(--souq-weight-bold)"),
                text("منتجات نشطة", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("{{ outCount }}", "text-xl", ORANGE, "var(--souq-weight-bold)"),
                text("نفد المخزون", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("{{ rejectedCount }}", "text-xl", RED, "var(--souq-weight-bold)"),
                text("منتجات مرفوضة", "text-2xs", MUTED),
            ],
        ),
    ],
)

prod_search = div(
    styles={"margin": "var(--souq-space-0) var(--souq-space-4)"},
    children=[
        block(
            "TextInput",
            props={
                "placeholder": "ابحث بالاسم أو SKU أو رقم الباركود...",
                "modelValue": {"$type": "variable", "name": "search"},
            },
            styles={"width": "100%"},
        )
    ],
)

prod_filters = chip_row(
    [
        chip("الكل ({{ totalCount }})", "filter === 'all'", "filter.value = 'all'"),
        chip(
            "نشطة ({{ activeCount }})", "filter === 'active'", "filter.value = 'active'"
        ),
        chip("منخفض المخزون ({{ lowCount }})", "filter === 'low'", "filter.value = 'low'"),
        chip(
            "مرفوضة ({{ rejectedCount }})",
            "filter === 'rejected'",
            "filter.value = 'rejected'",
        ),
    ]
)

prod_add = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": BLUE_DARK,
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-4)",
            },
            children=[
                icon("lucide-plus", WHITE, {"fontSize": "var(--souq-icon-17)"}),
                text("إضافة منتج جديد", "text-xs", WHITE, "var(--souq-weight-bold)"),
            ],
            events=run("click", "router.push('/vendor/add-product')"),
        ),
        text("{{ items.length }} منتج معروض", "text-xs", MUTED),
    ],
)

prod_status_color = "{{ dataItem.status === 'active' ? 'var(--souq-success-soft)' : dataItem.status === 'rejected' ? 'var(--souq-danger-soft)' : dataItem.status === 'draft' ? 'var(--souq-surface-alt)' : 'var(--souq-warning-soft)' }}"
prod_status_text = "{{ dataItem.status === 'active' ? 'var(--souq-success)' : dataItem.status === 'rejected' ? 'var(--souq-danger)' : dataItem.status === 'draft' ? 'var(--souq-ink-subtle)' : 'var(--souq-warning)' }}"
prod_status_label = "{{ dataItem.status === 'active' ? 'نشط' : dataItem.status === 'approved' ? 'جاهز للنشر' : dataItem.status === 'needs_edit' ? 'يحتاج تعديل' : dataItem.status === 'withdrawn' ? 'مسحوب' : dataItem.status === 'rejected' ? 'مرفوض' : dataItem.status === 'draft' ? 'مسودة' : dataItem.status === 'pending_admin' ? 'قيد مراجعة المنصة' : 'قيد المراجعة' }}"

prod_card = div(
    styles={
        "display": "none",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={"display": "flex", "gap": "var(--souq-space-3)", "alignItems": "flex-start"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-58)",
                        "height": "var(--souq-size-58)",
                        "borderRadius": "var(--souq-radius-xl)",
                        "backgroundColor": "{{ dataItem.tone }}",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "flexShrink": "0",
                    },
                    children=[
                        icon("{{ dataItem.icon }}", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-26)"})
                    ],
                ),
                div(
                    styles={
                        "display": "flex",
                        "flexDirection": "column",
                        "gap": "var(--souq-space-1)",
                        "flex": "1",
                    },
                    children=[
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-2)",
                            },
                            children=[
                                text("{{ dataItem.name }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                                div(
                                    styles={
                                        "backgroundColor": prod_status_color,
                                        "borderRadius": "var(--souq-radius-xs)",
                                        "padding": "var(--souq-space-1) var(--souq-space-2)",
                                    },
                                    children=[
                                        text(
                                            prod_status_label,
                                            "text-2xs",
                                            prod_status_text,
                                            "var(--souq-weight-bold)",
                                        )
                                    ],
                                ),
                            ],
                        ),
                        text("SKU: {{ dataItem.sku }}", "text-2xs", MUTED),
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-3)",
                            },
                            children=[
                                text(
                                    "{{ dataItem.priceLabel }} ر.ي",
                                    "text-sm",
                                    BLUE_DARK,
                                    "var(--souq-weight-bold)",
                                ),
                                text(
                                    "المخزون: {{ dataItem.stock }}", "text-2xs", MUTED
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
                "justifyContent": "space-between",
                "borderTop": "var(--souq-border-hairline)",
                "paddingTop": "var(--souq-space-2)",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
                    children=[
                        text("{{ dataItem.views }} مشاهدة", "text-2xs", MUTED),
                        text("{{ dataItem.orders }} طلب", "text-2xs", MUTED),
                    ],
                ),
                div(
                    styles={"display": "flex", "gap": "var(--souq-space-2)"},
                    children=[
                        div(
                            styles={
                                "border": "var(--souq-border-hairline)",
                                "borderRadius": "var(--souq-radius-sm)",
                                "padding": "var(--souq-space-2) var(--souq-space-3)",
                            },
                            children=[text("تحرير", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
                            events=run("click", "router.push('/vendor/add-product?id=' + dataItem.id)"),
                        ),
                        div(
                            visibility="{{ dataItem.status === 'approved' || dataItem.status === 'active' }}",
                            styles={
                                "backgroundColor": "var(--souq-primary-soft)",
                                "borderRadius": "var(--souq-radius-sm)",
                                "padding": "var(--souq-space-2) var(--souq-space-3)",
                            },
                            children=[
                                text(
                                    "{{ dataItem.status === 'active' ? 'إدارة' : 'تفعيل' }}",
                                    "text-xs",
                                    BLUE_DARK,
                                    "var(--souq-weight-bold)",
                                )
                            ],
                            events=run("click", "activate(dataItem.id)"),
                        ),
                    ],
                ),
            ],
        ),
    ],
)

prod_mobile_list = block(
    "Repeater",
    props={
        "data": "{{ items }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد منتجات مطابقة للبحث أو الفلتر",
    },
    styles={"display": "none"},
    mobile={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    slots={"default": {"slotName": "default", "slotContent": [prod_card]}},
)

prod_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
        "borderBottom": "var(--souq-border-hairline)",
    },
    mobile={"display": "none"},
    children=[
        div(
            styles={
                "width": "var(--souq-size-48)",
                "height": "var(--souq-size-48)",
                "borderRadius": "var(--souq-radius-md)",
                "backgroundColor": "{{ dataItem.tone }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": 0,
            },
            children=[icon("{{ dataItem.icon }}", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-22)"})],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "flex": "1"},
            children=[
                text("{{ dataItem.name }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("SKU: {{ dataItem.sku }}", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": prod_status_color,
                "borderRadius": "var(--souq-radius-xs)",
                "padding": "var(--souq-space-1) var(--souq-space-2)",
            },
            children=[text(prod_status_label, "text-2xs", prod_status_text, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"width": "var(--souq-size-110)", "textAlign": "center"},
            children=[text("{{ dataItem.priceLabel }} ر.ي", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"width": "var(--souq-size-90)", "textAlign": "center"},
            children=[text("المخزون: {{ dataItem.stock }}", "text-2xs", MUTED)],
        ),
        div(
            styles={"width": "var(--souq-size-120)", "textAlign": "center"},
            children=[text("{{ dataItem.views }} مشاهدة • {{ dataItem.orders }} طلب", "text-2xs", MUTED)],
        ),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={"border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-sm)", "padding": "var(--souq-space-2) var(--souq-space-3)"},
                    children=[text("تحرير", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "router.push('/vendor/add-product?id=' + dataItem.id)"),
                ),
                div(
                    visibility="{{ dataItem.status === 'approved' || dataItem.status === 'active' }}",
                    styles={"backgroundColor": "var(--souq-primary-soft)", "borderRadius": "var(--souq-radius-sm)", "padding": "var(--souq-space-2) var(--souq-space-3)"},
                    children=[text("تفعيل", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "activate(dataItem.id)"),
                ),
            ],
        ),
    ],
)

prod_table = block(
    "Repeater",
    props={
        "data": "{{ items }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد منتجات مطابقة للبحث أو الفلتر",
    },
    styles={"display": "flex", "flexDirection": "column", "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "backgroundColor": WHITE},
    mobile={"display": "none"},
    slots={"default": {"slotName": "default", "slotContent": [prod_row]}},
)

prod_approval_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": "var(--souq-warning-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
    },
    classes=["souq-alert", "souq-alert--warning"],
    children=[
        icon("lucide-shield-alert", ORANGE, {"fontSize": "var(--souq-icon-22)"}),
        text("{{ approvalBannerText }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("المنتجات المرسلة تظهر في قائمة اعتماد المنصة", "text-2xs", MUTED),
    ],
)

prod_tips = div(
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
        text("نصائح المنتجات", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("• استخدم SKU فريد لكل منتج", "text-xs", MUTED),
        text("• حدّث المخزون بشكل دوري", "text-xs", MUTED),
        text("• المنتجات المعتمدة فقط يمكن تفعيلها", "text-xs", MUTED),
    ],
)

prod_intro = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "flexWrap": "wrap",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "margin": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-0)",
    },
    mobile={"margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("إدارة منتجات المتجر", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "تابع المخزون والأسعار والاعتماد من لوحة واحدة",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": WHITE,
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[
                icon("lucide-shield-alert", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text("{{ pendingApprovalCount }} بانتظار الاعتماد", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "justifyContent": "center", "gap": "var(--souq-space-2)", "flexShrink": 0, "minHeight": "var(--souq-size-44)", "padding": "var(--souq-space-2) var(--souq-space-3)", "borderRadius": "var(--souq-radius-md)", "backgroundColor": "var(--souq-primary)"},
            children=[icon("lucide-plus", "var(--souq-surface)", {"fontSize": "var(--souq-icon-18)"}), text("إضافة منتج", "text-sm", "var(--souq-surface)", "var(--souq-weight-medium)")],
            events=run("click", "router.push('/vendor/add-product')"),
        ),
    ],
)

prod_main = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "flex": "1", "minWidth": "0"},
    children=[prod_search, prod_filters, prod_add, prod_table, prod_mobile_list],
)

prod_performance = div(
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
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-chart-column", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                text("أداء الكتالوج", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                div(
                    styles={
                        "display": "flex",
                        "flexDirection": "column",
                        "alignItems": "center",
                        "gap": "var(--souq-space-1)",
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-xl)",
                        "padding": "var(--souq-space-3)",
                    },
                    children=[
                        text(value, "text-sm", color, "var(--souq-weight-bold)"),
                        text(label, "text-2xs", MUTED),
                    ],
                )
                for value, label, color in [
                    ("{{ totalViews }}", "مشاهدة", BLUE_DARK),
                    ("{{ totalOrders }}", "طلب", GREEN),
                    ("{{ conversionLabel }}", "تحويل", ORANGE),
                ]
            ],
        ),
    ],
)

prod_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-320)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[prod_stats, prod_performance, prod_approval_card, prod_tips],
)
prod_layout = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column-reverse", "padding": "var(--souq-space-4)"},
    children=[prod_main, prod_sidebar],
)

prod_tree = vendor_shell(
    [vendor_header("إدارة المنتجات"), prod_intro, prod_layout], active="products"
)

prod_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorProducts, setVendorProductStatus } from "@app/store.js"

export default function setup() {
	const search = ref("")
	const filter = ref("all")
	const totalCount = computed(() => vendorProducts.length)
	const activeCount = computed(() => vendorProducts.filter((p) => p.status === 'active').length)
	const outCount = computed(() => vendorProducts.filter((p) => Number(p.stock) <= 0).length)
	const rejectedCount = computed(() => vendorProducts.filter((p) => p.status === 'rejected').length)
	const pendingApprovalCount = computed(() => vendorProducts.filter((p) => p.status === 'pending_admin').length)
	const lowCount = computed(() => vendorProducts.filter((p) => Number(p.stock) <= 20).length)
	const totalViews = computed(() => vendorProducts.reduce((sum, p) => sum + Number(p.views || 0), 0).toLocaleString("en-US"))
	const totalOrders = computed(() => vendorProducts.reduce((sum, p) => sum + Number(p.orders || 0), 0))
	const conversionLabel = computed(() => {
		const views = vendorProducts.reduce((sum, p) => sum + Number(p.views || 0), 0)
		const orders = vendorProducts.reduce((sum, p) => sum + Number(p.orders || 0), 0)
		return views ? Math.round((orders / views) * 100) + '%' : '0%'
	})
	const approvalBannerText = computed(() =>
		pendingApprovalCount.value ? pendingApprovalCount.value + ' منتجات بانتظار موافقة المنصة' : 'لا توجد منتجات بانتظار الموافقة'
	)

	const items = computed(() => {
		let list = vendorProducts
		const query = search.value.trim()
		if (query) list = list.filter((p) => p.name.includes(query) || (p.sku || '').includes(query))
		if (filter.value === 'active') list = list.filter((p) => p.status === 'active')
		if (filter.value === 'rejected') list = list.filter((p) => p.status === 'rejected')
		if (filter.value === 'low') list = list.filter((p) => Number(p.stock) <= 20)
		return list.map((p) => ({ ...p, priceLabel: formatPrice(p.price) }))
	})

	function activate(id) {
		const item = vendorProducts.find((entry) => entry.id === id)
		if (item && (item.status === 'approved' || item.status === 'active')) setVendorProductStatus(id, 'active')
	}

	return {
		search, filter, totalCount, activeCount, outCount, rejectedCount,
		lowCount, totalViews, totalOrders, conversionLabel,
		pendingApprovalCount, approvalBannerText, items, activate,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/vendor_products_page.json",
    prod_tree,
    prod_script,
    "Vendor Products",
    "/vendor/products",
    "منتجات المتجر",
)


# ========================================================= Vendor orders
orders_alert = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-danger-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    classes=["souq-alert", "souq-alert--error"],
    visibility="{{ newCount > 0 }}",
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-alarm-clock", RED, {"fontSize": "var(--souq-icon-22)"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("{{ alertText }}", "text-sm", "var(--souq-danger-dark)", "var(--souq-weight-bold)"),
                        text(
                            "يرجى الرد خلال 30 دقيقة لتجنب إلغاء الطلب", "text-2xs", RED
                        ),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "backgroundColor": WHITE,
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[text("عرض الطلبات", "text-xs", RED, "var(--souq-weight-bold)")],
            events=run("click", "filter.value = 'new'"),
        ),
    ],
)

ord_filters = chip_row(
    [
        chip("الكل ({{ allCount }})", "filter === 'all'", "filter.value = 'all'"),
        chip("جديدة ({{ newCount }})", "filter === 'new'", "filter.value = 'new'"),
        chip("قيد التجهيز ({{ preparingCount }})", "filter === 'preparing'", "filter.value = 'preparing'"),
        chip("تم الشحن ({{ shippedCount }})", "filter === 'shipped'", "filter.value = 'shipped'"),
        chip("تم التوصيل ({{ deliveredCount }})", "filter === 'delivered'", "filter.value = 'delivered'"),
    ]
)

ord_status_bg = "{{ dataItem.status === 'new' ? 'var(--souq-primary-soft)' : dataItem.status === 'preparing' ? 'var(--souq-warning-soft)' : dataItem.status === 'shipped' ? 'var(--souq-success-soft)' : 'var(--souq-surface-alt)' }}"
ord_status_fg = "{{ dataItem.status === 'new' ? 'var(--souq-border-active-color)' : dataItem.status === 'preparing' ? 'var(--souq-warning)' : dataItem.status === 'shipped' ? 'var(--souq-success)' : 'var(--souq-ink-subtle)' }}"
ord_status_label = "{{ dataItem.status === 'new' ? 'طلب جديد' : dataItem.status === 'preparing' ? 'قيد التجهيز' : dataItem.status === 'shipped' ? 'تم الشحن' : dataItem.status === 'delivered' ? 'تم التسليم' : 'مرفوض' }}"

ord_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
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
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        text("#{{ dataItem.id }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        div(
                            styles={
                                "backgroundColor": ord_status_bg,
                                "borderRadius": "var(--souq-radius-xs)",
                                "padding": "var(--souq-space-1) var(--souq-space-2)",
                            },
                            children=[
                                text(ord_status_label, "text-2xs", ord_status_fg, "var(--souq-weight-bold)")
                            ],
                        ),
                    ],
                ),
                text("{{ dataItem.time }}", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("{{ dataItem.customer }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                text("{{ dataItem.city }}", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2)",
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
            },
            children=[
                icon("lucide-package", MUTED, {"fontSize": "var(--souq-icon-17)"}),
                div(
                    styles={
                        "display": "flex",
                        "flexDirection": "column",
                        "gap": "var(--souq-space-1)",
                        "flex": "1",
                    },
                    children=[
                        text("{{ dataItem.product }}", "text-xs", TEXT, "var(--souq-weight-medium)"),
                        text("{{ dataItem.phone }}", "text-2xs", MUTED),
                        div(
                            visibility="{{ dataItem.status === 'shipped' }}",
                            children=[
                                text(
                                    "رقم التتبع: {{ dataItem.tracking }}",
                                    "text-2xs",
                                    GREEN,
                                    "var(--souq-weight-bold)",
                                    styles={"direction": "ltr"},
                                )
                            ],
                        ),
                    ],
                ),
                text("{{ dataItem.totalLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={
                        "flex": "1",
                        "border": "var(--souq-border-hairline)",
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                        "textAlign": "center",
                    },
                    children=[text("رفض الطلب", "text-xs", RED, "var(--souq-weight-bold)")],
                    events=run("click", "reject(dataItem.id)"),
                    visibility="{{ dataItem.status === 'new' }}",
                ),
                div(
                    styles={
                        "flex": "1",
                        "backgroundColor": BLUE_DARK,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                        "textAlign": "center",
                    },
                    children=[text("قبول الطلب", "text-xs", WHITE, "var(--souq-weight-bold)")],
                    events=run("click", "accept(dataItem.id)"),
                    visibility="{{ dataItem.status === 'new' }}",
                ),
                div(
                    styles={
                        "width": "100%",
                        "backgroundColor": BLUE_DARK,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                        "textAlign": "center",
                    },
                    children=[text("تجهيز وطباعة الفاتورة", "text-xs", WHITE, "var(--souq-weight-bold)")],
                    events=run("click", "ship(dataItem.id)"),
                    visibility="{{ dataItem.status === 'preparing' }}",
                ),
                div(
                    styles={
                        "width": "100%",
                        "backgroundColor": "var(--souq-success-soft)",
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                        "textAlign": "center",
                    },
                    children=[text("تأكيد التسليم", "text-xs", GREEN, "var(--souq-weight-bold)")],
                    events=run("click", "deliver(dataItem.id)"),
                ),
                div(
                    styles={
                        "width": "100%",
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                        "textAlign": "center",
                    },
                    children=[text("عرض التفاصيل", "text-xs", MUTED, "var(--souq-weight-bold)")],
                    visibility="{{ dataItem.status === 'delivered' || dataItem.status === 'rejected' }}",
                ),
            ],
        ),
    ],
)

ord_list = block(
    "Repeater",
    props={
        "data": "{{ items }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد طلبات في هذا التصنيف",
    },
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
    slots={"default": {"slotName": "default", "slotContent": [ord_card]}},
)

ord_summary_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        text("ملخص الطلبات", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("طلبات جديدة", "text-xs", MUTED), text("{{ newCount }}", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("قيد التجهيز", "text-xs", MUTED), text("{{ preparingCount }}", "text-sm", ORANGE, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("تم الشحن", "text-xs", MUTED), text("{{ shippedCount }}", "text-sm", GREEN, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("تم التسليم", "text-xs", MUTED), text("{{ deliveredCount }}", "text-sm", MUTED, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("مرفوضة", "text-xs", MUTED), text("{{ rejectedCount }}", "text-sm", RED, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("متوسط الطلب", "text-xs", MUTED), text("{{ avgOrderLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")],
        ),
        div(
            styles={
                "display": "flex",
                "justifyContent": "space-between",
                "borderTop": "var(--souq-border-hairline)",
                "paddingTop": "var(--souq-space-3)",
            },
            children=[text("إجمالي المبيعات", "text-xs", MUTED), text("{{ salesLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")],
        ),
    ],
)

ord_tips = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        text("نصائح الاستجابة", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
        text("• ردّ على الطلبات الجديدة خلال 30 دقيقة", "text-xs", MUTED),
        text("• حدّث حالة الطلب بعد تجهيزه", "text-xs", MUTED),
        text("• احتفظ برقم التتبع للشحنات", "text-xs", MUTED),
    ],
)

ord_intro = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "flexWrap": "wrap",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "margin": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-0)",
    },
    mobile={"margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("إدارة طلبات المتجر", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "استقبل الطلبات، حدّث الحالات، وتابع الشحنات من مكان واحد",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": WHITE,
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[
                icon("lucide-bell", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text("{{ newCount }} طلبات تنتظر الرد", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

ord_main = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "flex": "1", "minWidth": "0"},
    children=[orders_alert, ord_filters, div(styles={"margin": "var(--souq-space-0) var(--souq-space-4)"}, children=[ord_list])],
)

ord_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-320)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[ord_summary_card, ord_tips],
)

ord_layout = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "padding": "var(--souq-space-4)"},
    children=[ord_main, ord_sidebar],
)

ord_tree = vendor_shell(
    [vendor_header("إدارة الطلبات"), ord_intro, ord_layout], active="orders"
)

ord_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorOrders, setVendorOrderStatus } from "@app/store.js"

export default function setup() {
	const filter = ref("all")
	const allCount = computed(() => vendorOrders.length)
	const newCount = computed(() => vendorOrders.filter((o) => o.status === 'new').length)
	const preparingCount = computed(() => vendorOrders.filter((o) => o.status === 'preparing').length)
	const shippedCount = computed(() => vendorOrders.filter((o) => o.status === 'shipped').length)
	const deliveredCount = computed(() => vendorOrders.filter((o) => o.status === 'delivered').length)
	const rejectedCount = computed(() => vendorOrders.filter((o) => o.status === 'rejected').length)
	const activeSales = computed(() => vendorOrders.filter((o) => o.status !== 'rejected').reduce((sum, o) => sum + Number(o.total || 0), 0))
	const salesLabel = computed(() => formatPrice(activeSales.value))
	const avgOrderLabel = computed(() => formatPrice(Math.round(activeSales.value / Math.max(vendorOrders.filter((o) => o.status !== 'rejected').length, 1))))
	const alertText = computed(() => newCount.value ? 'لديك ' + newCount.value + ' طلب جديد بحاجة للرد' : 'لا توجد طلبات جديدة بحاجة للرد')
	const items = computed(() => {
		let list = vendorOrders
		if (filter.value !== 'all') list = list.filter((o) => o.status === filter.value)
		return list.map((o) => ({ ...o, totalLabel: formatPrice(o.total) }))
	})
	function accept(id) { setVendorOrderStatus(id, 'preparing') }
	function reject(id) { setVendorOrderStatus(id, 'rejected') }
	function ship(id) { setVendorOrderStatus(id, 'shipped') }
\tfunction deliver(id) { setVendorOrderStatus(id, 'delivered') }
	return {
		filter, allCount, newCount, preparingCount, shippedCount, deliveredCount,
		rejectedCount, salesLabel, avgOrderLabel, alertText,
\t\titems, accept, reject, ship, deliver,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/vendor_orders_page.json",
    ord_tree,
    ord_script,
    "Vendor Orders",
    "/vendor/orders",
    "طلبات المتجر",
)


# ========================================================= Add product
steps = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-1)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-22)",
                        "height": "var(--souq-size-22)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": BLUE_DARK,
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[text("1", "text-2xs", WHITE, "var(--souq-weight-bold)")],
                ),
                text("الأساسية", "text-2xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-22)",
                        "height": "var(--souq-size-22)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": "var(--souq-border)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[text("2", "text-2xs", MUTED, "var(--souq-weight-bold)")],
                ),
                text("السعر والمخزون", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-22)",
                        "height": "var(--souq-size-22)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": "var(--souq-border)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[text("3", "text-2xs", MUTED, "var(--souq-weight-bold)")],
                ),
                text("الوسائط", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-22)",
                        "height": "var(--souq-size-22)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": "var(--souq-border)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[text("4", "text-2xs", MUTED, "var(--souq-weight-bold)")],
                ),
                text("الشحن", "text-2xs", MUTED),
            ],
        ),
    ],
)

add_basic = card(
    [
        text("١. المعلومات الأساسية", "text-sm", TEXT, "var(--souq-weight-bold)"),
        field(
            "اسم المنتج",
            "name",
            "مثال: سامسونج جالاكسي S24 Ultra Titanium",
            None,
            "lucide-language",
        ),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                block(
                    "Select",
                    props={
                        "placeholder": "الفئة الرئيسية",
                        "modelValue": {"$type": "variable", "name": "category"},
                        "options": [
                            {"label": "إلكترونيات", "value": "إلكترونيات"},
                            {"label": "أزياء", "value": "أزياء"},
                            {"label": "عناية وبشرة", "value": "عناية وبشرة"},
                            {"label": "منتجات منزلية", "value": "منتجات منزلية"},
                        ],
                    },
                ),
                block(
                    "Select",
                    props={
                        "placeholder": "الفئة الفرعية",
                        "modelValue": {"$type": "variable", "name": "subcategory"},
                        "options": [
                            {"label": "هواتف ذكية", "value": "هواتف ذكية"},
                            {"label": "سماعات", "value": "سماعات"},
                            {"label": "طاقة شمسية", "value": "طاقة شمسية"},
                            {"label": "أجهزة منزلية", "value": "أجهزة منزلية"},
                        ],
                    },
                ),
            ],
        ),
        field("العلامة التجارية", "brand", "Samsung", None, "lucide-tag"),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                text("وصف المنتج", "text-sm", TEXT, "var(--souq-weight-bold)"),
                block(
                    "Textarea",
                    props={
                        "placeholder": "اشرح مميزات المنتج ومواصفاته...",
                        "modelValue": {"$type": "variable", "name": "description"},
                        "rows": 3,
                    },
                    styles={"width": "100%"},
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "flexWrap": "wrap",
            },
            children=[
                text("كلمات مفتاحية:", "text-2xs", MUTED),
                text(
                    "الأصلي ×",
                    "text-2xs",
                    BLUE_DARK,
                    styles={
                        "backgroundColor": "var(--souq-primary-soft)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "padding": "var(--souq-space-1) var(--souq-space-2)",
                    },
                ),
                text(
                    "ضمان سنة ×",
                    "text-2xs",
                    BLUE_DARK,
                    styles={
                        "backgroundColor": "var(--souq-primary-soft)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "padding": "var(--souq-space-1) var(--souq-space-2)",
                    },
                ),
            ],
        ),
    ]
)

add_pricing = card(
    [
        text("٢. السعر والمخزون", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                field("سعر البيع (ر.ي)", "price", "150000", "number"),
                field("السعر قبل الخصم", "oldPrice", "190000", "number"),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "backgroundColor": "var(--souq-warning-soft)",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            classes=["souq-alert", "souq-alert--warning"],
            children=[
                text("خصم تلقائي", "text-xs", "var(--souq-warning)", "var(--souq-weight-medium)"),
                text("{{ discountLabel }}", "text-sm", "var(--souq-warning)", "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                field("SKU", "sku", "SAM-S24U-512-TI"),
                field("رقم الباركود", "barcode", "8806095321045"),
            ],
        ),
        field("الكمية المتوفرة", "stock", "15", "number"),
    ]
)

photo_tile = div(
    styles={
        "position": "relative",
        "width": "var(--souq-size-56)",
        "height": "var(--souq-size-56)",
        "borderRadius": "var(--souq-radius-md)",
        "backgroundColor": "var(--souq-surface-alt)",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "flexShrink": 0,
    },
    children=[
        icon("lucide-image", MUTED, {"fontSize": "var(--souq-icon-22)"}),
        div(
            styles={
                "position": "absolute",
                "top": "calc(-1 * var(--souq-size-6))",
                "left": "calc(-1 * var(--souq-size-6))",
                "width": "var(--souq-size-20)",
                "height": "var(--souq-size-20)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": "var(--souq-ink)",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[icon("lucide-x", WHITE, {"fontSize": "var(--souq-icon-12)"})],
            events=run("click", "removePhoto(dataItem.id)"),
        ),
    ],
)

add_media = card(
    [
        text("٣. صور المنتج", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "justifyContent": "center",
                "gap": "var(--souq-space-1)",
                "border": "var(--souq-border-dashed)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-6) var(--souq-space-3)",
            },
            events=run("click", "addPhoto()"),
            children=[
                icon("lucide-image-plus", BLUE_DARK, {"fontSize": "var(--souq-icon-30)"}),
                text("اضغط لإضافة صورة", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text(
                    "JPG, PNG أو WEBP • حتى 1080×1080 • 5 صور كحد أقصى",
                    "text-2xs",
                    MUTED,
                ),
                div(
                    styles={
                        "backgroundColor": BLUE_DARK,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2) var(--souq-space-3)",
                    },
                    children=[text("اختيار صور", "text-xs", WHITE, "var(--souq-weight-bold)")],
                ),
            ],
        ),
        block(
            "Repeater",
            props={"data": "{{ photos }}", "dataKey": "id", "emptyStateMessage": ""},
            styles={"display": "flex", "gap": "var(--souq-space-2)"},
            slots={"default": {"slotName": "default", "slotContent": [photo_tile]}},
        ),
    ]
)

add_shipping = card(
    [
        text("٤. الشحن والتغليف", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                field("الوزن (كجم)", "weight", "0.45", "number"),
                field("الأبعاد (سم)", "dimensions", "3 × 9 × 18"),
            ],
        ),
        block(
            "Checkbox",
            props={
                "label": "هذه المادة قابلة للكسر (Fragile) - تحتاج تغليفاً خاصاً",
                "modelValue": {"$type": "variable", "name": "fragile"},
                "size": "sm",
            },
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "flex-start",
                "gap": "var(--souq-space-2)",
                "backgroundColor": "var(--souq-success-soft)",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2)",
            },
            children=[
                icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-17)"}),
                text(
                    "سيتم فحص المنتج تلقائياً قبل النشر للتأكد من مطابقته لمعايير سوق اليمن",
                    "text-2xs",
                    "var(--souq-success)",
                    styles={"lineHeight": "1.6"},
                ),
            ],
        ),
    ]
)

add_error = div(
    styles={
        "display": "flex",
        "backgroundColor": "var(--souq-danger-soft)",
        "borderRadius": "var(--souq-radius-md)",
        "padding": "var(--souq-space-2) var(--souq-space-3)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[text("{{ errorMessage }}", "text-xs", RED, "var(--souq-weight-medium)")],
    visibility="{{ errorMessage }}",
)

add_actions = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    mobile={"display": "none"},
    children=[
        wide_button("إرسال المنتج للمراجعة", "submitProduct()", "green"),
        wide_button("حفظ كمسودة", "saveDraft()", outline=True),
    ],
)

add_submit_bar = div(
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
        "boxShadow": "var(--souq-elevation-3)",
    },
    mobile={"display": "flex"},
    children=[
        text("{{ readyCount }} / 5 مكتمل", "text-xs", MUTED),
        block(
            "Button",
            props={"label": "إرسال للمراجعة", "variant": "solid", "theme": "green", "size": "md"},
            styles={"flex": "1"},
            events=run("click", "submitProduct()"),
        ),
    ],
)

add_checklist = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        text("جاهزية المنتج", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-1)"},
            children=[
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-6)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": "{{ readyCount >= "
                        + str(i)
                        + " ? 'var(--souq-success-bright)' : 'var(--souq-border-inactive-color)' }}",
                    }
                )
                for i in range(1, 6)
            ],
        ),
        text("{{ nameReady ? '✓' : '○' }} اسم المنتج", "text-xs", "{{ nameReady ? 'var(--souq-success)' : 'var(--souq-ink-subtle)' }}"),
        text("{{ priceReady ? '✓' : '○' }} السعر", "text-xs", "{{ priceReady ? 'var(--souq-success)' : 'var(--souq-ink-subtle)' }}"),
        text("{{ skuReady ? '✓' : '○' }} رمز SKU", "text-xs", "{{ skuReady ? 'var(--souq-success)' : 'var(--souq-ink-subtle)' }}"),
        text("{{ stockReady ? '✓' : '○' }} المخزون", "text-xs", "{{ stockReady ? 'var(--souq-success)' : 'var(--souq-ink-subtle)' }}"),
        text("{{ photosReady ? '✓' : '○' }} الصور", "text-xs", "{{ photosReady ? 'var(--souq-success)' : 'var(--souq-ink-subtle)' }}"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "borderTop": "var(--souq-border-hairline)",
                "paddingTop": "var(--souq-space-3)",
            },
            children=[
                text("النتيجة", "text-xs", MUTED),
                text("{{ readyCount }} / 5", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

add_review_note = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-22)"}),
        text("ماذا يحدث بعد الإرسال؟", "text-sm", "var(--souq-success-dark)", "var(--souq-weight-bold)"),
        text("• يراجع المنصة المنتج قبل النشر", "text-xs", "var(--souq-success)"),
        text("• تصلك حالة الاعتماد في لوحة المنتجات", "text-xs", "var(--souq-success)"),
        text("• المنتجات المعتمدة فقط يمكن تفعيلها", "text-xs", "var(--souq-success)"),
    ],
)

add_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-320)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[add_checklist, add_review_note],
)

add_main = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "flex": "1", "minWidth": "0"},
    children=[
        add_error,
        steps,
        add_basic,
        add_pricing,
        add_media,
        add_shipping,
        add_actions,
    ],
)

add_intro = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "flexWrap": "wrap",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "margin": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-0)",
    },
    mobile={"margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("إضافة منتج جديد", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "أكمل البيانات أدناه ثم أرسل المنتج لمراجعة المنصة",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": WHITE,
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[
                icon("lucide-circle-check", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text("{{ readyCount }} / 5 مكتمل", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

add_layout = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "padding": "var(--souq-space-4)"},
    children=[add_main, add_sidebar],
)

add_tree = vendor_shell(
    [vendor_header("إضافة منتج"), add_intro, add_layout, add_submit_bar],
    active="products",
)

add_script = """import { ref, computed } from "vue"
import { addVendorProduct, updateVendorProduct, vendorProducts } from "@app/store.js"

export default function setup({ route, router }) {
	const name = ref("")
	const category = ref("إلكترونيات")
	const subcategory = ref("هواتف ذكية")
	const brand = ref("")
	const description = ref("")
	const price = ref("")
	const oldPrice = ref("")
	const sku = ref("")
	const barcode = ref("")
	const stock = ref("")
	const weight = ref("")
	const dimensions = ref("")
	const fragile = ref(false)
	const photos = ref([
		{ id: 1, label: "صورة 1" },
		{ id: 2, label: "صورة 2" },
	])
	const errorMessage = ref("")
\tconst editId = route.query?.id || route.params?.id || ""
\tconst editing = editId ? vendorProducts.find((item) => item.id === editId) : null
\tif (editing) {
\t\tname.value = editing.name || ""
\t\tcategory.value = editing.category || "إلكترونيات"
\t\tsubcategory.value = editing.subcategory || "هواتف ذكية"
\t\tbrand.value = editing.brand || ""
\t\tdescription.value = editing.description || ""
\t\tprice.value = String(editing.price || "")
\t\toldPrice.value = String(editing.oldPrice || "")
\t\tsku.value = editing.sku || ""
\t\tbarcode.value = editing.barcode || ""
\t\tstock.value = String(editing.stock || "")
\t\tweight.value = editing.weight || ""
\t\tdimensions.value = editing.dimensions || ""
\t\tfragile.value = Boolean(editing.fragile)
\t\tphotos.value = Array.isArray(editing.photos)
\t\t\t? editing.photos.map((label, index) => ({ id: index + 1, label }))
\t\t\t: [{ id: 1, label: "صورة 1" }]
\t}
\tconst isEditing = computed(() => !!editing)

	const discountLabel = computed(() => {
		const p = Number(price.value || 0)
		const o = Number(oldPrice.value || 0)
		if (!p || !o || o <= p) return "لا يوجد خصم"
		return "%" + Math.round(((o - p) / o) * 100) + " خصم"
	})
	const nameReady = computed(() => !!name.value.trim())
	const priceReady = computed(() => Number(price.value || 0) > 0)
	const skuReady = computed(() => !!sku.value.trim())
	const stockReady = computed(() => Number(stock.value || 0) > 0)
	const photosReady = computed(() => photos.value.length > 0)
	const readyCount = computed(() => [
		nameReady.value, priceReady.value, skuReady.value, stockReady.value, photosReady.value,
	].filter(Boolean).length)

	function addPhoto() {
		if (photos.value.length >= 5) return
		photos.value.push({ id: Date.now(), label: "صورة جديدة" })
	}
	function removePhoto(id) {
		const index = photos.value.findIndex((photo) => photo.id === id)
		if (index >= 0) photos.value.splice(index, 1)
	}

	function collect(status) {
		return {
			name: name.value.trim() || "منتج جديد",
			category: category.value,
			subcategory: subcategory.value,
			brand: brand.value,
			description: description.value,
			price: Number(price.value || 0),
			oldPrice: Number(oldPrice.value || 0),
			sku: sku.value || "SKU-" + String(Date.now()).slice(-6),
			barcode: barcode.value,
			stock: Number(stock.value || 0),
			weight: weight.value,
			dimensions: dimensions.value,
			fragile: fragile.value,
			photos: photos.value.map((photo) => photo.label),
			status: status,
		}
	}

\tfunction persistProduct(status) {
\t\tconst data = collect(status)
\t\tif (editing) {
\t\t\tupdateVendorProduct(editing.id, data)
\t\t} else {
\t\t\taddVendorProduct(data)
\t\t}
\t\trouter.push("/vendor/products")
\t}
	function submitProduct() {
		errorMessage.value = ""
		if (!name.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم المنتج"
			return
		}
		if (Number(price.value || 0) <= 0) {
			errorMessage.value = "يرجى إدخال سعر صحيح"
			return
		}
		if (!sku.value.trim()) {
			errorMessage.value = "يرجى إدخال رمز SKU"
			return
		}
		if (Number(stock.value || 0) <= 0) {
			errorMessage.value = "يرجى إدخال كمية متوفرة صحيحة"
			return
		}
		if (!photos.value.length) {
			errorMessage.value = "يرجى إضافة صورة واحدة على الأقل"
			return
		}
\t\tpersistProduct("pending_admin")
	}

	function saveDraft() {
\t\tpersistProduct("draft")
	}

	return {
		name, category, subcategory, brand, description, price, oldPrice, sku,
		barcode, stock, weight, dimensions, fragile, photos, errorMessage, discountLabel,
		nameReady, priceReady, skuReady, stockReady, photosReady, readyCount,
\t\taddPhoto, removePhoto, submitProduct, saveDraft, isEditing, editId,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/vendor_add_page.json",
    add_tree,
    add_script,
    "Vendor Add Product",
    "/vendor/add-product",
    "إضافة منتج",
)


# ========================================================= Product approval
approval_stats = div(
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("{{ pendingCount }}", "text-xl", ORANGE, "var(--souq-weight-bold)"),
                text("بانتظار المراجعة", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("{{ approvedCount }}", "text-xl", GREEN, "var(--souq-weight-bold)"),
                text("تمت الموافقة", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("{{ rejectedCount }}", "text-xl", RED, "var(--souq-weight-bold)"),
                text("مرفوضة", "text-2xs", MUTED),
            ],
        ),
    ],
)

approval_filters = chip_row(
    [
        chip("الكل ({{ allCount }})", "filter === 'all'", "filter.value = 'all'"),
        chip("إلكترونيات ({{ electronicsCount }})", "filter === 'electronics'", "filter.value = 'electronics'"),
        chip("أزياء ({{ fashionCount }})", "filter === 'fashion'", "filter.value = 'fashion'"),
        chip("تمت المراجعة", "filter === 'done'", "filter.value = 'done'"),
    ]
)

approval_current = card(
    [
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "gap": "var(--souq-space-2)",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        icon("lucide-shield-check", BLUE_DARK, {"fontSize": "var(--souq-icon-20)"}),
                        text("مراجعة المنتج", "text-sm", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
                    children=[
                        icon("lucide-clock", ORANGE, {"fontSize": "var(--souq-icon-15)"}),
                        text("مدة المراجعة 6 دقائق", "text-2xs", ORANGE, "var(--souq-weight-bold)"),
                    ],
                ),
            ],
        ),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-3)", "alignItems": "flex-start"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-62)",
                        "height": "var(--souq-size-62)",
                        "borderRadius": "var(--souq-radius-xl)",
                        "backgroundColor": "{{ activeItem.tone }}",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "flexShrink": "0",
                    },
                    children=[
                        icon("{{ activeItem.icon }}", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-28)"})
                    ],
                ),
                div(
                    styles={
                        "display": "flex",
                        "flexDirection": "column",
                        "gap": "var(--souq-space-1)",
                        "flex": "1",
                    },
                    children=[
                        text("{{ activeItem.name }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                icon("lucide-store", MUTED, {"fontSize": "var(--souq-icon-13)"}),
                                text("{{ activeItem.vendor }}", "text-2xs", MUTED),
                            ],
                        ),
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                text("SKU: {{ activeItem.sku }}", "text-2xs", MUTED),
                                text(
                                    "{{ activeItem.priceLabel }} ر.ي",
                                    "text-xs",
                                    BLUE_DARK,
                                    "var(--souq-weight-bold)",
                                ),
                            ],
                        ),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                div(
                    styles={
                        "backgroundColor": "var(--souq-surface-muted)",
                        "borderRadius": "var(--souq-radius-md)",
                        "height": "var(--souq-size-60)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[icon("lucide-image", MUTED, {"fontSize": "var(--souq-icon-22)"})],
                )
                for _ in range(4)
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                block(
                    "Checkbox",
                    props={
                        "label": "المواصفات المذكورة مطابقة للمنتج",
                        "modelValue": {"$type": "variable", "name": "checkSpecs"},
                        "size": "sm",
                    },
                ),
                block(
                    "Checkbox",
                    props={
                        "label": "الصور واضحة وغير مقلدة",
                        "modelValue": {"$type": "variable", "name": "checkImages"},
                        "size": "sm",
                    },
                ),
                block(
                    "Checkbox",
                    props={
                        "label": "رقم IMEI / المسلسل غير مستخدم",
                        "modelValue": {"$type": "variable", "name": "checkSerial"},
                        "size": "sm",
                    },
                ),
                block(
                    "Checkbox",
                    props={
                        "label": "السعر معقول ولا يخالف التسعير المحلي",
                        "modelValue": {"$type": "variable", "name": "checkPrice"},
                        "size": "sm",
                    },
                ),
            ],
        ),
        div(
            styles={
                "backgroundColor": "var(--souq-primary-soft)",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-3)",
            },
            classes=["souq-badge", "souq-badge--info"],
            children=[text("{{ statusLabel }}", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
        ),
        div(
            visibility="{{ canWithdraw }}",
            children=[
                wide_button("سحب التقديم من المراجعة", "withdraw()", "red"),
            ],
        ),
    ]
)

approval_empty = div(
    styles={
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-6) var(--souq-space-4)",
        "textAlign": "center",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        icon("lucide-circle-check", GREEN, {"fontSize": "var(--souq-icon-40)"}),
        text("تمت مراجعة كل المنتجات", "text-sm", "var(--souq-success)", "var(--souq-weight-bold)"),
    ],
    visibility="{{ !activeItem }}",
)

queue_card = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-xl)",
        "padding": "var(--souq-space-3)",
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
                "flexShrink": "0",
            },
            children=[icon("{{ dataItem.icon }}", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-20)"})],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                text("{{ dataItem.name }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                text(
                    "{{ dataItem.vendor }} • {{ dataItem.priceLabel }} ر.ي",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        div(
            styles={
                "backgroundColor": "{{ dataItem.statusBg }}",
                "borderRadius": "var(--souq-radius-sm)",
                "padding": "var(--souq-space-2) var(--souq-space-2)",
            },
            children=[
                text("{{ dataItem.statusLabel }}", "text-xs", "{{ dataItem.statusColor }}", "var(--souq-weight-bold)")
            ],
            events=run("click", "selectItem(dataItem.id)"),
        ),
    ],
)

queue_head = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
    },
    children=[
        text("قائمة التقديمات", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("{{ queue.length }} منتج", "text-2xs", MUTED),
    ],
)

approval_intro = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "flexWrap": "wrap",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "margin": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-0)",
    },
    mobile={"margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("متابعة اعتماد المنتجات", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "تابع طلبات المراجعة وقرارات المنصة لمنتجات متجرك",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": WHITE,
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[
                icon("lucide-hourglass", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text("{{ reviewPosition }} • {{ pendingCount }} قيد المراجعة", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

approval_main = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "flex": "1", "minWidth": "0"},
    children=[
        div(visibility="{{ !!activeItem }}", children=[approval_current]),
        approval_empty,
    ],
)

approval_help = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": "var(--souq-warning-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
    },
    classes=["souq-alert", "souq-alert--warning"],
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-info", ORANGE, {"fontSize": "var(--souq-icon-18)"}),
                text("نصائح المراجعة", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        text("• تأكد من مطابقة الصور للمواصفات", "text-xs", MUTED),
        text("• لا تسحب المنتج قبل ظهور قرار المنصة", "text-xs", MUTED),
        text("• المنتجات المعتمدة تظهر تلقائياً في المتجر", "text-xs", MUTED),
    ],
)

approval_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-340)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[
        approval_stats,
        approval_filters,
        approval_help,
        queue_head,
        block(
            "Repeater",
            props={
                "data": "{{ queue }}",
                "dataKey": "id",
                "emptyStateMessage": "لا توجد منتجات في قائمة الانتظار",
            },
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            slots={"default": {"slotName": "default", "slotContent": [queue_card]}},
        ),
    ],
)

approval_layout = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column-reverse", "padding": "var(--souq-space-4)"},
    children=[approval_main, approval_sidebar],
)

approval_tree = vendor_shell(
    [vendor_header("مراجعة المنتجات"), approval_intro, approval_layout],
    active="approval",
)

approval_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { approvalQueue, withdrawVendorProduct } from "@app/store.js"

export default function setup() {
	const filter = ref("all")
	const current = ref(0)
	const checkSpecs = ref(true)
	const checkImages = ref(true)
	const checkSerial = ref(true)
	const checkPrice = ref(true)
	const note = ref("")
	const statusMap = {
		pending: ["قيد مراجعة المنصة", "var(--souq-primary-soft)", "var(--souq-primary)"],
		approved: ["موافقة المنصة", "var(--souq-success-soft)", "var(--souq-success)"],
		rejected: ["مرفوض", "var(--souq-danger-soft)", "var(--souq-danger)"],
		needs_edit: ["يحتاج تعديل", "var(--souq-warning-soft)", "var(--souq-warning)"],
	}
	const allCount = computed(() => approvalQueue.length)
	const pendingCount = computed(() => approvalQueue.filter((item) => item.status === 'pending').length)
	const approvedCount = computed(() => approvalQueue.filter((item) => item.status === 'approved').length)
	const rejectedCount = computed(() => approvalQueue.filter((item) => item.status === 'rejected' || item.status === 'needs_edit').length)
	const electronicsCount = computed(() => approvalQueue.filter((item) => item.category === 'electronics').length)
	const fashionCount = computed(() => approvalQueue.filter((item) => item.category === 'fashion').length)

	const queue = computed(() =>
		approvalQueue
			.filter((item) => (filter.value === 'done' ? item.status !== 'pending' : filter.value === 'all' ? true : item.category === filter.value))
			.map((item) => {
				const status = statusMap[item.status] || statusMap.pending
				return {
					...item,
					priceLabel: formatPrice(item.price),
					statusLabel: status[0],
					statusBg: status[1],
					statusColor: status[2],
				}
			})
	)
	const activeItem = computed(() => queue.value[Math.min(current.value, queue.value.length - 1)] || null)
	const canWithdraw = computed(() => activeItem.value && activeItem.value.status === 'pending')
	const statusLabel = computed(() => {
		const status = activeItem.value?.status
		if (status === 'approved') return 'تمت موافقة المنصة - المنتج جاهز للنشر'
		if (status === 'rejected') return 'تم رفض المنتج من المنصة'
		if (status === 'needs_edit') return 'تطلب المنصة تعديل المنتج'
		return 'قيد مراجعة المنصة'
	})
	const reviewPosition = computed(() => {
		if (!activeItem.value || !queue.value.length) return 'لا توجد منتجات للمراجعة'
		const index = queue.value.findIndex((item) => item.id === activeItem.value.id) + 1
		return 'منتج ' + index + ' من ' + queue.value.length
	})

	function withdraw() {
		if (!activeItem.value) return
		withdrawVendorProduct(activeItem.value.id)
		current.value = 0
	}
	function selectItem(id) {
		const index = queue.value.findIndex((item) => item.id === id)
		if (index >= 0) current.value = index
	}

	return {
		filter, current, checkSpecs, checkImages, checkSerial, checkPrice, note,
		allCount, pendingCount, approvedCount, rejectedCount, electronicsCount, fashionCount,
		queue, activeItem, canWithdraw, statusLabel, reviewPosition, withdraw, selectItem,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/vendor_approval_page.json",
    approval_tree,
    approval_script,
    "Product Approval",
    "/vendor/approval",
    "مراجعة المنتجات",
)


# ========================================================= KYC verification
kyc_status_badge = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "var(--souq-space-3)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
        "backgroundColor": "{{ kycStatus === 'approved' ? 'var(--souq-success-soft)' : kycStatus === 'rejected' ? 'var(--souq-danger-soft)' : 'var(--souq-warning-soft)' }}",
        "borderRadius": "var(--souq-radius-xl)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
    },
    classes=["souq-badge"],
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon(
                    "lucide-badge-check",
                    "{{ kycStatus === 'approved' ? 'var(--souq-success)' : kycStatus === 'rejected' ? 'var(--souq-danger)' : 'var(--souq-warning)' }}",
                    {"fontSize": "var(--souq-icon-20)"},
                ),
                text(
                    "{{ kycLabel }}",
                    "text-sm",
                    "{{ kycStatus === 'approved' ? 'var(--souq-success)' : kycStatus === 'rejected' ? 'var(--souq-danger)' : 'var(--souq-warning)' }}",
                    "var(--souq-weight-bold)",
                ),
            ],
        ),
        div(
            styles={"padding": "var(--souq-space-0)"},
            children=[text("قيد المراجعة", "text-2xs", MUTED)],
            visibility="{{ kycStatus === 'pending_admin' || kycStatus === 'pending' }}",
        ),
    ],
)

kyc_stats = div(
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("{{ notesCount }}", "text-lg", ORANGE, "var(--souq-weight-bold)"),
                text("مطابقة البيانات", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("14", "text-lg", BLUE_DARK, "var(--souq-weight-bold)"),
                text("مستند مرفق", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("3", "text-lg", ORANGE, "var(--souq-weight-bold)"),
                text("ملاحظات", "text-2xs", MUTED),
            ],
        ),
    ],
)

kyc_store_card = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
            children=[
                icon("lucide-store", BLUE_DARK, {"fontSize": "var(--souq-icon-22)"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("متجر محمد للإلكترونيات", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-2)",
                            },
                            children=[
                                div(
                                    styles={
                                        "backgroundColor": "var(--souq-warning-soft)",
                                        "borderRadius": "var(--souq-radius-pill)",
                                        "padding": "var(--souq-space-1) var(--souq-space-2)",
                                    },
                                    children=[
                                        text("جديد", "text-2xs", "var(--souq-warning)", "var(--souq-weight-bold)")
                                    ],
                                ),
                                text("تأسس 4 أكتوبر 2025", "text-2xs", MUTED),
                            ],
                        ),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-2)",
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                div(
                    styles={"display": "flex", "justifyContent": "space-between"},
                    children=[
                        text("اسم المالك", "text-xs", MUTED),
                        text("علي حسن بدر", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={"display": "flex", "justifyContent": "space-between"},
                    children=[
                        text("رقم الهاتف", "text-xs", MUTED),
                        text(
                            "+967 772 345 678",
                            "text-xs",
                            TEXT,
                            "var(--souq-weight-bold)",
                            styles={"direction": "ltr"},
                        ),
                    ],
                ),
                div(
                    styles={"display": "flex", "justifyContent": "space-between"},
                    children=[
                        text("المحافظة / المديرية", "text-xs", MUTED),
                        text("حضرموت / المكلا", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={"display": "flex", "justifyContent": "space-between"},
                    children=[
                        text("رقم السجل التجاري", "text-xs", MUTED),
                        text(
                            "4421/2023",
                            "text-xs",
                            TEXT,
                            "var(--souq-weight-bold)",
                            styles={"direction": "ltr"},
                        ),
                    ],
                ),
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                text("بيانات المالك في السجل التجاري", "text-sm", TEXT, "var(--souq-weight-bold)"),
                div(
                    styles={
                        "backgroundColor": WHITE,
                        "border": "var(--souq-border-hairline)",
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[text("علي حسن بدر • 1234567890", "text-xs", TEXT, "var(--souq-weight-medium)")],
                ),
                div(
                    styles={
                        "backgroundColor": WHITE,
                        "border": "var(--souq-border-hairline)",
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[
                        text("رخصة الكهرباء (Qeb) • 0772345678", "text-xs", TEXT, "var(--souq-weight-medium)")
                    ],
                ),
            ],
        ),
    ]
)

kyc_docs = card(
    [
        text("الوثائق والمستندات ({{ docsCount }})", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        div(
                            styles={
                                "height": "var(--souq-size-96)",
                                "borderRadius": "var(--souq-radius-md)",
                                "backgroundColor": "var(--souq-surface-alt)",
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                            },
                            children=[
                                icon("lucide-id-card", MUTED, {"fontSize": "var(--souq-icon-30)"})
                            ],
                        ),
                        text("الهوية الوطنية (الوجه الخلفي)", "text-2xs", TEXT, "var(--souq-weight-medium)"),
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                icon(
                                    "lucide-circle-check", GREEN, {"fontSize": "var(--souq-icon-13)"}
                                ),
                                text("سارية حتى 2028", "text-2xs", GREEN),
                            ],
                        ),
                    ],
                ),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        div(
                            styles={
                                "height": "var(--souq-size-96)",
                                "borderRadius": "var(--souq-radius-md)",
                                "backgroundColor": "var(--souq-surface-alt)",
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                            },
                            children=[
                                icon("lucide-id-card", MUTED, {"fontSize": "var(--souq-icon-30)"})
                            ],
                        ),
                        text("الهوية الوطنية (الوجه الأمامي)", "text-2xs", TEXT, "var(--souq-weight-medium)"),
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                icon(
                                    "lucide-shield-check",
                                    BLUE_DARK,
                                    {"fontSize": "var(--souq-icon-13)"},
                                ),
                                text("موثق 100%", "text-2xs", BLUE_DARK),
                            ],
                        ),
                    ],
                ),
            ],
        ),
    ]
)

kyc_checks = card(
    [
        text("قائمة التحقق الإلزامية", "text-sm", TEXT, "var(--souq-weight-bold)"),
        block(
            "Checkbox",
            props={
                "label": "تحقق من الأم الربيعي خلال آخر 6 أشهر",
                "modelValue": {"$type": "variable", "name": "c1"},
                "size": "sm",
            },
        ),
        block(
            "Checkbox",
            props={
                "label": "صور واضحة للواجهة والسجل التجاري",
                "modelValue": {"$type": "variable", "name": "c2"},
                "size": "sm",
            },
        ),
        block(
            "Checkbox",
            props={
                "label": "خلو من العلامات والمنتجات المحظورة",
                "modelValue": {"$type": "variable", "name": "c3"},
                "size": "sm",
            },
        ),
        block(
            "Checkbox",
            props={
                "label": "مطابقة للمحفظة ووزارة الصناعة والتجارة",
                "modelValue": {"$type": "variable", "name": "c4"},
                "size": "sm",
            },
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("ملاحظات المراجع", "text-xs", TEXT, "var(--souq-weight-bold)"),
                block(
                    "Textarea",
                    props={
                        "placeholder": "أدخل ملاحظاتك حول المستندات...",
                        "modelValue": {"$type": "variable", "name": "kycNote"},
                        "rows": 2,
                    },
                    styles={"width": "100%"},
                ),
            ],
        ),
        div(
            visibility="{{ canSubmitKyc }}",
            mobile={"display": "none"},
            children=[
                wide_button("إرسال طلب التوثيق للمنصة", "submitKyc()", "green"),
            ],
        ),
        text("{{ kycStatusMessage }}", "text-xs", MUTED, styles={"textAlign": "center"}),
    ]
)

violation_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-lg)",
        "padding": "var(--souq-space-2)",
    },
    children=[
        icon("lucide-file-warning", ORANGE, {"fontSize": "var(--souq-icon-18)"}),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                text("{{ dataItem.title }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                text("{{ dataItem.detail }}", "text-2xs", MUTED),
            ],
        ),
        text("مراجعة ←", "text-2xs", BLUE_DARK, "var(--souq-weight-bold)"),
    ],
)

violations = block(
    "Repeater",
    props={
        "data": "{{ violations }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد بلاغات",
    },
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    slots={"default": {"slotName": "default", "slotContent": [violation_row]}},
)

kyc_submit_bar = div(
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
                text("{{ docsCount }} / 4", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text("مستندات مكتملة", "text-2xs", MUTED),
            ],
        ),
        block(
            "Button",
            props={"label": "إرسال الطلب", "variant": "solid", "theme": "green", "size": "md"},
            styles={"flex": "1"},
            events=run("click", "submitKyc()"),
        ),
    ],
    visibility="{{ canSubmitKyc }}",
)

violations_head = div(
    styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"},
    children=[
        text("البلاغات في الانتظار", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("{{ violations.length }} بلاغ", "text-2xs", MUTED),
    ],
)

kyc_guide = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        icon("lucide-shield-check", BLUE_DARK, {"fontSize": "var(--souq-icon-22)"}),
        text("كيف تسرّع التوثيق؟", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
        text("• تأكد من مطابقة الاسم في السجل والهوية", "text-xs", MUTED),
        text("• ارفع صوراً واضحة وغير مقتطعة", "text-xs", MUTED),
        text("• حدّث بيانات البنك قبل الإرسال", "text-xs", MUTED),
    ],
)

kyc_main = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "flex": "1", "minWidth": "0"},
    children=[kyc_status_badge, kyc_store_card, kyc_docs, kyc_checks],
)

kyc_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-320)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[
        kyc_stats,
        violations_head,
        block(
            "Repeater",
            props={"data": "{{ violations }}", "dataKey": "id", "emptyStateMessage": "لا توجد بلاغات"},
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            slots={"default": {"slotName": "default", "slotContent": [violation_row]}},
        ),
        kyc_guide,
    ],
)

kyc_layout = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column-reverse", "padding": "var(--souq-space-4)"},
    children=[kyc_main, kyc_sidebar],
)

kyc_tree = vendor_shell(
    [vendor_header("توثيق الهوية"), kyc_layout, kyc_submit_bar],
    active="kyc",
)

kyc_script = """import { computed, ref } from "vue"
import { kycStatus, submitVendorKyc } from "@app/store.js"

export default function setup() {
	const c1 = ref(true)
	const c2 = ref(true)
	const c3 = ref(true)
	const c4 = ref(true)
	const kycNote = ref("")
	const kycLabel = computed(() => {
		if (kycStatus.value === 'approved') return 'تم توثيق المتجر رسمياً'
		if (kycStatus.value === 'rejected') return 'تم رفض طلب التوثيق'
		if (kycStatus.value === 'needs_info') return 'تطلب المنصة معلومات إضافية'
		if (kycStatus.value === 'pending_admin') return 'طلب التوثيق قيد مراجعة المنصة'
		return 'لم يتم إرسال طلب التوثيق'
	})
	const kycStatusMessage = computed(() => {
		if (kycStatus.value === 'pending_admin') return 'سيصلك القرار بعد مراجعة المنصة للمستندات'
		if (kycStatus.value === 'approved') return 'تم توثيق المتجر ولا يلزم إرسال طلب جديد'
		if (kycStatus.value === 'needs_info') return 'أضف المعلومات المطلوبة ثم أعد إرسال الطلب'
		if (kycStatus.value === 'rejected') return 'حدث المستندات ثم أعد إرسال الطلب'
		return 'أكمل المستندات ثم أرسل الطلب للمنصة'
	})
	const docsCount = computed(() => [c1.value, c2.value, c3.value, c4.value].filter(Boolean).length)
	const notesCount = computed(() => violations.length)
	const canSubmitKyc = computed(() => kycStatus.value !== 'pending_admin' && kycStatus.value !== 'approved')
	const violations = [
		{ id: 1, title: 'بلاغ تاجر: بيع منتجات مقلدة', detail: 'تمت المراجعة • تم إغلاق البلاغ' },
		{ id: 2, title: 'شكوى مشتري: تأخر في التوصيل', detail: 'بانتظار رد البائع • 3 أيام' },
	]

	function submitKyc() {
		submitVendorKyc({
			store: 'متجر محمد للإلكترونيات',
			owner: 'أحمد محمد الكبسي',
			phone: '+967 771 234 567',
			city: 'صنعاء',
			license: '4421/م/2023',
			bank: 'بنك الكريمي الإسلامي',
			docs: docsCount.value,
			note: kycNote.value,
		})
	}

	return {
		c1, c2, c3, c4, kycNote, kycStatus, kycLabel, kycStatusMessage,
		docsCount, notesCount, canSubmitKyc, violations, submitKyc,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/vendor_kyc_page.json",
    kyc_tree,
    kyc_script,
    "KYC Review",
    "/vendor/kyc",
    "توثيق الهوية",
)


# ========================================================= Vendor earnings
earnings_kpis = div(
    styles={"display": "grid", "gridTemplateColumns": "repeat(3, minmax(0,1fr))", "gap": "var(--souq-space-3)"},
    mobile={"gridTemplateColumns": "repeat(2, minmax(0,1fr))"},
    children=[
        card([text("{{ balanceLabel }}", "text-lg", BLUE_DARK, "var(--souq-weight-bold)"), text("الرصيد المتاح", "text-2xs", MUTED)], margin="var(--souq-space-0)", padding="var(--souq-space-3)"),
        card([text("{{ pendingLabel }}", "text-lg", ORANGE, "var(--souq-weight-bold)"), text("بانتظار التسوية", "text-2xs", MUTED)], margin="var(--souq-space-0)", padding="var(--souq-space-3)"),
        card([text("{{ paidLabel }}", "text-lg", GREEN, "var(--souq-weight-bold)"), text("مدفوعات مكتملة", "text-2xs", MUTED)], margin="var(--souq-space-0)", padding="var(--souq-space-3)"),
    ],
)

payout_row = div(
    styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between", "gap": "var(--souq-space-3)", "padding": "var(--souq-space-3) var(--souq-space-0)", "borderBottom": "var(--souq-border-hairline)"},
    children=[
        div(styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"}, children=[
            text("{{ dataItem.id }}", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
            text("{{ dataItem.date }}", "text-2xs", MUTED),
        ]),
        div(styles={"display": "flex", "flexDirection": "column", "alignItems": "flex-end", "gap": "var(--souq-space-1)"}, children=[
            text("{{ dataItem.amountLabel }}", "text-sm", GREEN, "var(--souq-weight-bold)"),
            div(classes=["souq-badge", "souq-badge--info"], children=[text("{{ dataItem.statusLabel }}", "text-2xs", MUTED, "var(--souq-weight-bold)")]),
        ]),
    ],
)

payout_list = block(
    "Repeater",
    props={"data": "{{ payouts }}", "dataKey": "id", "emptyStateMessage": "لا توجد تسويات بعد"},
    styles={"display": "flex", "flexDirection": "column"},
    slots={"default": {"slotName": "default", "slotContent": [payout_row]}},
)

settlement_rows = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    children=[
        div(styles={"display": "flex", "justifyContent": "space-between"}, children=[text("إجمالي المبيعات", "text-sm", MUTED), text("588,000 ر.ي", "text-sm", TEXT, "var(--souq-weight-medium)")]),
        div(styles={"display": "flex", "justifyContent": "space-between"}, children=[text("عمولة المنصة (8%)", "text-sm", MUTED), text("- 47,040 ر.ي", "text-sm", RED, "var(--souq-weight-medium)")]),
        div(styles={"display": "flex", "justifyContent": "space-between"}, children=[text("الشحن والضرائب", "text-sm", MUTED), text("- 12,500 ر.ي", "text-sm", RED, "var(--souq-weight-medium)")]),
        div(styles={"display": "flex", "justifyContent": "space-between", "borderTop": "var(--souq-border-hairline)", "paddingTop": "var(--souq-space-2)"}, children=[text("صافي التسوية", "text-sm", TEXT, "var(--souq-weight-bold)"), text("528,460 ر.ي", "text-sm", GREEN, "var(--souq-weight-bold)")]),
    ],
)

earnings_tree = vendor_shell(
    [
        vendor_header("الأرباح والتسويات"),
        page([
            earnings_kpis,
            card([text("سجل التسويات", "text-base", TEXT, "var(--souq-weight-bold)"), payout_list]),
            card([text("تفصيل التسوية", "text-base", TEXT, "var(--souq-weight-bold)"), settlement_rows]),
        ]),
    ],
    active="dashboard",
)

earnings_script = """import { formatPrice } from "@app/data.js"

export default function setup() {
\tconst balanceLabel = formatPrice(128400) + " ر.ي"
\tconst pendingLabel = formatPrice(42700) + " ر.ي"
\tconst paidLabel = formatPrice(946000) + " ر.ي"
\tconst payouts = [
\t\t{ id: "PO-2024-118", date: "12 يناير 2024", amount: 528460, status: "مكتملة" },
\t\t{ id: "PO-2024-104", date: "5 يناير 2024", amount: 312800, status: "مكتملة" },
\t\t{ id: "PO-2024-092", date: "28 ديسمبر 2023", amount: 104740, status: "قيد المعالجة" },
\t].map((item) => ({ ...item, amountLabel: formatPrice(item.amount) + " ر.ي", statusLabel: item.status }))
\treturn { balanceLabel, pendingLabel, paidLabel, payouts }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/vendor_earnings_page.json",
    earnings_tree,
    earnings_script,
    "Vendor Earnings",
    "/vendor/earnings",
    "الأرباح والتسويات",
)
print("vendor suite pages json written")
