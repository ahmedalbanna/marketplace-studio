from common import *


ADMIN_NAV = [
    ("lucide-layout-dashboard", "الرئيسية", "dashboard", "/admin/dashboard"),
    ("lucide-gavel", "النزاعات", "disputes", "/admin/disputes"),
    ("lucide-badge-check", "التوثيق", "kyc", "/admin/kyc"),
    ("lucide-package-check", "الاعتماد", "approval", "/admin/approval"),
    ("lucide-wallet", "التسويات", "payouts", "/admin/payouts"),
    ("lucide-undo-2", "المرتجعات", "returns", "/admin/returns"),
]


def admin_shell(children, active=None):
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
            for ic, label, key, route in ADMIN_NAV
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
                    icon("lucide-shield-check", BLUE_DARK, {"fontSize": "var(--souq-icon-24)"}),
                    div(
                        styles={
                            "display": "flex",
                            "flexDirection": "column",
                            "gap": "var(--souq-space-1)",
                        },
                        children=[
                            text("لوحة الإدارة العامة", "text-base", TEXT, "var(--souq-weight-bold)"),
                            text("SOUQ YEMEN ADMIN", "text-2xs", MUTED, "var(--souq-weight-medium)"),
                        ],
                    ),
                ],
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-4)"},
                children=[top_link(label, route) for _, label, _, route in ADMIN_NAV]
                + [
                    top_link("المتجر", "/store"),
                    top_link("البائع", "/vendor/dashboard"),
                ],
            ),
            div(
                styles={
                    "backgroundColor": BLUE_DARK,
                    "borderRadius": "var(--souq-radius-md)",
                    "padding": "var(--souq-space-2) var(--souq-space-4)",
                },
                children=[text("المدير العام", "text-xs", WHITE, "var(--souq-weight-bold)")],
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
            text("سوق اليمن © 2026 • وحدة الإدارة والرقابة", "text-xs", MUTED),
            text("support@souqyemen.ye • v3.4.1", "text-xs", MUTED),
        ],
    )
    phone["children"] = [desktop_bar] + children + [footer, nav, reset_demo_button()]
    root["children"] = [phone]
    return [root]


def admin_header(title):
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
                        children=[text("ع", "text-xs", WHITE, "var(--souq-weight-bold)")],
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


def section_title(title, action=None, script=None):
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "space-between",
            "margin": "var(--souq-space-0) var(--souq-space-4)",
        },
        children=[
            text(title, "text-base", TEXT, "var(--souq-weight-bold)"),
            text(action or "", "text-xs", BLUE_DARK, "var(--souq-weight-medium)"),
        ],
        events=run("click", script) if script else None,
    )


def check_row(label, detail):
    return div(
        styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-2)"},
        children=[
            icon("lucide-circle-check", GREEN, {"fontSize": "var(--souq-icon-16)"}),
            div(
                styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                children=[
                    text(label, "text-xs", TEXT, "var(--souq-weight-bold)"),
                    text(detail, "text-2xs", MUTED),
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
        "padding": "var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("لوحة المراقبة العامة", "text-lg", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "متابعة الطلبات والتوثيق والاعتماد من مكان واحد",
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
                icon("lucide-circle-check", GREEN, {"fontSize": "var(--souq-icon-15)"}),
                text("{{ pendingTotal }} إجراء بانتظارك", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

# =================================================================== Admin dashboard
dash_stats = div(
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
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "space-between",
                    },
                    children=[
                        icon("lucide-users", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                        text("+12%", "text-2xs", GREEN, "var(--souq-weight-bold)"),
                    ],
                ),
                text("5,000", "text-xl", TEXT, "var(--souq-weight-bold)"),
                text("إجمالي المستخدمين", "text-2xs", MUTED),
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
            events=run("click", "router.push('/admin/kyc')"),
            children=[
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "space-between",
                    },
                    children=[
                        icon("lucide-store", ORANGE, {"fontSize": "var(--souq-icon-18)"}),
                        text("عاجل", "text-2xs", RED, "var(--souq-weight-bold)"),
                    ],
                ),
                text("{{ kycCount }}", "text-xl", TEXT, "var(--souq-weight-bold)"),
                text("متاجر بانتظار التوثيق", "text-2xs", MUTED),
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
            events=run("click", "router.push('/admin/approval')"),
            children=[
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "space-between",
                    },
                    children=[
                        icon("lucide-package", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                        text("فحص", "text-2xs", BLUE_DARK, "var(--souq-weight-bold)"),
                    ],
                ),
                text("{{ productCount }}", "text-xl", TEXT, "var(--souq-weight-bold)"),
                text("منتجات بانتظار الاعتماد", "text-2xs", MUTED),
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
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "space-between",
                    },
                    children=[
                        icon("lucide-truck", GREEN, {"fontSize": "var(--souq-icon-18)"}),
                        text("98%", "text-2xs", GREEN, "var(--souq-weight-bold)"),
                    ],
                ),
                text("{{ shipmentsCount }}", "text-xl", TEXT, "var(--souq-weight-bold)"),
                text("شحنات قيد المعالجة", "text-2xs", MUTED),
            ],
        ),
    ],
)

queue_card = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-list-checks", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                text("مركز الإجراءات", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "var(--souq-space-2)",
                        "backgroundColor": tone,
                        "borderRadius": "var(--souq-radius-lg)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[
                        icon(ic, color, {"fontSize": "var(--souq-icon-17)"}),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "var(--souq-space-1)",
                                "flex": "1",
                            },
                            children=[
                                text(label, "text-xs", TEXT, "var(--souq-weight-bold)"),
                                text(detail, "text-2xs", MUTED),
                            ],
                        ),
                        text(count, "text-sm", color, "var(--souq-weight-bold)"),
                    ],
                    events=run("click", script),
                )
                for ic, color, tone, label, detail, count, script in [
                    (
                        "lucide-badge-check",
                        RED,
                        "var(--souq-danger-soft)",
                        "توثيق المتاجر",
                        "مطابقة المستندات",
                        "{{ kycCount }}",
                        "router.push('/admin/kyc')",
                    ),
                    (
                        "lucide-package-check",
                        ORANGE,
                        "var(--souq-warning-soft)",
                        "اعتماد المنتجات",
                        "مراجعة السعر والصور",
                        "{{ productCount }}",
                        "router.push('/admin/approval')",
                    ),
                    (
                        "lucide-gavel",
                        BLUE_DARK,
                        "var(--souq-primary-soft)",
                        "غرفة التحكيم",
                        "بت النزاعات المفتوحة",
                        "{{ disputeCount }}",
                        "router.push('/admin/disputes')",
                    ),
                ]
            ],
        ),
    ]
)

alert_rows = [
    (
        "lucide-badge-check",
        "ملفات KYC للمتاجر",
        "{{ kycCount }} طلبات توثيق بانتظار المطابقة",
        "فحص المستندات",
        "عاجل",
        RED,
        "var(--souq-danger-soft)",
        "router.push('/admin/kyc')",
    ),
    (
        "lucide-package",
        "منتجات جديدة",
        "{{ productCount }} منتجات بانتظار مراجعة التسعير",
        "اعتماد العرض",
        "فحص",
        ORANGE,
        "var(--souq-warning-soft)",
        "router.push('/admin/approval')",
    ),
    (
        "lucide-wallet",
        "طلبات تحويل أرباح",
        "2 طلبات تسوية بنك الكريمي والنجم",
        "تأكيد التسوية",
        "مالية",
        BLUE_DARK,
        "var(--souq-primary-soft)",
        "router.push('/admin/payouts')",
    ),
    (
        "lucide-gavel",
        "نزاع مفتوح",
        "{{ disputeCount }} نزاع بحاجة لغرفة التحكيم",
        "فتح التحكيم",
        "تحكيم",
        RED,
        "var(--souq-danger-soft)",
                        "router.push('/admin/disputes')",
    ),
]

alert_card = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-triangle-alert", RED, {"fontSize": "var(--souq-icon-19)"}),
                text("التنبيهات المستعجلة والرقابة التشغيلية", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "var(--souq-space-2)",
                        "backgroundColor": tone,
                        "borderRadius": "var(--souq-radius-xl)",
                        "padding": "var(--souq-space-3)",
                    },
                    children=[
                        icon(ic, color, {"fontSize": "var(--souq-icon-20)"}),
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
                                        text(title, "text-xs", TEXT, "var(--souq-weight-bold)"),
                                        text(
                                            tag,
                                            "text-2xs",
                                            color,
                                            "var(--souq-weight-bold)",
                                            styles={
                                                "backgroundColor": WHITE,
                                                "borderRadius": "var(--souq-radius-pill)",
                                                "padding": "var(--souq-space-1) var(--souq-space-2)",
                                            },
                                        ),
                                    ],
                                ),
                                text(detail, "text-2xs", MUTED),
                            ],
                        ),
                        text(action, "text-2xs", color, "var(--souq-weight-bold)"),
                    ],
                    events=run("click", script),
                )
                for ic, title, detail, action, tag, color, tone, script in alert_rows
            ],
        ),
    ]
)

revenue_card = card(
    [
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("مؤشرات الإيرادات والمبيعات", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("2026", "text-2xs", MUTED),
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
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-xl)",
                        "padding": "var(--souq-space-3)",
                    },
                    children=[
                        text("إجمالي التداول (GMV)", "text-2xs", MUTED),
                        text("{{ gmvLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-xl)",
                        "padding": "var(--souq-space-3)",
                    },
                    children=[
                        text("صافي عمولة المنصة", "text-2xs", MUTED),
                        text("{{ commissionLabel }} ر.ي", "text-sm", GREEN, "var(--souq-weight-bold)"),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "flex-end",
                "gap": "var(--souq-space-2)",
                "height": "var(--souq-size-86)",
                "direction": "ltr",
                "borderBottom": "var(--souq-border-hairline)",
                "paddingBottom": "var(--souq-space-1)",
            },
            children=[
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-22)",
                        "backgroundColor": "var(--souq-primary-soft)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-34)",
                        "backgroundColor": "var(--souq-primary-light)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-28)",
                        "backgroundColor": "var(--souq-primary-light)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-52)",
                        "backgroundColor": "var(--souq-primary-mid)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-44)",
                        "backgroundColor": "var(--souq-primary)",
                        "borderRadius": "var(--souq-radius-top)",
                    }
                ),
                div(
                    styles={
                        "flex": "1",
                        "height": "var(--souq-size-74)",
                        "backgroundColor": BLUE_DARK,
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
                text(month, "text-2xs", MUTED)
                for month in ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو"]
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-3)",
                "flexWrap": "wrap",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
                    children=[
                        div(
                            styles={
                                "width": "var(--souq-size-8)",
                                "height": "var(--souq-size-8)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "backgroundColor": BLUE_DARK,
                            }
                        ),
                        text("تجارة إلكترونية 49%", "text-2xs", MUTED),
                    ],
                ),
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
                    children=[
                        div(
                            styles={
                                "width": "var(--souq-size-8)",
                                "height": "var(--souq-size-8)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "backgroundColor": GREEN,
                            }
                        ),
                        text("حوالات 32%", "text-2xs", MUTED),
                    ],
                ),
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
                    children=[
                        div(
                            styles={
                                "width": "var(--souq-size-8)",
                                "height": "var(--souq-size-8)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "backgroundColor": ORANGE,
                            }
                        ),
                        text("دفع عند الاستلام 19%", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
    ]
)

