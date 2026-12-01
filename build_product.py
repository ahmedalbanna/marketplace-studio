from common import *

HEADER = div(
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
                    styles={"display": "flex", "alignItems": "center", "padding": "var(--souq-space-1)"},
                    children=[icon("lucide-arrow-right", TEXT, {"fontSize": "var(--souq-icon-22)"})],
                    events=run("click", "router.back()"),
                ),
                text("تفاصيل المنتج", "text-base", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "padding": "var(--souq-space-1)"},
            children=[icon("lucide-shopping-bag", TEXT, {"fontSize": "var(--souq-icon-22)"})],
            events=run("click", "router.push('/cart')"),
        ),
    ],
)

floating = div(
    styles={
        "position": "absolute",
        "top": "var(--souq-size-76)",
        "left": "var(--souq-size-10)",
        "display": "none",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "zIndex": "5",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={
                "width": "var(--souq-size-36)",
                "height": "var(--souq-size-36)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[icon("lucide-share-2", MUTED, {"fontSize": "var(--souq-icon-18)"})],
            events=run("click", "shareProduct()"),
        ),
        div(
            styles={
                "width": "var(--souq-size-36)",
                "height": "var(--souq-size-36)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[icon("lucide-refresh-cw", MUTED, {"fontSize": "var(--souq-icon-18)"})],
            events=run("click", "resetProduct()"),
        ),
    ],
)

gallery_dots = div(
    styles={
        "position": "absolute",
        "bottom": "var(--souq-size-12)",
        "display": "flex",
        "gap": "var(--souq-space-2)",
    },
    children=[
        div(
            styles={
                "width": "{{ activeImage === " + str(i) + " ? 'var(--souq-size-18)' : 'var(--souq-size-6)' }}",
                "height": "var(--souq-size-6)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": "{{ activeImage === " + str(i) + " ? 'var(--souq-border-active-color)' : 'var(--souq-border-strong)' }}",
            },
            events=run("click", "activeImage.value = " + str(i)),
        )
        for i in range(4)
    ],
)

image_area = div(
    styles={
        "width": "50%",
        "height": "var(--souq-size-520)",
        "backgroundColor": "var(--souq-surface-alt)",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "position": "relative",
        "borderRadius": "var(--souq-radius-4xl)",
        "flexShrink": 0,
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "height": "var(--souq-size-300)", "borderRadius": "var(--souq-radius-none)"},
    children=[
        icon("{{ galleryIcon }}", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-110)"}),
        gallery_dots,
    ],
)

breadcrumb = div(
    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)", "marginTop": "var(--souq-space-1)"},
    mobile={"display": "flex"},
    children=[
        text("الإلكترونيات", "text-xs", MUTED),
        text("/", "text-xs", LIGHT),
        text("هواتف", "text-xs", MUTED),
        text("/", "text-xs", LIGHT),
        text("سامسونج", "text-xs", BLUE_DARK, "var(--souq-weight-medium)"),
    ],
    events=run("click", "router.push('/explore')"),
)

title = text("{{ product.name }}", "text-3xl", TEXT, "var(--souq-weight-bold)", "h1", {"marginTop": "var(--souq-space-1)", "lineHeight": "1.3"})

vendor_line = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "marginTop": "var(--souq-space-2)",
    },
    children=[
        text("{{ product.vendor }}", "text-sm", GREEN, "var(--souq-weight-bold)"),
        icon("lucide-badge-check", GREEN, {"fontSize": "var(--souq-icon-14)"}),
        text("• {{ product.reviews }} تقييم ({{ product.rating }} ★)", "text-sm", MUTED),
    ],
)

review_link = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "marginTop": "var(--souq-space-2)",
    },
    children=[
        icon("lucide-pen-line", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
        text("اكتب تقييماً وشارك تجربتك", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
    ],
    events=run("click", "router.push('/review/' + product.id)"),
)

price_row = div(
    styles={
        "display": "flex",
        "alignItems": "baseline",
        "gap": "var(--souq-space-2)",
        "marginTop": "var(--souq-space-3)",
    },
    children=[
        text("{{ unitPriceLabel }} ر.ي", "text-3xl", TEXT, "var(--souq-weight-bold)"),
        text(
            "{{ oldPriceLabel }}",
            "text-sm",
            LIGHT,
            styles={"textDecoration": "line-through"},
        ),
        div(
            styles={
                "backgroundColor": "var(--souq-danger-soft)",
                "borderRadius": "var(--souq-radius-xs)",
                "padding": "var(--souq-space-1) var(--souq-space-2)",
            },
        classes=["souq-badge", "souq-badge--error"],
            children=[text("خصم {{ product.discount }}", "text-xs", RED, "var(--souq-weight-bold)")],
        ),
    ],
)

tax_note = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "marginTop": "var(--souq-space-2)",
    },
    children=[
        icon("lucide-info", MUTED, {"fontSize": "var(--souq-icon-14)"}),
        text("شامل الضريبة • توصيل مجاني متاح", "text-sm", MUTED),
    ],
)

