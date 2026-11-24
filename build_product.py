from common import *

HEADER = div(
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
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "10px"},
            children=[
                icon("lucide-arrow-right", TEXT, {"fontSize": "22px"}),
                text("تفاصيل المنتج", "text-base", TEXT, "700"),
            ],
        ),
        icon("lucide-shopping-bag", TEXT, {"fontSize": "22px"}),
    ],
)

floating = div(
    styles={
        "position": "absolute",
        "top": "76px",
        "left": "10px",
        "display": "none",
        "flexDirection": "column",
        "gap": "8px",
        "zIndex": "5",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={
                "width": "36px",
                "height": "36px",
                "borderRadius": "9999px",
                "backgroundColor": WHITE,
                "border": "1px solid " + BORDER,
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[icon("lucide-share-2", MUTED, {"fontSize": "18px"})],
        ),
        div(
            styles={
                "width": "36px",
                "height": "36px",
                "borderRadius": "9999px",
                "backgroundColor": WHITE,
                "border": "1px solid " + BORDER,
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[icon("lucide-refresh-cw", MUTED, {"fontSize": "18px"})],
        ),
    ],
)

image_area = div(
    styles={
        "height": "460px",
        "backgroundColor": "#ECEFF1",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "position": "relative",
        "borderRadius": "16px",
    },
    mobile={"height": "300px", "borderRadius": "0px"},
    children=[
        icon("lucide-smartphone", "#546E7A", {"fontSize": "110px"}),
        div(
            styles={
                "position": "absolute",
                "bottom": "12px",
                "display": "flex",
                "gap": "6px",
            },
            children=[
                div(
                    styles={
                        "width": "6px",
                        "height": "6px",
                        "borderRadius": "9999px",
                        "backgroundColor": "#B0BEC5",
                    }
                ),
                div(
                    styles={
                        "width": "6px",
                        "height": "6px",
                        "borderRadius": "9999px",
                        "backgroundColor": "#B0BEC5",
                    }
                ),
                div(
                    styles={
                        "width": "18px",
                        "height": "6px",
                        "borderRadius": "9999px",
                        "backgroundColor": BLUE_DARK,
                    }
                ),
                div(
                    styles={
                        "width": "6px",
                        "height": "6px",
                        "borderRadius": "9999px",
                        "backgroundColor": "#B0BEC5",
                    }
                ),
            ],
        ),
    ],
)

breadcrumb = text("الإلكترونيات  /  هواتف  /  سامسونج", "text-2xs", MUTED)

title = text(
    "سامسونج جالاكسي S24 Ultra - هاتف",
    "text-xl",
    TEXT,
    "700",
    "h1",
    {"marginTop": "4px"},
)

vendor_line = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "6px",
        "marginTop": "6px",
    },
    children=[
        text("سامسونج", "text-sm", GREEN, "700"),
        icon("lucide-badge-check", GREEN, {"fontSize": "14px"}),
        text("• {{ product.reviews }} تقييم ({{ product.rating }} ★)", "text-xs", MUTED),
    ],
)

review_link = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "6px",
        "marginTop": "8px",
    },
    children=[
        icon("lucide-pen-line", BLUE_DARK, {"fontSize": "15px"}),
        text("اكتب تقييماً وشارك تجربتك", "text-xs", BLUE_DARK, "700"),
    ],
    events=run("click", "router.push('/review/s24-ultra')"),
)

price_row = div(
    styles={
        "display": "flex",
        "alignItems": "baseline",
        "gap": "8px",
        "marginTop": "10px",
    },
    children=[
        text("150,000 ر.ي", "text-2xl", TEXT, "700"),
        text(
            "172,000 ر.ي", "text-sm", LIGHT, styles={"textDecoration": "line-through"}
        ),
        div(
            styles={
                "backgroundColor": "#FFEBEE",
                "borderRadius": "4px",
                "padding": "2px 6px",
            },
            children=[text("خصم 45%", "text-xs", RED, "700")],
        ),
    ],
)

tax_note = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "6px",
        "marginTop": "6px",
    },
    children=[
        icon("lucide-info", MUTED, {"fontSize": "14px"}),
        text("شامل الضريبة • توصيل مجاني متاح", "text-xs", MUTED),
    ],
)