vendors_card = card(
    [
        text("أفضل المتاجر أداءً", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "var(--souq-space-2)",
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-lg)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[
                        text(str(i), "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "var(--souq-space-1)",
                                "flex": "1",
                            },
                            children=[
                                text(name, "text-xs", TEXT, "var(--souq-weight-bold)"),
                                text(
                                    city
                                    + " • "
                                    + orders
                                    + " طلب منجز • تقييم "
                                    + rating,
                                    "text-2xs",
                                    MUTED,
                                ),
                            ],
                        ),
                        text(sales, "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
                    ],
                )
                for i, name, city, orders, rating, sales in [
                    (1, "متجر محمد للإلكترونيات", "صنعاء", "482", "4.9", "15.4M ر.ي"),
                    (2, "متجر علي ومشاركوه للتجارة", "عدن", "360", "4.8", "12.1M ر.ي"),
                    (3, "متجر بن خولاني الأصيل", "صعدة", "295", "5.0", "8.4M ر.ي"),
                ]
            ],
        ),
    ]
)

activity_card = card(
    [
        text("سجل العمليات الأخيرة", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "flex-start",
                        "gap": "var(--souq-space-2)",
                    },
                    children=[
                        div(
                            styles={
                                "width": "var(--souq-size-30)",
                                "height": "var(--souq-size-30)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "backgroundColor": tone,
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                                "flexShrink": "0",
                            },
                            children=[icon(ic, color, {"fontSize": "var(--souq-icon-16)"})],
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
                                        "justifyContent": "space-between",
                                    },
                                    children=[
                                        text(title, "text-xs", TEXT, "var(--souq-weight-bold)"),
                                        text(when, "text-2xs", MUTED),
                                    ],
                                ),
                                text(detail, "text-2xs", MUTED),
                                text(action, "text-2xs", BLUE_DARK, "var(--souq-weight-bold)"),
                            ],
                        ),
                    ],
                )
                for ic, color, tone, title, when, detail, action in [
                    (
                        "lucide-store",
                        BLUE_DARK,
                        "var(--souq-primary-soft)",
                        "متجر جديد انضم للمنصة",
                        "منذ 8 د",
                        "متجر علي للإلكترونيات • بانتظار التحقق من السجل التجاري",
                        "مراجعة الملف ←",
                    ),
                    (
                        "lucide-smartphone",
                        ORANGE,
                        "var(--souq-warning-soft)",
                        "منتج جديد بانتظار الفحص",
                        "منذ 24 د",
                        "iPhone 15 Pro Max 256GB • 1,250,000 ر.ي",
                        "مطابقة السعر ←",
                    ),
                    (
                        "lucide-circle-check",
                        GREEN,
                        "var(--souq-success-soft)",
                        "طلب تسليم مكتمل",
                        "منذ ساعة",
                        "الطلب #ORD-001 بقيمة 302,500 ر.ي تم تأكيده بالكود",
                        "تحرير الضمان ←",
                    ),
                    (
                        "lucide-wallet",
                        BLUE_DARK,
                        "var(--souq-primary-soft)",
                        "دفعة مستحقة معتمدة",
                        "منذ ساعتين",
                        "تسوية #PAY-001 عبر بنك الكريمي • حوالة 8943210",
                        "عرض الحوالة ←",
                    ),
                ]
            ],
        ),
    ]
)

dash_grid = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-4)",
    },
    mobile={"flexDirection": "column"},
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-4)",
                "flex": "2",
                "minWidth": "0",
            },
            mobile={"order": "2"},
            children=[
                alert_card,
                revenue_card,
                section_title("النشاط الأخير", "كل الحركات (1,420) ←"),
                activity_card,
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-4)",
                "flex": "1",
                "minWidth": "var(--souq-size-270)",
            },
            mobile={"order": "1"},
            children=[
                dash_stats,
                queue_card,
                section_title(
                    "أداء المتاجر", "عرض الكل ←", "router.push('/admin/kyc')"
                ),
                vendors_card,
            ],
        ),
    ],
)

admin_dash_tree = admin_shell(
    [
        admin_header("لوحة الإدارة"),
        page(
            [dash_intro, dash_grid],
            "var(--souq-container)",
        ),
    ],
    active="dashboard",
)