guarantee = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
        "marginTop": "var(--souq-space-4)",
    },
    children=[
        icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-22)"}),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("ضمان لك ولا للبيع", "text-sm", "var(--souq-success-dark)", "var(--souq-weight-bold)"),
                text("استرداد كامل إن لم يطابق المنتج الوصف", "text-sm", "var(--souq-success)"),
            ],
        ),
    ],
)

store_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
        "marginTop": "var(--souq-space-3)",
    },
    children=[
        div(
            styles={
                "width": "var(--souq-size-40)",
                "height": "var(--souq-size-40)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": BLUE_DARK,
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[text("س", "text-base", WHITE, "var(--souq-weight-bold)")],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                text("{{ product.vendor }}", "text-base", TEXT, "var(--souq-weight-bold)"),
                text("تقييم المتجر 4.8 ★ • 1,420 تقييم", "text-xs", MUTED),
            ],
        ),
        div(
            styles={
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[text("زيارة المتجر", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")],
            events=run("click", "router.push('/store')"),
        ),
    ],
)


def chooser(label, selected_label, options, kind, state):
    opts = []
    for value, opt_label in options:
        selected = state + ".value === '" + value + "'"
        click = state + ".value = '" + value + "'"
        if kind == "circle":
            st = {
                "width": "var(--souq-size-36)",
                "height": "var(--souq-size-36)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": value,
                "border": "var(--souq-border-width-3) var(--souq-border-pattern-solid) {{ " + selected + " ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            }
            opts.append(
                div(
                    styles=st,
                    children=[
                        icon(
                            "lucide-check",
                            "{{ " + selected + " ? 'var(--souq-surface)' : 'transparent' }}",
                            {"fontSize": "var(--souq-icon-16)"},
                        )
                    ],
                    events=run("click", click),
                )
            )
        else:
            st = {
                "padding": "var(--souq-space-2) var(--souq-space-4)",
                "borderRadius": "var(--souq-radius-md)",
                "backgroundColor": "{{ " + selected + " ? 'var(--souq-border-active-color)' : 'var(--souq-surface)' }}",
                "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ " + selected + " ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            }
            opts.append(
                div(
                    styles=st,
                    children=[
                        text(
                            opt_label,
                            "text-xs",
                            "{{ " + selected + " ? 'var(--souq-surface)' : 'var(--souq-ink)' }}",
                            "var(--souq-weight-bold)",
                        )
                    ],
                    events=run("click", click),
                )
            )

    return div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "gap": "var(--souq-space-2)",
            "marginTop": "var(--souq-space-4)",
        },
        children=[
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                children=[
                    text(label, "text-sm", TEXT, "var(--souq-weight-bold)"),
                    text("{{ " + selected_label + " }}", "text-sm", MUTED),
                ],
            ),
            div(
                styles={"display": "flex", "gap": "var(--souq-space-2)", "flexWrap": "wrap"},
                children=opts,
            ),
        ],
    )


quantity = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "marginTop": "var(--souq-space-4)",
    },
    children=[
        text("الكمية", "text-base", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-3)",
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-1) var(--souq-space-3)",
            },
            children=[
                div(
                    styles={"padding": "var(--souq-space-1) var(--souq-space-1)"},
                    children=[text("+", "text-base", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "qty.value = Math.min(3, qty.value + 1)"),
                ),
                text("{{ qty }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                div(
                    styles={"padding": "var(--souq-space-1) var(--souq-space-1)"},
                    children=[text("−", "text-base", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "qty.value = Math.max(1, qty.value - 1)"),
                ),
            ],
        ),
        text("3 قطع متوفرة", "text-sm", MUTED),
    ],
)