guarantee = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "10px",
        "backgroundColor": "#E8F5E9",
        "borderRadius": "12px",
        "padding": "12px",
        "marginTop": "14px",
    },
    children=[
        icon("lucide-shield-check", GREEN, {"fontSize": "22px"}),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
            children=[
                text("ضمان لك ولا للبيع", "text-sm", "#1B5E20", "700"),
                text("استرداد كامل إن لم يطابق المنتج الوصف", "text-xs", "#2E7D32"),
            ],
        ),
    ],
)

store_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "10px",
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "10px",
        "marginTop": "12px",
    },
    children=[
        div(
            styles={
                "width": "40px",
                "height": "40px",
                "borderRadius": "9999px",
                "backgroundColor": BLUE_DARK,
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[text("س", "text-base", WHITE, "700")],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "2px",
                "flex": "1",
            },
            children=[
                text("متجر سامسونج الرسمي", "text-sm", TEXT, "700"),
                text("تقييم المتجر 4.8 ★ • 1,420 تقييم", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "border": "1px solid " + BORDER,
                "borderRadius": "8px",
                "padding": "6px 10px",
            },
            children=[text("زيارة المتجر", "text-xs", BLUE_DARK, "700")],
        ),
    ],
)


def chooser(label, value, options, kind="box"):
    opts = []
    for opt in options:
        selected = opt == value
        if kind == "circle":
            st = {
                "width": "36px",
                "height": "36px",
                "borderRadius": "9999px",
                "backgroundColor": opt,
                "border": "3px solid " + (BLUE_DARK if selected else BORDER),
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            }
            opts.append(
                div(
                    styles=st,
                    children=[icon("lucide-check", WHITE, {"fontSize": "16px"})]
                    if selected
                    else [],
                )
            )
        else:
            st = {
                "padding": "8px 14px",
                "borderRadius": "8px",
                "backgroundColor": BLUE_DARK if selected else WHITE,
                "border": "1px solid " + (BLUE_DARK if selected else BORDER),
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            }
            opts.append(
                div(
                    styles=st,
                    children=[text(opt, "text-xs", WHITE if selected else TEXT, "700")],
                )
            )

    return div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "gap": "8px",
            "marginTop": "14px",
        },
        children=[
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "6px"},
                children=[
                    text(label, "text-sm", TEXT, "700"),
                    text(value, "text-sm", MUTED),
                ],
            ),
            div(
                styles={"display": "flex", "gap": "8px", "flexWrap": "wrap"},
                children=opts,
            ),
        ],
    )


quantity = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "10px",
        "marginTop": "14px",
    },
    children=[
        text("الكمية", "text-sm", TEXT, "700"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "12px",
                "border": "1px solid " + BORDER,
                "borderRadius": "8px",
                "padding": "4px 10px",
            },
            children=[
                text("+", "text-base", BLUE_DARK, "700"),
                text("1", "text-sm", TEXT, "700"),
                text("−", "text-base", BLUE_DARK, "700"),
            ],
        ),
        text("3 قطع متوفرة", "text-xs", MUTED),
    ],
)