admin_dash_script = """import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { orders, vendorOrders, adminKycQueue, adminApprovalQueue, disputes } from "@app/store.js"

export default function setup() {
	const kycCount = computed(() => adminKycQueue.filter((x) => x.status === 'pending').length)
	const productCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'pending').length)
	const disputeCount = computed(() => disputes.filter((x) => x.status === 'open').length)
	const shipmentsCount = computed(() => vendorOrders.filter((x) => x.status === 'new' || x.status === 'preparing').length)
	const gmv = computed(() => [...vendorOrders, ...orders].reduce((sum, x) => sum + Number(x.total || 0), 0))
	const gmvLabel = computed(() => formatPrice(gmv.value))
	const commissionLabel = computed(() => formatPrice(Math.round(gmv.value * 0.1)))
	const pendingTotal = computed(() => kycCount.value + productCount.value + disputeCount.value)
	return {
		kycCount, productCount, disputeCount, shipmentsCount,
		gmvLabel, commissionLabel, pendingTotal,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/admin_dashboard_page.json",
    admin_dash_tree,
    admin_dash_script,
    "Admin Dashboard",
    "/admin/dashboard",
    "لوحة الإدارة",
)


# =================================================================== Dispute form
dispute_intro = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        icon("lucide-shield-check", BLUE_DARK, {"fontSize": "var(--souq-icon-24)"}),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("فتح نزاع وطلب تحكيم", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "ملك الطلب محجوز لدى المنصة حتى تسوية النزاع بشكل نهائي",
                    "text-2xs",
                    TEXT,
                    styles={"lineHeight": "1.6"},
                ),
                div(
                    styles={
                        "backgroundColor": "var(--souq-warning-soft)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "padding": "var(--souq-space-1) var(--souq-space-2)",
                        "alignSelf": "flex-start",
                    },
                    classes=["souq-badge", "souq-badge--warning"],
                    children=[text("ضمان حماية المشتري", "text-2xs", "var(--souq-warning)", "var(--souq-weight-bold)")],
                ),
            ],
        ),
    ],
)

dispute_order = card(
    [
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("رقم الطلب", "text-2xs", MUTED),
                text("{{ disputeOrder.id }}", "text-xs", TEXT, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-3)",
                "borderTop": "var(--souq-border-hairline)",
                "paddingTop": "var(--souq-space-3)",
            },
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-54)",
                        "height": "var(--souq-size-54)",
                        "borderRadius": "var(--souq-radius-lg)",
                        "backgroundColor": "{{ disputeOrder.tone }}",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "flexShrink": "0",
                    },
                    children=[
                        icon("{{ disputeOrder.icon }}", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-26)"})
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
                        text("{{ disputeOrder.product }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                        div(
                            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
                            children=[
                                icon("lucide-store", MUTED, {"fontSize": "var(--souq-icon-13)"}),
                                text("{{ disputeOrder.vendor }}", "text-2xs", MUTED),
                            ],
                        ),
                        text("{{ disputeOrder.date }} • صنعاء", "text-2xs", MUTED),
                    ],
                ),
                text("{{ disputeOrder.amountLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
    margin="var(--souq-space-0)",
)

dispute_reason = card(
    [
        text("سبب النزاع *", "text-sm", TEXT, "var(--souq-weight-bold)"),
        block(
            "Select",
            props={
                "placeholder": "اختر سبب النزاع",
                "modelValue": {"$type": "variable", "name": "reason"},
                "options": [
                    {
                        "label": "المنتج تالف أو مكسور (Product Damaged)",
                        "value": "Product Damaged",
                    },
                    {
                        "label": "المنتج مختلف عن الوصف (Not As Described)",
                        "value": "Not As Described",
                    },
                    {
                        "label": "تأخر في التوصيل (Delayed Delivery)",
                        "value": "Delayed Delivery",
                    },
                    {
                        "label": "منتج مقلد أو غير أصلي (Counterfeit)",
                        "value": "Counterfeit",
                    },
                    {"label": "لم أستلم الطلب (Not Received)", "value": "Not Received"},
                ],
            },
            styles={"width": "100%"},
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-triangle-alert", ORANGE, {"fontSize": "var(--souq-icon-16)"}),
                text("يرجى تحديد السبب بدقة لتسريع قرار التحكيم", "text-2xs", MUTED),
            ],
        ),
    ]
)

dispute_detail = card(
    [
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("تفاصيل المشكلة والشكوى *", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ charCount }} / 250 حرف", "text-2xs", MUTED),
            ],
        ),
        block(
            "Textarea",
            props={
                "placeholder": "اشرح ما حدث بالتفصيل...",
                "modelValue": {"$type": "variable", "name": "detail"},
                "rows": 5,
            },
            styles={"width": "100%"},
        ),
        text("ساعدنا التحكيم في الوصول لقرار عادل خلال 24 ساعة", "text-2xs", MUTED),
    ]
)

dispute_evidence = card(
    [
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("الصور والأدلة *", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ evidenceCount }} / 5 صور", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)", "flexWrap": "wrap"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-62)",
                        "height": "var(--souq-size-62)",
                        "borderRadius": "var(--souq-radius-lg)",
                        "backgroundColor": "{{ evidence.includes("
                        + str(i)
                        + ") ? 'var(--souq-primary-soft)' : 'var(--souq-surface-muted)' }}",
                        "border": "var(--souq-border-width-2) var(--souq-border-pattern-solid) {{ evidence.includes("
                        + str(i)
                        + ") ? 'var(--souq-border-active-color)' : 'transparent' }}",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "position": "relative",
                    },
                    children=[
                        icon(
                            ic,
                            "{{ evidence.includes("
                            + str(i)
                            + ") ? 'var(--souq-primary-strong)' : 'var(--souq-ink-subtle)' }}",
                            {"fontSize": "var(--souq-icon-22)"},
                        ),
                        div(
                            visibility="{{ evidence.includes("
                            + str(i)
                            + ") }}",
                            styles={
                                "position": "absolute",
                                "top": "calc(-1 * var(--souq-size-5))",
                                "left": "calc(-1 * var(--souq-size-5))",
                                "width": "var(--souq-size-18)",
                                "height": "var(--souq-size-18)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "backgroundColor": "var(--souq-primary)",
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                            },
                            children=[icon("lucide-check", WHITE, {"fontSize": "var(--souq-icon-12)"})],
                        ),
                    ],
                    events=run("click", f"toggleEvidence({i})"),
                )
                for i, ic in enumerate(
                    [
                        "lucide-image-plus",
                        "lucide-package",
                        "lucide-smartphone",
                        "lucide-receipt-text",
                        "lucide-shield-check",
                    ]
                )
            ],
        ),
        text(
            "اضغط على صورة لإضافتها كدليل • JPG, PNG أو WEBP حتى 5MB",
            "text-2xs",
            MUTED,
        ),
    ]
)


def resolution_card(title, desc, value, badge=None):
    selected = "resolution === '" + value + "'"
    label_children = [text(title, "text-xs", TEXT, "var(--souq-weight-bold)")]
    if badge:
        label_children.append(
            div(
                styles={
                    "backgroundColor": "var(--souq-warning-soft)",
                    "borderRadius": "var(--souq-radius-pill)",
                    "padding": "var(--souq-space-1) var(--souq-space-2)",
                },
                children=[text(badge, "text-2xs", "var(--souq-warning)", "var(--souq-weight-bold)")],
            )
        )
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "gap": "var(--souq-space-2)",
            "backgroundColor": "{{ " + selected + " ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
            "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ " + selected + " ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
            "borderRadius": "var(--souq-radius-xl)",
            "padding": "var(--souq-space-3)",
        },
        children=[
            div(
                styles={
                    "width": "var(--souq-size-18)",
                    "height": "var(--souq-size-18)",
                    "borderRadius": "var(--souq-radius-pill)",
                    "border": "var(--souq-border-width-2) var(--souq-border-pattern-solid) {{ "
                    + selected
                    + " ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-soft-color)' }}",
                    "backgroundColor": "{{ " + selected + " ? 'var(--souq-border-active-color)' : 'var(--souq-surface)' }}",
                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "flexShrink": "0",
                },
                children=[
                    div(
                        styles={
                            "width": "var(--souq-size-6)",
                            "height": "var(--souq-size-6)",
                            "borderRadius": "var(--souq-radius-pill)",
                            "backgroundColor": WHITE,
                            "visibility": "{{ "
                            + selected
                            + " ? 'visible' : 'hidden' }}",
                        }
                    )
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
                        children=label_children,
                    ),
                    text(desc, "text-2xs", MUTED),
                ],
            ),
        ],
        events=run("click", f"resolution.value = '{value}'"),
    )


dispute_resolution = card(
    [
        text("الحل المطلوب من التحكيم *", "text-sm", TEXT, "var(--souq-weight-bold)"),
        resolution_card(
            "استرداد كامل المبلغ",
            "إرجاع {{ disputeOrder.amountLabel }} ر.ي إلى محفظتك بعد إثبات الضرر",
            "refund",
            "الأكثر طلباً",
        ),
        resolution_card(
            "استبدال المنتج", "استبدال المنتج بآخر سليم بعد استلام الحالي", "replace"
        ),
        resolution_card(
            "استرداد جزئي", "استرداد جزء من المبلغ مع الاحتفاظ بالمنتج", "partial"
        ),
    ]
)

dispute_actions = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    mobile={"display": "none"},
    children=[
        wide_button("إرسال طلب النزاع للتحكيم", "submitDispute()", "blue"),
        wide_button("إلغاء والعودة لطلباتي", "router.push('/orders')", outline=True),
        text(
            "بإرسال الطلب فإنك توافق على شروط التحكيم في سوق اليمن",
            "text-2xs",
            MUTED,
            styles={"textAlign": "center"},
        ),
    ],
)

dispute_error = div(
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

dispute_submit_bar = div(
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
                text("خلال 24 ساعة", "text-xs", GREEN, "var(--souq-weight-bold)"),
                text("مراجعة التحكيم", "text-2xs", MUTED),
            ],
        ),
        block(
            "Button",
            props={"label": "إرسال النزاع", "variant": "solid", "theme": "blue", "size": "md"},
            styles={"flex": "1"},
            events=run("click", "submitDispute()"),
        ),
    ],
)

dispute_timeline = card(
    [
        text("خطوات التحكيم", "text-base", TEXT, "var(--souq-weight-bold)"),
        text("1 • استلام الطلب ومراجعة الأدلة", "text-xs", MUTED),
        text("2 • إشعار المتجر بالشكوى", "text-xs", MUTED),
        text("3 • إصدار قرار التحكيم", "text-xs", MUTED),
        text("4 • تنفيذ القرار وإغلاق النزاع", "text-xs", MUTED),
    ],
    margin="var(--souq-space-0) var(--souq-space-4)",
)
dispute_policy = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-scale", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                text("قواعد التحكيم", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-clock", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text(
                    "يصدر القرار خلال 24 ساعة من اكتمال الأدلة",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-image", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text(
                    "مطلوب دليل صوري واحد على الأقل لبدء المراجعة",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-15)"}),
                text(
                    "مبلغ الطلب محجوز حتى تنفيذ القرار نهائياً",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
    ],
    margin="var(--souq-space-0) var(--souq-space-4)",
)

dispute_sidebar = div(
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
        dispute_order,
        dispute_timeline,
        div(mobile={"display": "none"}, children=[dispute_policy]),
    ],
)

dispute_form_column = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "flex": "1",
        "minWidth": "0",
    },
    children=[
        dispute_error,
        dispute_reason,
        dispute_detail,
        dispute_evidence,
        dispute_resolution,
        dispute_actions,
    ],
)

dispute_layout = div(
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
    mobile={"flexDirection": "column-reverse", "gap": "var(--souq-space-0)"},
    children=[dispute_form_column, dispute_sidebar],
)

dispute_form_tree = phone_shell(
    [simple_header("نزاع جديد"), dispute_intro, dispute_layout, dispute_submit_bar],
    active=None,
)

dispute_form_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { orders, addDispute } from "@app/store.js"

export default function setup({ router }) {
	const reason = ref("Product Damaged")
	const detail = ref("")
	const resolution = ref("refund")
	const evidence = ref([])
	const errorMessage = ref("")
	const charCount = computed(() => detail.value.length)
	const evidenceCount = computed(() => evidence.value.length)
	const disputeOrder = computed(() => {
		const latest = orders[0]
		if (latest) {
			return {
				id: latest.id,
				product: latest.items?.[0]?.name || "منتج الطلب",
				vendor: latest.items?.[0]?.vendor || "متجر اليمن",
				date: latest.date,
				amount: latest.total,
				amountLabel: formatPrice(latest.total),
				icon: latest.items?.[0]?.icon || "lucide-package",
				tone: latest.items?.[0]?.tone || "var(--souq-primary-soft)",
			}
		}
		return {
			id: "ORD-2024-0001",
			product: "سامسونج جالاكسي S24 Ultra 256GB",
			vendor: "متجر محمد للإلكترونيات",
			date: "14 أكتوبر 2024",
			amount: 302500,
			amountLabel: formatPrice(302500),
			icon: "lucide-smartphone",
			tone: "var(--souq-primary-soft)",
		}
	})

	function toggleEvidence(index) {
		if (evidence.value.includes(index)) {
			evidence.value = evidence.value.filter((i) => i !== index)
		} else if (evidence.value.length < 5) {
			evidence.value = [...evidence.value, index]
		}
	}

	function submitDispute() {
		errorMessage.value = ""
		if (detail.value.trim().length < 10) {
			errorMessage.value = "يرجى كتابة تفاصيل المشكلة بوضوح (10 أحرف على الأقل)"
			return
		}
		if (detail.value.trim().length > 250) {
			errorMessage.value = "يجب ألا تتجاوز التفاصيل 250 حرفاً"
			return
		}
		if (!evidence.value.length) {
			errorMessage.value = "يرجى إرفاق دليل صوري واحد على الأقل"
			return
		}
		const labels = { refund: "استرداد كامل المبلغ", replace: "استبدال المنتج", partial: "استرداد جزئي" }
		const order = disputeOrder.value
		const created = addDispute({
			order: order.id,
			product: order.product,
			buyer: "أحمد محمد الكبسي",
			vendor: order.vendor,
			amount: order.amount,
			city: "صنعاء",
			reason: reason.value,
			detail: detail.value.trim(),
			resolution: resolution.value,
			resolutionLabel: labels[resolution.value] || "استرداد كامل المبلغ",
			evidence: evidence.value.slice(),
			tracking: "TRK-889021",
		})
\t\trouter.push("/disputes/" + created.id)
	}

	return {
		reason, detail, resolution, evidence, errorMessage,
		charCount, evidenceCount, disputeOrder, toggleEvidence, submitDispute,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/dispute_form_page.json",
    dispute_form_tree,
    dispute_form_script,
    "Dispute Form",
    "/dispute/new",
    "فتح نزاع",
)


# =================================================================== Dispute resolution
case_switcher = div(
    styles={
        "display": "flex",
        "gap": "var(--souq-space-2)",
        "overflowX": "auto",
        "padding": "var(--souq-space-1) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "flexShrink": "0",
                "minWidth": "var(--souq-size-150)",
                "backgroundColor": "{{ active.id === dataItem.id ? 'var(--souq-border-active-color)' : 'var(--souq-surface)' }}",
                "borderRadius": "var(--souq-radius-xl)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
                "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ active.id === dataItem.id ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
            },
            children=[
                text(
                    "{{ dataItem.id }}",
                    "text-xs",
                    "{{ active.id === dataItem.id ? 'var(--souq-surface)' : 'var(--souq-ink)' }}",
                    "var(--souq-weight-bold)",
                    styles={"direction": "ltr"},
                ),
                text(
                    "{{ dataItem.buyer }}",
                    "text-2xs",
                    "{{ active.id === dataItem.id ? 'var(--souq-primary-soft)' : 'var(--souq-ink-subtle)' }}",
                ),
            ],
            events=run("click", "selectCase(dataItem.id)"),
        )
    ],
)

# switcher uses a repeater; build it separately
case_repeater = block(
    "Repeater",
    props={
        "data": "{{ caseList }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد نزاعات",
    },
    styles={
        "display": "flex",
        "gap": "var(--souq-space-2)",
        "overflowX": "auto",
        "padding": "var(--souq-space-1) var(--souq-space-4)",
        "width": "100%",
    },
    slots={"default": {"slotName": "default", "slotContent": [case_switcher]}},
)

case_header = card(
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
                        icon("lucide-gavel", BLUE_DARK, {"fontSize": "var(--souq-icon-19)"}),
                        text(
                            "{{ active.id }}",
                            "text-sm",
                            TEXT,
                            "var(--souq-weight-bold)",
                            styles={"direction": "ltr"},
                        ),
                    ],
                ),
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        div(
                            styles={
                                "backgroundColor": "{{ active.status === 'open' ? 'var(--souq-primary-soft)' : 'var(--souq-success-soft)' }}",
                                "borderRadius": "var(--souq-radius-pill)",
                                "padding": "var(--souq-space-1) var(--souq-space-2)",
                            },
                                classes=["souq-badge"],
                            children=[
                                text(
                                    "{{ active.status === 'open' ? 'قيد التحكيم' : 'تم التسوية' }}",
                                    "text-2xs",
                                    "{{ active.status === 'open' ? 'var(--souq-border-active-color)' : 'var(--souq-success)' }}",
                                    "var(--souq-weight-bold)",
                                )
                            ],
                        ),
                        text("{{ active.time }}", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)", "alignItems": "center"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-52)",
                        "height": "var(--souq-size-52)",
                        "borderRadius": "var(--souq-radius-lg)",
                        "backgroundColor": "var(--souq-primary-soft)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "flexShrink": "0",
                    },
                    children=[
                        icon("lucide-smartphone", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-24)"})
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
                        text("{{ active.product }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                        text(
                            "{{ active.order }} • {{ active.city }}",
                            "text-2xs",
                            MUTED,
                            styles={"direction": "ltr"},
                        ),
                        text("{{ active.reason }}", "text-2xs", ORANGE, "var(--souq-weight-bold)"),
                    ],
                ),
                text("{{ priceLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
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
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[
                        text("المشتري", "text-2xs", MUTED),
                        text("{{ active.buyer }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[
                        text("البائع", "text-2xs", MUTED),
                        text("{{ active.vendor }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
            ],
        ),
    ]
)

case_timeline = card(
    [
        text("مسار القضية", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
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
                                "width": "var(--souq-size-20)",
                                "height": "var(--souq-size-20)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "backgroundColor": BLUE_DARK,
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                            },
                            children=[
                                icon("lucide-check", WHITE, {"fontSize": "var(--souq-icon-12)"})
                            ],
                        ),
                        text("تقديم النزاع", "text-2xs", BLUE_DARK, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={
                        "height": "var(--souq-size-2)",
                        "backgroundColor": BLUE_DARK,
                        "flex": "0.6",
                    }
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
                                "width": "var(--souq-size-20)",
                                "height": "var(--souq-size-20)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "backgroundColor": BLUE_DARK,
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                            },
                            children=[
                                icon("lucide-check", WHITE, {"fontSize": "var(--souq-icon-12)"})
                            ],
                        ),
                        text("رد البائع", "text-2xs", BLUE_DARK, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={
                        "height": "var(--souq-size-2)",
                        "backgroundColor": BLUE_DARK,
                        "flex": "0.6",
                    }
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
                                "width": "var(--souq-size-20)",
                                "height": "var(--souq-size-20)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "backgroundColor": "{{ active.status === 'open' ? 'var(--souq-border-inactive-color)' : 'var(--souq-success-bright)' }}",
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                            },
                            children=[
                                icon(
                                    "lucide-gavel",
                                    "{{ active.status === 'open' ? 'var(--souq-ink-subtle)' : 'var(--souq-surface)' }}",
                                    {"fontSize": "var(--souq-icon-12)"},
                                )
                            ],
                        ),
                        text("قرار التحكيم", "text-2xs", MUTED, "var(--souq-weight-bold)"),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": "var(--souq-success-soft)",
                "borderRadius": "var(--souq-radius-lg)",
                "padding": "var(--souq-space-2)",
            },
            children=[
                icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-17)"}),
                text(
                    "المبلغ محجوز في الضمان • رقم التتبع {{ active.tracking }}",
                    "text-2xs",
                    "var(--souq-success)",
                    "var(--souq-weight-bold)",
                ),
            ],
        ),
    ]
)

case_statement = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-user-round", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                text("شكوى المشتري", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-lg)",
                "padding": "var(--souq-space-3)",
                "lineHeight": "1.7",
            },
            children=[text("{{ active.detail }}", "text-xs", TEXT)],
        ),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-54)",
                        "height": "var(--souq-size-48)",
                        "borderRadius": "var(--souq-radius-sm)",
                        "backgroundColor": "var(--souq-warning-soft)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[icon("lucide-package", ORANGE, {"fontSize": "var(--souq-icon-20)"})],
                ),
                div(
                    styles={
                        "width": "var(--souq-size-54)",
                        "height": "var(--souq-size-48)",
                        "borderRadius": "var(--souq-radius-sm)",
                        "backgroundColor": "var(--souq-primary-soft)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[
                        icon("lucide-smartphone", BLUE_DARK, {"fontSize": "var(--souq-icon-20)"})
                    ],
                ),
            ],
        ),
        text("{{ evidenceLabel }}", "text-2xs", MUTED),
    ]
)

case_response = card(
    [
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
                        icon("lucide-store", ORANGE, {"fontSize": "var(--souq-icon-18)"}),
                        text("رد البائع", "text-sm", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                text("خلال 12 ساعة", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "backgroundColor": "var(--souq-warning-soft-2)",
                "borderRadius": "var(--souq-radius-lg)",
                "padding": "var(--souq-space-3)",
                "lineHeight": "1.7",
            },
            children=[
                text(
                    "نعتذر من العميل، تم فحص الجهاز لدى مركز الصيانة المعتمد وتبين وجود عيب في البطاقة الأم (الماك) أثناء الشحن. نتحمل المسؤولية كاملة ونقبل بقرار التحكيم الذي يصدره المختص.",
                    "text-xs",
                    TEXT,
                )
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-file-text", MUTED, {"fontSize": "var(--souq-icon-15)"}),
                text("تقرير مركز الصيانة • مرفق PDF", "text-2xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ]
)

case_expert = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-badge-check", GREEN, {"fontSize": "var(--souq-icon-18)"}),
                text("رأي الخبير الفني", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "backgroundColor": "var(--souq-success-soft)",
                "borderRadius": "var(--souq-radius-lg)",
                "padding": "var(--souq-space-3)",
                "lineHeight": "1.7",
            },
            children=[
                text(
                    "العيوب المذكورة في الشكوى مؤكدة وفق تقرير الفحص. الجهاز مستعمل ومعاد تغليفه. نوصي باسترداد كامل المبلغ للعميل وتحميل البائع تكلفة الشحن العكسي.",
                    "text-xs",
                    TEXT,
                )
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-user-check", GREEN, {"fontSize": "var(--souq-icon-15)"}),
                text("خبير معتمد • قسم الامتثال الفني", "text-2xs", "var(--souq-success)", "var(--souq-weight-bold)"),
            ],
        ),
    ]
)

case_options = card(
    [
        text("قرار التحكيم", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "var(--souq-space-2)",
                        "backgroundColor": "{{ decision === '"
                        + value
                        + "' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
                        "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ decision === '"
                        + value
                        + "' ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
                        "borderRadius": "var(--souq-radius-xl)",
                        "padding": "var(--souq-space-3)",
                    },
                    children=[
                        div(
                            styles={
                                "width": "var(--souq-size-16)",
                                "height": "var(--souq-size-16)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "border": "var(--souq-border-width-2) var(--souq-border-pattern-solid) {{ decision === '"
                                + value
                                + "' ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-soft-color)' }}",
                                "flexShrink": "0",
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                            },
                            children=[
                                div(
                                    styles={
                                        "width": "var(--souq-size-6)",
                                        "height": "var(--souq-size-6)",
                                        "borderRadius": "var(--souq-radius-pill)",
                                        "backgroundColor": WHITE,
                                        "visibility": "{{ decision === '"
                                        + value
                                        + "' ? 'visible' : 'hidden' }}",
                                    }
                                )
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
                                text(title, "text-xs", TEXT, "var(--souq-weight-bold)"),
                                text(desc, "text-2xs", MUTED),
                            ],
                        ),
                    ],
                    events=run("click", f"decision.value = '{value}'"),
                )
                for value, title, desc in [
                    (
                        "refund",
                        "استرداد كامل للمبلغ",
                        "إطلاق {{ priceLabel }} ر.ي للمشتري وإغلاق القضية",
                    ),
                    (
                        "partial",
                        "استرداد جزئي (50%)",
                        "إرجاع {{ halfLabel }} ر.ي مع الاحتفاظ بالمنتج",
                    ),
                    ("vendor", "صالح البائع", "إطلاق المبلغ للبائع ورفض الشكوى"),
                    ("custom", "تسوية مخصصة", "إدخال مبلغ التسوية يدوياً في الملاحظات"),
                ]
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("ملاحظات القرار", "text-xs", TEXT, "var(--souq-weight-bold)"),
                block(
                    "Textarea",
                    props={
                        "placeholder": "اكتب سبب القرار أو مبلغ التسوية...",
                        "modelValue": {"$type": "variable", "name": "note"},
                        "rows": 2,
                    },
                    styles={"width": "100%"},
                ),
            ],
        ),
        wide_button("إتمام التحكيم وإطلاق المبلغ", "resolve()", "blue"),
        text("{{ resultMessage }}", "text-xs", GREEN, styles={"textAlign": "center"}),
    ]
)

case_intro = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "flexWrap": "wrap",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("غرفة تسوية النزاعات", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "مراجعة الأدلة وردود المتاجر وإصدار القرار النهائي",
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
                icon("lucide-gavel", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text(
                    "{{ openCount }} مفتوحة • {{ resolvedCount }} مسواة",
                    "text-xs",
                    BLUE_DARK,
                    "var(--souq-weight-bold)",
                ),
            ],
        ),
    ],
)

case_result = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-circle-check", GREEN, {"fontSize": "var(--souq-icon-19)"}),
                text("تمت تسوية القضية", "text-sm", GREEN, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-lg)",
                "padding": "var(--souq-space-2)",
            },
            children=[
                text("القرار المعتمد", "text-2xs", MUTED),
                text(
                    "{{ active.resolutionLabel || 'تمت التسوية' }}",
                    "text-xs",
                    TEXT,
                    "var(--souq-weight-bold)",
                ),
            ],
        ),
        div(
            visibility="{{ !!active.resolutionNote }}",
            children=[
                text(
                    "{{ active.resolutionNote }}",
                    "text-2xs",
                    MUTED,
                    styles={"lineHeight": "1.6"},
                )
            ],
        ),
        text("أُغلقت القضية وتم تنفيذ التسوية", "text-2xs", GREEN, "var(--souq-weight-bold)"),
    ]
)

case_mobile_actions = div(
    visibility="{{ canResolve }}",
    styles={"display": "none"},
    mobile={
        "display": "flex",
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "var(--souq-size-67)",
        "zIndex": "9",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "borderTop": "var(--souq-border-hairline)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("{{ priceLabel }} ر.ي", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
                text("مبلغ النزاع", "text-2xs", MUTED),
            ],
        ),
        block(
            "Button",
            props={
                "label": "إتمام التحكيم",
                "variant": "solid",
                "theme": "blue",
                "size": "md",
            },
            styles={"flex": "1"},
            events=run("click", "resolve()"),
        ),
    ],
)

case_layout = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-4)",
    },
    mobile={"flexDirection": "column"},
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-4)",
                "flex": "2",
                "minWidth": "0",
            },
            mobile={"order": "1"},
            children=[
                case_header,
                case_timeline,
                case_statement,
                case_response,
                case_expert,
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-4)",
                "flex": "1",
                "minWidth": "var(--souq-size-300)",
                "position": "sticky",
                "top": "var(--souq-size-16)",
                "alignSelf": "flex-start",
            },
            mobile={"order": "2", "position": "static"},
            children=[
                div(visibility="{{ canResolve }}", children=[case_options]),
                div(
                    visibility="{{ !canResolve }}",
                    children=[case_result],
                ),
                case_mobile_actions,
            ],
        ),
    ],
)

dispute_resolution_tree = admin_shell(
    [
        admin_header("غرفة التحكيم"),
        page(
            [
                section_title("قضايا التحكيم", "{{ caseList.length }} قضية"),
                case_repeater,
                case_intro,
                case_layout,
            ],
            "var(--souq-container)",
        ),
    ],
    active="disputes",
)

dispute_resolution_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { disputes, resolveDispute } from "@app/store.js"

export default function setup({ route, router }) {
	const caseList = disputes
	const currentId = ref(route.params?.id || (disputes[0] && disputes[0].id))
	const active = computed(() => disputes.find((d) => d.id === currentId.value) || disputes[0])
	const priceLabel = computed(() => active.value ? formatPrice(active.value.amount) : "0")
	const halfLabel = computed(() => active.value ? formatPrice(Math.round(Number(active.value.amount || 0) / 2)) : "0")
	const openCount = computed(() => disputes.filter((x) => x.status === 'open').length)
	const resolvedCount = computed(() => disputes.filter((x) => x.status !== 'open').length)
	const canResolve = computed(() => !!active.value && active.value.status === 'open')
	const evidenceLabel = computed(() => {
		const labels = ["صورة العلبة", "صورة الخدش", "رقم IMEI", "إيصال الاستلام", "تقرير الفحص"]
		const evidence = active.value?.evidence
		if (Array.isArray(evidence) && evidence.length) {
			return evidence.map((i) => labels[i] || `مرفق ${i + 1}`).join(" • ")
		}
		return "صورة العلبة • صورة الخدش • رقم IMEI"
	})
	const decision = ref("refund")
	const note = ref("")
	const resultMessage = ref("")

	function selectCase(id) {
		currentId.value = id
		resultMessage.value = ""
		router.push("/admin/disputes/" + id)
	}
	function resolve() {
		if (!active.value || !canResolve.value) return
		const labels = {
			refund: "استرداد كامل للمبلغ",
			partial: "استرداد جزئي (50%)",
			vendor: "صالح البائع",
			custom: "تسوية مخصصة",
		}
		active.value.resolution = decision.value
		active.value.resolutionLabel = labels[decision.value]
		resolveDispute(active.value.id, "resolved", note.value.trim())
		resultMessage.value = "تم إتمام التحكيم: " + labels[decision.value]
		note.value = ""
	}
	return {
		caseList, currentId, active, priceLabel, halfLabel,
		openCount, resolvedCount, canResolve, evidenceLabel,
		decision, note, resultMessage, selectCase, resolve,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/dispute_resolution_page.json",
    dispute_resolution_tree,
    dispute_resolution_script,
    "Dispute Resolution",
    "/admin/disputes/:id",
    "غرفة التحكيم",
)


# =================================================================== Admin disputes list
dispute_list_stats = div(
    styles={"display": "grid", "gridTemplateColumns": "repeat(3, minmax(0,1fr))", "gap": "var(--souq-space-2)", "margin": "var(--souq-space-0) var(--souq-space-4)"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "var(--souq-space-1)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"},
            children=[text("{{ openCount }}", "text-xl", RED, "var(--souq-weight-bold)"), text("نزاعات مفتوحة", "text-2xs", MUTED)],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "var(--souq-space-1)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"},
            children=[text("{{ resolvedCount }}", "text-xl", GREEN, "var(--souq-weight-bold)"), text("تمت التسوية", "text-2xs", MUTED)],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "var(--souq-space-1)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"},
            children=[text("{{ totalAmountLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"), text("قيمة النزاعات", "text-2xs", MUTED)],
        ),
    ],
)

dispute_list_filters = chip_row(
    [
        chip("الكل ({{ allCount }})", "filter === 'all'", "filter.value = 'all'"),
        chip("مفتوحة ({{ openCount }})", "filter === 'open'", "filter.value = 'open'"),
        chip("مسواة ({{ resolvedCount }})", "filter === 'resolved'", "filter.value = 'resolved'"),
    ]
)

dispute_list_row = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"},
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"},
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        icon("lucide-gavel", BLUE_DARK, {"fontSize": "var(--souq-icon-17)"}),
                        text("#{{ dataItem.id }}", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
                    ],
                ),
                div(
                    styles={"backgroundColor": "{{ dataItem.statusBg }}", "borderRadius": "var(--souq-radius-pill)", "padding": "var(--souq-space-1) var(--souq-space-2)"},
                    classes=["souq-badge", "souq-badge--warning"],
                    children=[text("{{ dataItem.statusLabel }}", "text-2xs", "{{ dataItem.statusColor }}", "var(--souq-weight-bold)")],
                ),
            ],
        ),
        text("{{ dataItem.product }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("{{ dataItem.buyer }} • {{ dataItem.vendor }}", "text-xs", MUTED),
        div(
            styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"},
            children=[
                text("{{ dataItem.amountLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
                text("{{ dataItem.time }}", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between", "borderTop": "var(--souq-border-hairline)", "paddingTop": "var(--souq-space-2)"},
            children=[
                text("{{ dataItem.reasonLabel }}", "text-xs", ORANGE, "var(--souq-weight-bold)"),
                text("فتح التحكيم ←", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
            events=run("click", "router.push('/admin/disputes/' + dataItem.id)"),
        ),
    ],
)

dispute_list_repeater = block(
    "Repeater",
    props={"data": "{{ cases }}", "dataKey": "id", "emptyStateMessage": "لا توجد نزاعات في هذا التصنيف"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "margin": "var(--souq-space-0) var(--souq-space-4)"},
    slots={"default": {"slotName": "default", "slotContent": [dispute_list_row]}},
)

dispute_list_intro = div(
    styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between", "gap": "var(--souq-space-2)", "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[text("قضايا التحكيم", "text-lg", TEXT, "var(--souq-weight-bold)"), text("مراجعة وحسم نزاعات المتسوقين", "text-xs", MUTED)],
)

dispute_list_content = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "maxWidth": "var(--souq-panel-width)", "width": "100%", "margin": "var(--souq-space-0) auto", "padding": "var(--souq-space-5) var(--souq-space-10) var(--souq-space-7)"},
    mobile={"padding": "var(--souq-space-4)"},
    children=[dispute_list_intro, dispute_list_stats, dispute_list_filters, dispute_list_repeater],
)

dispute_list_tree = admin_shell(
    [admin_header("النزاعات"), dispute_list_content], active="disputes"
)

dispute_list_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { disputes } from "@app/store.js"

export default function setup() {
	const filter = ref("all")
	const reasonLabels = {
		'Product Damaged': 'منتج تالف',
		'Not As Described': 'مختلف عن الوصف',
		'Delayed Delivery': 'تأخر التوصيل',
		'Counterfeit': 'منتج مقلد',
		'Not Received': 'لم يتم الاستلام',
	}
	const allCount = computed(() => disputes.length)
	const openCount = computed(() => disputes.filter((item) => item.status === 'open').length)
	const resolvedCount = computed(() => disputes.filter((item) => item.status !== 'open').length)
	const totalAmountLabel = computed(() => formatPrice(disputes.reduce((sum, item) => sum + Number(item.amount || 0), 0)))
	const cases = computed(() =>
		disputes
			.filter((item) => filter.value === 'all' || (filter.value === 'open' ? item.status === 'open' : item.status !== 'open'))
			.map((item) => {
				const open = item.status === 'open'
				return {
					...item,
					amountLabel: formatPrice(item.amount),
					reasonLabel: reasonLabels[item.reason] || item.reason,
					statusLabel: open ? 'مفتوح' : 'تم التسوية',
					statusColor: open ? 'var(--souq-danger)' : 'var(--souq-success)',
					statusBg: open ? 'var(--souq-danger-soft)' : 'var(--souq-success-soft)',
				}
			})
	)

	return { filter, allCount, openCount, resolvedCount, totalAmountLabel, cases }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/admin_disputes_page.json",
    dispute_list_tree,
    dispute_list_script,
    "Admin Disputes",
    "/admin/disputes",
    "النزاعات",
)


admin_kyc_intro = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "flexWrap": "wrap",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("مراجعة طلبات التوثيق", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "مراجعة المستندات والمطابقة البنكية قبل منح المتجر الصفة الرسمية",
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
                icon("lucide-file-check", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text("{{ reviewPosition }}", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

# =================================================================== Admin KYC
admin_kyc_stats = div(
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(4, minmax(0,1fr))",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    mobile={"gridTemplateColumns": "repeat(2, minmax(0,1fr))"},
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
                text("طلبات قيد المراجعة", "text-2xs", MUTED),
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
                text("اعتمدوا اليوم", "text-2xs", MUTED),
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
                text("مرفوضة / تحتاج بيانات", "text-2xs", MUTED),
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
                text("94.8%", "text-xl", BLUE_DARK, "var(--souq-weight-bold)"),
                text("معدل التوافق", "text-2xs", MUTED),
            ],
        ),
    ],
)

admin_kyc_filters = chip_row(
    [
        chip(
            "قيد المراجعة ({{ pendingCount }})",
            "filter === 'pending'",
            "filter.value = 'pending'",
        ),
        chip("الكل", "filter === 'all'", "filter.value = 'all'"),
        chip("تمت المراجعة", "filter === 'done'", "filter.value = 'done'"),
    ]
)

admin_kyc_current = card(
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
                        icon("lucide-badge-check", BLUE_DARK, {"fontSize": "var(--souq-icon-20)"}),
                        text("{{ active.store }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={
                        "backgroundColor": "{{ active.status === 'pending' ? 'var(--souq-warning-soft)' : active.status === 'approved' ? 'var(--souq-success-soft)' : 'var(--souq-danger-soft)' }}",
                        "borderRadius": "var(--souq-radius-pill)",
                        "padding": "var(--souq-space-1) var(--souq-space-2)",
                    },
                    classes=["souq-badge"],
                    children=[
                        text(
                            "{{ active.status === 'pending' ? 'قيد المراجعة' : active.status === 'approved' ? 'موثق' : 'مرفوض' }}",
                            "text-2xs",
                            "{{ active.status === 'pending' ? 'var(--souq-warning)' : active.status === 'approved' ? 'var(--souq-success)' : 'var(--souq-danger)' }}",
                            "var(--souq-weight-bold)",
                        )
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
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[
                        text("المالك المسجل", "text-2xs", MUTED),
                        text("{{ active.owner }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[
                        text("الهاتف", "text-2xs", MUTED),
                        text(
                            "{{ active.phone }}",
                            "text-xs",
                            TEXT,
                            "var(--souq-weight-bold)",
                            styles={"direction": "ltr"},
                        ),
                    ],
                ),
                div(
                    styles={
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[
                        text("المحافظة", "text-2xs", MUTED),
                        text("{{ active.city }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-2)",
                    },
                    children=[
                        text("السجل التجاري", "text-2xs", MUTED),
                        text(
                            "{{ active.license }}",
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
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": "var(--souq-primary-soft)",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2)",
            },
            children=[
                icon("lucide-calendar", BLUE_DARK, {"fontSize": "var(--souq-icon-16)"}),
                text(
                    "تاريخ التقديم: {{ active.date }} • {{ active.docs }} مستندات مرفقة",
                    "text-2xs",
                    BLUE_DARK,
                    "var(--souq-weight-bold)",
                ),
            ],
        ),
        text("الوثائق المرفوعة للمعاينة", "text-sm", TEXT, "var(--souq-weight-bold)"),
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
                        "borderRadius": "var(--souq-radius-lg)",
                        "padding": "var(--souq-space-3)",
                        "display": "flex",
                        "flexDirection": "column",
                        "gap": "var(--souq-space-2)",
                        "alignItems": "center",
                    },
                    children=[
                        icon("lucide-id-card", MUTED, {"fontSize": "var(--souq-icon-26)"}),
                        text("الهوية الوطنية", "text-2xs", TEXT, "var(--souq-weight-bold)"),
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
                                text("مقروءة وسارية", "text-2xs", GREEN),
                            ],
                        ),
                    ],
                ),
                div(
                    styles={
                        "backgroundColor": "var(--souq-surface-muted)",
                        "borderRadius": "var(--souq-radius-lg)",
                        "padding": "var(--souq-space-3)",
                        "display": "flex",
                        "flexDirection": "column",
                        "gap": "var(--souq-space-2)",
                        "alignItems": "center",
                    },
                    children=[
                        icon("lucide-store", MUTED, {"fontSize": "var(--souq-icon-26)"}),
                        text("واجهة المتجر", "text-2xs", TEXT, "var(--souq-weight-bold)"),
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
                                text("متحقق من العنوان", "text-2xs", GREEN),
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
                "borderRadius": "var(--souq-radius-lg)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        icon("lucide-banknote", GREEN, {"fontSize": "var(--souq-icon-17)"}),
                        text("البيانات البنكية للتسويات", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={"display": "flex", "justifyContent": "space-between"},
                    children=[
                        text("المصرف المعتمد", "text-2xs", MUTED),
                        text("{{ active.bank }}", "text-2xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={"display": "flex", "justifyContent": "space-between"},
                    children=[
                        text("رقم الحساب", "text-2xs", MUTED),
                        text(
                            "1234567890",
                            "text-2xs",
                            TEXT,
                            "var(--souq-weight-bold)",
                            styles={"direction": "ltr"},
                        ),
                    ],
                ),
                div(
                    styles={"display": "flex", "justifyContent": "space-between"},
                    children=[
                        text("اسم المستفيد", "text-2xs", MUTED),
                        text("{{ active.owner }}", "text-2xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
            ],
        ),
        text("قائمة التدقيق والمطابقة القانونية", "text-sm", TEXT, "var(--souq-weight-bold)"),
        check_row("تطابق الاسم الرباعي مع الهوية", "الاسم متطابق في السجل والبنك"),
        check_row("سريان مفعول الوثائق", "الهوية ممتدة حتى 2028"),
        check_row("وضوح صورة المتجر وموقعه", "اللافتة مطابقة للعنوان المسجل"),
        check_row("خلو التاجر من القوائم المحظورة", "فحص البنك المركزي متوافق"),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("ملاحظات مسؤول المراجعة", "text-xs", TEXT, "var(--souq-weight-bold)"),
                block(
                    "Textarea",
                    props={
                        "placeholder": "تُسجل الملاحظة في ملف اعتماد التاجر...",
                        "modelValue": {"$type": "variable", "name": "note"},
                        "rows": 2,
                    },
                    styles={"width": "100%"},
                ),
            ],
        ),
        block(
            "Select",
            props={
                "placeholder": "سبب الرفض (إن وُجد)",
                "modelValue": {"$type": "variable", "name": "reason"},
                "options": [
                    {
                        "label": "صورة الهوية غير واضحة",
                        "value": "صورة الهوية غير واضحة",
                    },
                    {
                        "label": "عدم تطابق اسم الحساب البنكي",
                        "value": "عدم تطابق اسم الحساب البنكي",
                    },
                    {
                        "label": "الترخيص منتهي الصلاحية",
                        "value": "الترخيص منتهي الصلاحية",
                    },
                    {
                        "label": "صورة الواجهة غير واضحة",
                        "value": "صورة الواجهة غير واضحة",
                    },
                ],
            },
            styles={"width": "100%"},
        ),
        div(
            visibility="{{ canDecide }}",
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            mobile={"display": "none"},
            children=[
                wide_button("اعتماد وتوثيق التاجر رسمياً", "approve()", "green"),
                div(
                    styles={"display": "flex", "gap": "var(--souq-space-2)"},
                    children=[
                        wide_button("رفض الطلب", "reject()", "red"),
                        wide_button("طلب وثائق إضافية", "requestInfo()", outline=True),
                    ],
                ),
            ],
        ),
        text("{{ resultMessage }}", "text-xs", GREEN, styles={"textAlign": "center"}),
    ]
)

kyc_queue_card = div(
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
                "width": "var(--souq-size-36)",
                "height": "var(--souq-size-36)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": "var(--souq-primary-soft)",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[
                text("{{ dataItem.owner.charAt(0) }}", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")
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
                text("{{ dataItem.store }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                text("{{ dataItem.city }} • {{ dataItem.bank }}", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "backgroundColor": "{{ dataItem.status === 'pending' ? 'var(--souq-warning-soft)' : dataItem.status === 'approved' ? 'var(--souq-success-soft)' : 'var(--souq-danger-soft)' }}",
                "borderRadius": "var(--souq-radius-sm)",
                "padding": "var(--souq-space-2) var(--souq-space-2)",
                "visibility": "{{ dataItem.id === active.id ? 'hidden' : 'visible' }}",
            },
            classes=["souq-badge"],
            children=[text("فتح للتدقيق", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
            events=run("click", "selectCase(dataItem.id)"),
        ),
    ],
)

kyc_queue = block(
    "Repeater",
    props={
        "data": "{{ queue }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد طلبات في هذا التصنيف",
    },
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    slots={"default": {"slotName": "default", "slotContent": [kyc_queue_card]}},
)

admin_kyc_mobile_actions = div(
    visibility="{{ canDecide }}",
    styles={"display": "none"},
    mobile={
        "display": "flex",
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "var(--souq-size-67)",
        "zIndex": "9",
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "borderTop": "var(--souq-border-hairline)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
    },
    children=[
        block(
            "Button",
            props={
                "label": "اعتماد",
                "variant": "solid",
                "theme": "green",
                "size": "md",
            },
            styles={"flex": "1", "minHeight": "var(--souq-size-44)"},
            events=run("click", "approve()"),
        ),
        block(
            "Button",
            props={
                "label": "وثائق",
                "variant": "outline",
                "theme": "blue",
                "size": "md",
            },
            styles={"flex": "1", "minHeight": "var(--souq-size-44)"},
            events=run("click", "requestInfo()"),
        ),
        block(
            "Button",
            props={
                "label": "رفض",
                "variant": "outline",
                "theme": "red",
                "size": "md",
            },
            styles={"flex": "1", "minHeight": "var(--souq-size-44)"},
            events=run("click", "reject()"),
        ),
    ],
)

admin_kyc_layout = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-4)",
    },
    mobile={"flexDirection": "column"},
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-4)",
                "flex": "2",
                "minWidth": "0",
            },
            mobile={"order": "2"},
            children=[
                div(visibility="{{ !!active }}", children=[admin_kyc_current]),
                admin_kyc_mobile_actions,
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-3)",
                "flex": "1",
                "minWidth": "var(--souq-size-270)",
            },
            mobile={"order": "1"},
            children=[
                section_title("طلبات التوثيق", "{{ queue.length }} طلب"),
                div(styles={"margin": "var(--souq-space-0) var(--souq-space-4)"}, children=[kyc_queue]),
            ],
        ),
    ],
)

admin_kyc_tree = admin_shell(
    [
        admin_header("التحقق والتوثيق"),
        page(
            [admin_kyc_intro, admin_kyc_stats, admin_kyc_filters, admin_kyc_layout],
            "var(--souq-container)",
        ),
    ],
    active="kyc",
)

admin_kyc_script = """import { ref, computed } from "vue"
import { adminKycQueue, decideAdminKyc } from "@app/store.js"