info_tiles = div(
    styles={"display": "flex", "gap": "var(--souq-space-2)", "marginTop": "var(--souq-space-4)"},
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "flex": "1",
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                icon("lucide-shield", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("ضمان محلي", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        text("لمدة سنة", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "flex": "1",
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                icon("lucide-rotate-ccw", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("إرجاع مجاني", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        text("خلال 12 يوماً", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
    ],
)

specs = []
for label, value in [
    ("المعالج", "Snapdragon 8 Gen 3"),
    ("الشاشة", "6.8 بوصة Dynamic AMOLED"),
    ("الكاميرا", "200 MP + 12 MP + 10 MP"),
    ("البطارية", "5000 مللي أمبير"),
    ("المقاومة للماء", "IP68"),
]:
    specs.append(
        div(
            styles={
                "display": "flex",
                "justifyContent": "space-between",
                "gap": "var(--souq-space-2)",
                "padding": "var(--souq-space-2)",
                "borderBottom": "var(--souq-border-hairline)",
            },
            children=[
                text(value, "text-sm", TEXT, "var(--souq-weight-medium)"),
                text(label, "text-sm", MUTED),
            ],
        )
    )

description = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "marginTop": "var(--souq-space-5)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("تفاصيل المنتج", "text-lg", TEXT, "var(--souq-weight-bold)"),
                div(
                    styles={"padding": "var(--souq-space-1) var(--souq-space-1)"},
                    children=[text("عرض الكل ←", "text-sm", BLUE_DARK, "var(--souq-weight-medium)")],
                    events=run("click", "router.push('/explore')"),
                ),
            ],
        ),
        text(
            "هاتف سامسونج جالاكسي S24 Ultra بمعالج Snapdragon 8 Gen 3 وكاميرا 200 ميجابكسل وشاشة AMOLED بمعدل تحديث 120Hz.",
            "text-xs",
            MUTED,
            tag="p",
            styles={"lineHeight": "1.7"},
        ),
        *specs,
    ],
)


def related_card(name, price, ic, tone):
    return div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "gap": "var(--souq-space-2)",
            "border": "var(--souq-border-hairline)",
            "borderRadius": "var(--souq-radius-2xl)",
            "overflow": "hidden",
        },
        children=[
            div(
                styles={
                    "height": "var(--souq-size-100)",
                    "backgroundColor": tone,
                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",
                },
                children=[icon(ic, "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-36)"})],
            ),
            div(
                styles={
                    "padding": "var(--souq-space-2)",
                    "display": "flex",
                    "flexDirection": "column",
                    "gap": "var(--souq-space-1)",
                },
                children=[
                    text(name, "text-sm", TEXT, "var(--souq-weight-bold)"),
                    text(price, "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                ],
            ),
        ],
        events=run("click", "router.push('/explore')"),
    )


related_cards = [
    related_card(
        "سماعات Galaxy Buds3 Pro", "48,000 ر.ي", "lucide-headphones", "var(--souq-primary-soft)"
    ),
    related_card(
        "شاحن سامسونج 45W الأصلي", "12,500 ر.ي", "lucide-battery-charging", "var(--souq-warning-soft)"
    ),
    related_card("ساعة سامسونج Galaxy Watch", "89,000 ر.ي", "lucide-watch", "var(--souq-success-soft)"),
]
saved_review_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-1)",
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-xl)",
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
                text("★ {{ dataItem.rating }}/5", "text-sm", ORANGE, "var(--souq-weight-bold)"),
                text("{{ dataItem.date }}", "text-2xs", MUTED),
            ],
        ),
        text(
            "{{ dataItem.text }}",
            "text-xs",
            TEXT,
            tag="p",
            styles={"lineHeight": "1.6"},
        ),
        div(
            visibility="{{ !!dataItem.tagLabels }}",
            children=[
                text("{{ dataItem.tagLabels }}", "text-2xs", BLUE_DARK, "var(--souq-weight-bold)")
            ],
        ),
    ],
)

saved_reviews = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "marginTop": "var(--souq-space-5)",
    },
    children=[
        text("تقييمات المتسوقين", "text-lg", TEXT, "var(--souq-weight-bold)"),
        block(
            "Repeater",
            props={
                "data": "{{ savedReviews }}",
                "dataKey": "id",
                "emptyStateMessage": "لا توجد تقييمات محفوظة بعد",
            },
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            slots={
                "default": {
                    "slotName": "default",
                    "slotContent": [saved_review_card],
                }
            },
        ),
    ],
)

related = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "marginTop": "var(--souq-space-5)",
    },
    children=[
        text("المنتجات التي قد تعجبك", "text-lg", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
                "gap": "var(--souq-space-3)",
            },
            mobile={"gridTemplateColumns": "repeat(2, minmax(0,1fr))", "gap": "var(--souq-space-2)"},
            children=related_cards,
        ),
    ],
)

content = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-1)",
        "flex": "1",
        "minWidth": "0",
    },
    mobile={"padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-6)"},
    children=[
        breadcrumb,
        title,
        vendor_line,
        review_link,
        price_row,
        tax_note,
        guarantee,
        store_row,
        chooser(
            "اللون",
            "selectedColorName",
            [("var(--souq-ink)", "أسود"), ("var(--souq-ink-muted)", "رمادي"), ("var(--souq-border-strong)", "فضي")],
            "circle",
            "selectedColor",
        ),
        chooser(
            "الحجم",
            "selectedSize",
            [("128GB", "128GB"), ("256GB", "256GB"), ("512GB", "512GB")],
            "box",
            "selectedSize",
        ),
        quantity,
        info_tiles,
        description,
        saved_reviews,
        related,
    ],
)