info_tiles = div(
    styles={"display": "flex", "gap": "8px", "marginTop": "14px"},
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "8px",
                "flex": "1",
                "backgroundColor": BG,
                "borderRadius": "8px",
                "padding": "10px",
            },
            children=[
                icon("lucide-shield", BLUE_DARK, {"fontSize": "18px"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
                    children=[
                        text("ضمان محلي", "text-xs", TEXT, "700"),
                        text("لمدة سنة", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "8px",
                "flex": "1",
                "backgroundColor": BG,
                "borderRadius": "8px",
                "padding": "10px",
            },
            children=[
                icon("lucide-rotate-ccw", BLUE_DARK, {"fontSize": "18px"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
                    children=[
                        text("إرجاع مجاني", "text-xs", TEXT, "700"),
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
                "gap": "8px",
                "padding": "8px",
                "borderBottom": "1px solid " + BORDER,
            },
            children=[
                text(value, "text-xs", TEXT, "600"),
                text(label, "text-xs", MUTED),
            ],
        )
    )

description = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "marginTop": "18px",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("تفاصيل المنتج", "text-base", TEXT, "700"),
                text("عرض الكل ←", "text-xs", BLUE_DARK, "600"),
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
            "gap": "6px",
            "border": "1px solid " + BORDER,
            "borderRadius": "12px",
            "overflow": "hidden",
        },
        children=[
            div(
                styles={
                    "height": "100px",
                    "backgroundColor": tone,
                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",
                },
                children=[icon(ic, "#546E7A", {"fontSize": "36px"})],
            ),
            div(
                styles={
                    "padding": "8px",
                    "display": "flex",
                    "flexDirection": "column",
                    "gap": "4px",
                },
                children=[
                    text(name, "text-xs", TEXT, "700"),
                    text(price, "text-sm", BLUE_DARK, "700"),
                ],
            ),
        ],
    )


related_cards = [
    related_card(
        "سماعات Galaxy Buds3 Pro", "48,000 ر.ي", "lucide-headphones", "#E3F2FD"
    ),
    related_card(
        "شاحن سامسونج 45W الأصلي", "12,500 ر.ي", "lucide-battery-charging", "#FFF3E0"
    ),
    related_card("ساعة سامسونج Galaxy Watch", "89,000 ر.ي", "lucide-watch", "#E8F5E9"),
]
saved_review_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "5px",
        "border": "1px solid " + BORDER,
        "borderRadius": "10px",
        "padding": "10px",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("★ {{ dataItem.rating }}/5", "text-sm", ORANGE, "700"),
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
                text("{{ dataItem.tagLabels }}", "text-2xs", BLUE_DARK, "700")
            ],
        ),
    ],
)

saved_reviews = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "marginTop": "18px",
    },
    children=[
        text("تقييمات المتسوقين", "text-base", TEXT, "700"),
        block(
            "Repeater",
            props={
                "data": "{{ savedReviews }}",
                "dataKey": "id",
                "emptyStateMessage": "لا توجد تقييمات محفوظة بعد",
            },
            styles={"display": "flex", "flexDirection": "column", "gap": "8px"},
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
        "gap": "12px",
        "marginTop": "18px",
    },
    children=[
        text("المنتجات التي قد تعجبك", "text-base", TEXT, "700"),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
                "gap": "12px",
            },
            mobile={"gridTemplateColumns": "repeat(2, minmax(0,1fr))", "gap": "8px"},
            children=related_cards,
        ),
    ],
)

content = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "4px",
        "padding": "24px 0px",
        "maxWidth": "1000px",
        "width": "100%",
        "margin": "0px auto",
    },
    mobile={"padding": "16px", "maxWidth": "none"},
    children=[
        breadcrumb,
        title,
        vendor_line,
        review_link,
        price_row,
        tax_note,
        guarantee,
        store_row,
        chooser("اللون", "أسود", ["#212121", "#546E7A", "#B0BEC5"], "circle"),
        chooser("الحجم", "256GB", ["128GB", "256GB", "512GB"]),
        quantity,
        info_tiles,
        description,
        saved_reviews,
        related,
    ],
)

bottom = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "10px",
        "backgroundColor": WHITE,
        "borderTop": "1px solid " + BORDER,
        "padding": "10px 12px",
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
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "width": "32px",
                "height": "32px",
            },
            children=[
                icon(
                    "lucide-heart",
                    "{{ isWishlisted('s24-ultra') ? '#F44336' : '#757575' }}",
                    {"fontSize": "22px"},
                )
            ],
            events=run("click", "toggleWishlist('s24-ultra')"),
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "width": "32px",
                "height": "32px",
            },
            children=[icon("lucide-message-circle", MUTED, {"fontSize": "22px"})],
            events=run("click", "router.push('/review/s24-ultra')"),
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
            children=[
                text("150,000 ر.ي", "text-base", TEXT, "700"),
                text("شامل الضريبة", "text-2xs", MUTED),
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
            events=run("click", "addToCart(product)"),
        ),
    ],
)

tree = phone_shell([HEADER, floating, image_area, content, bottom], action_bar=True)

product_script = """import { computed } from "vue"
import { products } from "@app/data.js"
import { reviews, cartCount, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup({ route }) {
	const id = route.query?.id || "s24-ultra"
	const product = products.find((item) => item.id === id) || products[0]
	const savedReviews = computed(() => reviews.filter((review) => review.productId === product.id))
	return { product, savedReviews, cartCount, addToCart, toggleWishlist, isWishlisted }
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