export default function setup() {
	const filter = ref("pending")
	const currentId = ref("KY-1")
	const note = ref("")
	const reason = ref("")
	const resultMessage = ref("")
	const pendingCount = computed(() => adminKycQueue.filter((x) => x.status === 'pending').length)
	const approvedCount = computed(() => adminKycQueue.filter((x) => x.status === 'approved').length)
	const rejectedCount = computed(() => adminKycQueue.filter((x) => x.status === 'rejected' || x.status === 'needs_info').length)
	const queue = computed(() => adminKycQueue.filter((x) => (filter.value === 'pending' ? x.status === 'pending' : filter.value === 'done' ? x.status !== 'pending' : true)))
	const active = computed(() => adminKycQueue.find((x) => x.id === currentId.value) || queue.value[0] || null)
	const canDecide = computed(() => active.value && active.value.status === 'pending')
	const reviewPosition = computed(() => {
		if (!active.value || !queue.value.length) return 'لا توجد طلبات للمراجعة'
		const index = queue.value.findIndex((x) => x.id === active.value.id) + 1
		return `طلب ${index} من ${queue.value.length} • ${pendingCount.value} بانتظار القرار`
	})

	function selectCase(id) {
		currentId.value = id
		resultMessage.value = ""
	}
	function decide(status) {
		if (!active.value) return
		active.value.reviewNote = note.value
		active.value.reviewReason = reason.value
		decideAdminKyc(active.value.id, status)
		resultMessage.value = status === 'approved' ? 'تم توثيق التاجر وإشعاره' : status === 'rejected' ? 'تم رفض الطلب وإرسال الأسباب' : 'تم طلب وثائق إضافية من التاجر'
		note.value = ""
		reason.value = ""
	}
	function approve() { decide('approved') }
	function reject() { decide('rejected') }
	function requestInfo() { decide('needs_info') }
	return {
		filter, currentId, note, reason, resultMessage,
		pendingCount, approvedCount, rejectedCount, reviewPosition,
		queue, active, canDecide, selectCase, approve, reject, requestInfo,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/admin_kyc_page.json",
    admin_kyc_tree,
    admin_kyc_script,
    "Admin KYC Review",
    "/admin/kyc",
    "التحقق والتوثيق",
)


admin_appr_intro = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "flexWrap": "wrap",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4) var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("مراجعة المنتجات الجديدة", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                text(
                    "فحص السعر والصور والامتثال قبل طرح المنتج في السوق",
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
                icon("lucide-package-check", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text("{{ reviewPosition }}", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

# =================================================================== Admin product approval
admin_appr_stats = div(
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
                text("بانتظار التدقيق", "text-2xs", MUTED),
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
                text("اعتُمِدت اليوم", "text-2xs", MUTED),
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
                text("{{ revisedCount }}", "text-xl", RED, "var(--souq-weight-bold)"),
                text("مرفوضة / تعديل", "text-2xs", MUTED),
            ],
        ),
    ],
)

admin_appr_filters = chip_row(
    [
        chip("الكل ({{ allCount }})", "filter === 'all'", "filter.value = 'all'"),
        chip(
            "إلكترونيات ({{ electronicsCount }})",
            "filter === 'electronics'",
            "filter.value = 'electronics'",
        ),
        chip(
            "طاقة ({{ energyCount }})",
            "filter === 'energy'",
            "filter.value = 'energy'",
        ),
        chip(
            "غذاء ({{ foodCount }})",
            "filter === 'food'",
            "filter.value = 'food'",
        ),
        chip(
            "أزياء ({{ fashionCount }})",
            "filter === 'fashion'",
            "filter.value = 'fashion'",
        ),
        chip("تمت المراجعة", "filter === 'done'", "filter.value = 'done'"),
    ]
)

admin_appr_current = card(
    [
        div(
            styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-3)"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-64)",
                        "height": "var(--souq-size-64)",
                        "borderRadius": "var(--souq-radius-xl)",
                        "backgroundColor": "{{ active.tone }}",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "flexShrink": "0",
                    },
                    children=[
                        icon("{{ active.icon }}", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-30)"})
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
                        text("{{ active.name }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        text(
                            "SKU: {{ active.sku }}",
                            "text-2xs",
                            MUTED,
                            styles={"direction": "ltr"},
                        ),
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                icon("lucide-store", MUTED, {"fontSize": "var(--souq-icon-13)"}),
                                text(
                                    "{{ active.vendor }} • {{ active.city }}",
                                    "text-2xs",
                                    MUTED,
                                ),
                            ],
                        ),
                        div(
                            styles={
                                "backgroundColor": "var(--souq-success-soft)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "padding": "var(--souq-space-1) var(--souq-space-2)",
                                "alignSelf": "flex-start",
                            },
                            children=[
                                text("موثق ومعتمد تجارياً", "text-2xs", "var(--souq-success)", "var(--souq-weight-bold)")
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
                "gap": "var(--souq-space-2)",
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-lg)",
                "padding": "var(--souq-space-2)",
            },
            children=[
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("السعر المطلوب", "text-2xs", MUTED),
                        text("{{ priceLabel }} ر.ي", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
                    ],
                ),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("السعر قبل الخصم", "text-2xs", MUTED),
                        text("{{ oldLabel }}", "text-xs", MUTED),
                    ],
                ),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("المخزون", "text-2xs", MUTED),
                        text("{{ active.stock }} قطعة", "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                ),
            ],
        ),
        text("معاينة الصور ومؤشرات الفحص البصري", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(4, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                div(
                    styles={
                        "height": "var(--souq-size-58)",
                        "borderRadius": "var(--souq-radius-md)",
                        "backgroundColor": "var(--souq-surface-muted)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[icon("lucide-image", MUTED, {"fontSize": "var(--souq-icon-20)"})],
                )
                for _ in range(4)
            ],
        ),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                check_row("صورة العلبة الأصلية", "سليمة ومختومة"),
                check_row("واجهة الجهاز والشاشة", "خالية من الخدوش"),
                check_row("الظهر والكاميرات", "عدسات أصلية"),
                check_row("الرقم التسلسلي", "موثق محلياً"),
            ],
        ),
        text("فحص الامتثال وسياسات المنصة", "text-sm", TEXT, "var(--souq-weight-bold)"),
        check_row("سلامة التسعير المحلي", "مطابق لمتوسط سوق صنعاء وعدن ±3%"),
        check_row("خلو الوصف من التجاوزات", "لا روابط خارجية أو أرقام تواصل"),
        check_row("أصالة المواد البصرية", "صور واقعية غير منسوخة"),
        div(
            visibility="{{ canDecide }}",
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            mobile={"display": "none"},
            children=[
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("إرسال تعليق للمتجر", "text-xs", TEXT, "var(--souq-weight-bold)"),
                        block(
                            "Textarea",
                            props={
                                "placeholder": "رسالة للبائع...",
                                "modelValue": {"$type": "variable", "name": "note"},
                                "rows": 2,
                            },
                            styles={"width": "100%"},
                        ),
                    ],
                ),
                wide_button("اعتماد ونشر المنتج فوراً", "approve()", "green"),
                div(
                    styles={"display": "flex", "gap": "var(--souq-space-2)"},
                    children=[
                        wide_button("طلب تعديل", "requestEdit()", "orange"),
                        wide_button("رفض مع إشعار التاجر", "reject()", "red"),
                    ],
                ),
            ],
        ),
        text("{{ resultMessage }}", "text-xs", GREEN, styles={"textAlign": "center"}),
    ]
)