product_main = div(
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
    mobile={
        "flexDirection": "column-reverse",
        "gap": "var(--souq-space-0)",
        "padding": "var(--souq-space-0)",
        "margin": "var(--souq-space-0)",
        "maxWidth": "none",
    },
    children=[content, image_area],
)

bottom = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "borderTop": "var(--souq-border-hairline)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
        "position": "sticky",
        "bottom": "0",
        "zIndex": "10",
    },
    mobile={
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "var(--souq-size-67)",
        "zIndex": "9",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "width": "var(--souq-size-32)",
                "height": "var(--souq-size-32)",
            },
            children=[
                icon(
                    "lucide-heart",
                    "{{ isWishlisted(product.id) ? 'var(--souq-danger-bright)' : 'var(--souq-ink-subtle)' }}",
                    {"fontSize": "var(--souq-icon-22)"},
                )
            ],
            events=run("click", "toggleWishlist(product.id)"),
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "width": "var(--souq-size-32)",
                "height": "var(--souq-size-32)",
            },
            children=[icon("lucide-message-circle", MUTED, {"fontSize": "var(--souq-icon-22)"})],
            events=run("click", "router.push('/review/' + product.id)"),
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("{{ totalLabel }} ر.ي", "text-lg", TEXT, "var(--souq-weight-bold)"),
                text("{{ cartFeedback || 'شامل الضريبة' }}", "text-2xs", GREEN, "var(--souq-weight-bold)"),
            ],
        ),
        block(
            "Button",
            props={
                "label": "أضف للسلة",
                "variant": "solid",
                "theme": "blue",
                "size": "md",
            },
            styles={"flex": "1"},
            events=run("click", "addToCartCurrent()"),
        ),
    ],
)

tree = phone_shell([HEADER, floating, product_main, bottom], action_bar=True)

product_script = """import { ref, computed } from "vue"
import { products, formatPrice } from "@app/data.js"
import { reviews, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup({ route }) {
	const id = route.query?.id || "s24-ultra"
	const product = products.find((item) => item.id === id) || products[0]
	const selectedColor = ref("var(--souq-ink)")
	const selectedSize = ref("256GB")
	const qty = ref(1)
	const activeImage = ref(0)
	const cartFeedback = ref("")
	const colorNames = {
		'var(--souq-ink)': 'أسود',
		'var(--souq-ink-muted)': 'رمادي',
		'var(--souq-border-strong)': 'فضي',
	}
	const galleryIcons = [
		'lucide-smartphone',
		'lucide-camera',
		'lucide-headphones',
		'lucide-tablet',
	]
	const savedReviews = computed(() => reviews.filter((review) => review.productId === product.id))
	const selectedColorName = computed(() => colorNames[selectedColor.value] || selectedColor.value)
	const unitPriceLabel = computed(() => formatPrice(product.price))
	const oldPriceLabel = computed(() => product.oldPrice ? formatPrice(product.oldPrice) + " ر.ي" : "لا يوجد")
	const totalLabel = computed(() => formatPrice(Number(product.price || 0) * qty.value))
	const galleryIcon = computed(() => galleryIcons[activeImage.value] || 'lucide-smartphone')

	function notify(message) {
		cartFeedback.value = message
		setTimeout(() => { cartFeedback.value = "" }, 2200)
	}
	function addToCartCurrent() {
		const variant = selectedSize.value + " • " + selectedColorName.value
		addToCart(product, qty.value, variant)
		notify("تمت الإضافة للسلة")
	}
	async function shareProduct() {
		const url = window.location.href
		try {
			if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(url)
			notify("تم نسخ رابط المنتج")
		} catch (error) {
			notify("رابط المنتج جاهز للمشاركة")
		}
	}
	function resetProduct() {
		selectedColor.value = "var(--souq-ink)"
		selectedSize.value = "256GB"
		qty.value = 1
		activeImage.value = 0
		notify("تمت إعادة ضبط الاختيارات")
	}

	return {
		product, selectedColor, selectedSize, qty, activeImage, cartFeedback,
		selectedColorName, unitPriceLabel, oldPriceLabel, totalLabel, galleryIcon,
		savedReviews, addToCartCurrent, shareProduct, resetProduct,
		toggleWishlist, isWishlisted,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/product_page.json",
    tree,
    product_script,
    "Product Details",
    "/product",
    "تفاصيل المنتج",
)
print("product page json written")