admin_appr_card = div(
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
                "width": "var(--souq-size-38)",
                "height": "var(--souq-size-38)",
                "borderRadius": "var(--souq-radius-md)",
                "backgroundColor": "{{ dataItem.tone }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[icon("{{ dataItem.icon }}", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-19)"})],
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
                "backgroundColor": "var(--souq-primary-soft)",
                "borderRadius": "var(--souq-radius-sm)",
                "padding": "var(--souq-space-2) var(--souq-space-2)",
                "visibility": "{{ dataItem.id === active.id ? 'hidden' : 'visible' }}",
            },
            children=[text("فحص التفاصيل", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
            events=run("click", "selectCase(dataItem.id)"),
        ),
    ],
)

admin_appr_queue = block(
    "Repeater",
    props={
        "data": "{{ queue }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد منتجات في هذا التصنيف",
    },
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    slots={"default": {"slotName": "default", "slotContent": [admin_appr_card]}},
)

admin_appr_mobile_actions = div(
    visibility="{{ canDecide }}",
    styles={"display": "none"},
    mobile={
        "display": "flex",
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "var(--souq-size-67)",
        "zIndex": "9",
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "borderTop": "var(--souq-border-hairline)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
    },
    children=[
        block(
            "Button",
            props={
                "label": "اعتماد",
                "variant": "solid",
                "theme": "green",
                "size": "md",
            },
            styles={"flex": "1", "minHeight": "var(--souq-size-44)"},
            events=run("click", "approve()"),
        ),
        block(
            "Button",
            props={
                "label": "تعديل",
                "variant": "outline",
                "theme": "orange",
                "size": "md",
            },
            styles={"flex": "1", "minHeight": "var(--souq-size-44)"},
            events=run("click", "requestEdit()"),
        ),
        block(
            "Button",
            props={
                "label": "رفض",
                "variant": "outline",
                "theme": "red",
                "size": "md",
            },
            styles={"flex": "1", "minHeight": "var(--souq-size-44)"},
            events=run("click", "reject()"),
        ),
    ],
)

admin_appr_layout = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-4)",
    },
    mobile={"flexDirection": "column"},
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-4)",
                "flex": "2",
                "minWidth": "0",
            },
            mobile={"order": "2"},
            children=[
                div(visibility="{{ !!active }}", children=[admin_appr_current]),
                admin_appr_mobile_actions,
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-3)",
                "flex": "1",
                "minWidth": "var(--souq-size-270)",
            },
            mobile={"order": "1"},
            children=[
                section_title("قائمة التدقيق", "{{ queue.length }} منتج"),
                div(styles={"margin": "var(--souq-space-0) var(--souq-space-4)"}, children=[admin_appr_queue]),
            ],
        ),
    ],
)

admin_approval_tree = admin_shell(
    [
        admin_header("مراجعة المنتجات"),
        page(
            [admin_appr_intro, admin_appr_stats, admin_appr_filters, admin_appr_layout],
            "var(--souq-container)",
        ),
    ],
    active="approval",
)

admin_approval_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { adminApprovalQueue, decideAdminApproval } from "@app/store.js"

export default function setup() {
	const filter = ref("all")
	const currentId = ref("AA-1")
	const note = ref("")
	const resultMessage = ref("")
	const pendingCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'pending').length)
	const allCount = computed(() => adminApprovalQueue.length)
	const approvedCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'approved').length)
	const revisedCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'rejected' || x.status === 'needs_edit').length)
	const countCategory = (category) => adminApprovalQueue.filter((x) => x.status === 'pending' && x.category === category).length
	const electronicsCount = computed(() => countCategory('electronics'))
	const energyCount = computed(() => countCategory('energy'))
	const foodCount = computed(() => countCategory('food'))
	const fashionCount = computed(() => countCategory('fashion'))
	const queue = computed(() =>
		adminApprovalQueue
			.filter((x) => {
				if (filter.value === 'done') return x.status !== 'pending'
				if (filter.value === 'all') return true
				return x.status === 'pending' && x.category === filter.value
			})
			.map((x) => ({ ...x, priceLabel: formatPrice(x.price) }))
	)
	const active = computed(() => adminApprovalQueue.find((x) => x.id === currentId.value) || queue.value[0] || null)
	const canDecide = computed(() => active.value && active.value.status === 'pending')
	const priceLabel = computed(() => active.value ? formatPrice(active.value.price) : "0")
	const oldLabel = computed(() => active.value && active.value.oldPrice ? formatPrice(active.value.oldPrice) + " ر.ي" : "لا يوجد")
	const reviewPosition = computed(() => {
		if (!active.value || !queue.value.length) return 'لا توجد منتجات للمراجعة'
		const index = queue.value.findIndex((x) => x.id === active.value.id) + 1
		return `منتج ${index} من ${queue.value.length} • ${pendingCount.value} بانتظار التدقيق`
	})

	function selectCase(id) {
		currentId.value = id
		resultMessage.value = ""
	}
	function decide(status) {
		if (!active.value) return
		active.value.reviewNote = note.value
		decideAdminApproval(active.value.id, status)
		resultMessage.value = status === 'approved' ? 'تم اعتماد المنتج وطرحه في السوق' : status === 'rejected' ? 'تم رفض المنتج وإشعار التاجر' : 'تم طلب تعديل السعر أو المواصفات'
		note.value = ""
	}
	function approve() { decide('approved') }
	function reject() { decide('rejected') }
	function requestEdit() { decide('needs_edit') }
	return {
		filter, currentId, note, resultMessage,
		pendingCount, allCount, approvedCount, revisedCount,
		electronicsCount, energyCount, foodCount, fashionCount, reviewPosition,
		queue, active, canDecide, priceLabel, oldLabel,
		selectCase, approve, reject, requestEdit,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/admin_approval_page.json",
    admin_approval_tree,
    admin_approval_script,
    "Admin Product Approval",
    "/admin/approval",
    "مراجعة المنتجات",
)


# ========================================================= Admin payouts
payout_row = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-4)"},
    children=[
        div(styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"}, children=[
            text("{{ dataItem.id }}", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
            div(classes=["souq-badge", "{{ dataItem.status === 'approved' ? 'souq-badge--success' : dataItem.status === 'rejected' ? 'souq-badge--error' : 'souq-badge--warning' }}"], children=[text("{{ dataItem.statusLabel }}", "text-xs", "{{ dataItem.status === 'approved' ? 'var(--souq-success-bright)' : dataItem.status === 'rejected' ? 'var(--souq-danger-bright)' : 'var(--souq-warning-bright)' }}", "var(--souq-weight-bold)")]),
        ]),
        text("{{ dataItem.vendor }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("{{ dataItem.bank }}", "text-xs", MUTED),
        div(styles={"display": "flex", "justifyContent": "space-between"}, children=[
            text("المبلغ", "text-xs", MUTED),
            text("{{ dataItem.amountLabel }}", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
        ]),
        div(styles={"display": "flex", "gap": "var(--souq-space-2)"}, visibility="{{ dataItem.status === 'pending' }}", children=[
            div(styles={"flex": "1", "backgroundColor": GREEN, "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2)", "textAlign": "center"}, children=[text("اعتماد التحويل", "text-xs", WHITE, "var(--souq-weight-bold)")], events=run("click", "approve(dataItem.id)")),
            div(styles={"flex": "1", "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2)", "textAlign": "center"}, children=[text("رفض", "text-xs", RED, "var(--souq-weight-bold)")], events=run("click", "reject(dataItem.id)")),
        ]),
    ],
)

payout_list = block(
    "Repeater",
    props={"data": "{{ items }}", "dataKey": "id", "emptyStateMessage": "لا توجد طلبات تسوية"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
    slots={"default": {"slotName": "default", "slotContent": [payout_row]}},
)

payout_tree = admin_shell(
    [admin_header("طلبات التسويات"), page([
        card([text("{{ pendingCount }} طلبات بانتظار المراجعة", "text-sm", TEXT, "var(--souq-weight-bold)")]),
        payout_list,
    ])],
    active="payouts",
)

payout_script = """import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { payoutRequests, decidePayout } from "@app/store.js"

export default function setup() {
\tconst items = computed(() => payoutRequests.map((item) => ({
\t\t...item,
\t\tamountLabel: formatPrice(item.amount) + " ر.ي",
\t\tstatusLabel: item.status === 'approved' ? 'معتمدة' : item.status === 'rejected' ? 'مرفوضة' : 'بانتظار المراجعة',
\t})))
\tconst pendingCount = computed(() => payoutRequests.filter((item) => item.status === 'pending').length)
\tfunction approve(id) { decidePayout(id, 'approved') }
\tfunction reject(id) { decidePayout(id, 'rejected') }
\treturn { items, pendingCount, approve, reject }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/admin_payouts_page.json",
    payout_tree,
    payout_script,
    "Admin Payouts",
    "/admin/payouts",
    "طلبات التسويات",
)

# ========================================================= Admin returns
admin_return_row = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-4)"},
    children=[
        div(styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"}, children=[
            text("{{ dataItem.id }}", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
            div(classes=["souq-badge", "souq-badge--info"], children=[text("{{ dataItem.stageLabel }}", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")]),
        ]),
        text("{{ dataItem.product }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("الطلب {{ dataItem.order }} • {{ dataItem.updated }}", "text-xs", MUTED),
        div(styles={"display": "flex", "gap": "var(--souq-space-2)"}, children=[
            div(styles={"flex": "1", "backgroundColor": BLUE_DARK, "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2)", "textAlign": "center"}, visibility="{{ dataItem.stage < 2 }}", children=[text("تم الاستلام", "text-xs", WHITE, "var(--souq-weight-bold)")], events=run("click", "advance(dataItem.id, 2)")),
            div(styles={"flex": "1", "backgroundColor": BLUE_DARK, "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2)", "textAlign": "center"}, visibility="{{ dataItem.stage === 2 }}", children=[text("تم الفحص", "text-xs", WHITE, "var(--souq-weight-bold)")], events=run("click", "advance(dataItem.id, 3)")),
            div(styles={"flex": "1", "backgroundColor": GREEN, "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2)", "textAlign": "center"}, visibility="{{ dataItem.stage === 3 }}", children=[text("تم الاسترداد", "text-xs", WHITE, "var(--souq-weight-bold)")], events=run("click", "advance(dataItem.id, 4)")),
        ]),
    ],
)

admin_return_list = block(
    "Repeater",
    props={"data": "{{ items }}", "dataKey": "id", "emptyStateMessage": "لا توجد طلبات إرجاع"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
    slots={"default": {"slotName": "default", "slotContent": [admin_return_row]}},
)

admin_returns_tree = admin_shell(
    [admin_header("مراجعة المرتجعات"), page([admin_return_list])],
    active="returns",
)

admin_returns_script = """import { computed } from "vue"
import { returnRequests, updateReturnStatus } from "@app/store.js"

export default function setup() {
	const stageLabels = { 1: 'طلب مقدم', 2: 'جاري الاستلام', 3: 'تم الفحص', 4: 'تم الاسترداد' }
	const items = computed(() => returnRequests.map((item) => ({ ...item, stageLabel: stageLabels[Number(item.stage)] || 'قيد المراجعة' })))
	return { items, advance }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/admin_returns_page.json",
    admin_returns_tree,
    admin_returns_script,
    "Admin Returns",
    "/admin/returns",
    "مراجعة المرتجعات",
)
print("admin suite pages json written")
