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
                div(
                    styles={"display": "flex", "alignItems": "center", "padding": "4px"},
                    children=[icon("lucide-arrow-right", TEXT, {"fontSize": "22px"})],
                    events=run("click", "router.back()"),
                ),
                text("تفاصيل المنتج", "text-base", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "padding": "4px"},
            children=[icon("lucide-shopping-bag", TEXT, {"fontSize": "22px"})],
            events=run("click", "router.push('/cart')"),
        ),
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
            events=run("click", "shareProduct()"),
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
            events=run("click", "resetProduct()"),
        ),
    ],
)

gallery_dots = div(
    styles={
        "position": "absolute",
        "bottom": "12px",
        "display": "flex",
        "gap": "6px",
    },
    children=[
        div(
            styles={
                "width": "{{ activeImage === " + str(i) + " ? '18px' : '6px' }}",
                "height": "6px",
                "borderRadius": "9999px",
                "backgroundColor": "{{ activeImage === " + str(i) + " ? 'var(--souq-primary)' : 'var(--souq-border-strong)' }}",
            },
            events=run("click", "activeImage.value = " + str(i)),
        )
        for i in range(4)
    ],
)

image_area = div(
    styles={
        "width": "50%",
        "height": "520px",
        "backgroundColor": "var(--souq-surface-alt)",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "position": "relative",
        "borderRadius": "16px",
        "flexShrink": 0,
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "height": "300px", "borderRadius": "0px"},
    children=[
        icon("{{ galleryIcon }}", "var(--souq-ink-muted)", {"fontSize": "110px"}),
        gallery_dots,
    ],
)

breadcrumb = div(
    styles={"display": "flex", "alignItems": "center", "gap": "4px", "marginTop": "4px"},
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

title = text("{{ product.name }}", "text-3xl", TEXT, "var(--souq-weight-bold)", "h1", {"marginTop": "4px", "lineHeight": "1.3"})

vendor_line = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "6px",
        "marginTop": "6px",
    },
    children=[
        text("{{ product.vendor }}", "text-sm", GREEN, "var(--souq-weight-bold)"),
        icon("lucide-badge-check", GREEN, {"fontSize": "14px"}),
        text("• {{ product.reviews }} تقييم ({{ product.rating }} ★)", "text-sm", MUTED),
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
        text("اكتب تقييماً وشارك تجربتك", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
    ],
    events=run("click", "router.push('/review/' + product.id)"),
)

price_row = div(
    styles={
        "display": "flex",
        "alignItems": "baseline",
        "gap": "8px",
        "marginTop": "10px",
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
                "borderRadius": "4px",
                "padding": "2px 6px",
            },
            children=[text("خصم {{ product.discount }}", "text-xs", RED, "var(--souq-weight-bold)")],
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
        text("شامل الضريبة • توصيل مجاني متاح", "text-sm", MUTED),
    ],
)

guarantee = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "10px",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "12px",
        "padding": "12px",
        "marginTop": "14px",
    },
    children=[
        icon("lucide-shield-check", GREEN, {"fontSize": "22px"}),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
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
            children=[text("س", "text-base", WHITE, "var(--souq-weight-bold)")],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "2px",
                "flex": "1",
            },
            children=[
                text("{{ product.vendor }}", "text-base", TEXT, "var(--souq-weight-bold)"),
                text("تقييم المتجر 4.8 ★ • 1,420 تقييم", "text-xs", MUTED),
            ],
        ),
        div(
            styles={
                "border": "1px solid " + BORDER,
                "borderRadius": "8px",
                "padding": "6px 10px",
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
                "width": "36px",
                "height": "36px",
                "borderRadius": "9999px",
                "backgroundColor": value,
                "border": "3px solid {{ " + selected + " ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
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
                            {"fontSize": "16px"},
                        )
                    ],
                    events=run("click", click),
                )
            )
        else:
            st = {
                "padding": "8px 14px",
                "borderRadius": "8px",
                "backgroundColor": "{{ " + selected + " ? 'var(--souq-primary)' : 'var(--souq-surface)' }}",
                "border": "1px solid {{ " + selected + " ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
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
            "gap": "8px",
            "marginTop": "14px",
        },
        children=[
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "6px"},
                children=[
                    text(label, "text-sm", TEXT, "var(--souq-weight-bold)"),
                    text("{{ " + selected_label + " }}", "text-sm", MUTED),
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
        text("الكمية", "text-base", TEXT, "var(--souq-weight-bold)"),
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
                div(
                    styles={"padding": "2px 4px"},
                    children=[text("+", "text-base", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "qty.value = Math.min(3, qty.value + 1)"),
                ),
                text("{{ qty }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                div(
                    styles={"padding": "2px 4px"},
                    children=[text("−", "text-base", BLUE_DARK, "var(--souq-weight-bold)")],
                    events=run("click", "qty.value = Math.max(1, qty.value - 1)"),
                ),
            ],
        ),
        text("3 قطع متوفرة", "text-sm", MUTED),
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
                "gap": "8px",
                "padding": "8px",
                "borderBottom": "1px solid " + BORDER,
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
                text("تفاصيل المنتج", "text-lg", TEXT, "var(--souq-weight-bold)"),
                div(
                    styles={"padding": "4px 2px"},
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
                children=[icon(ic, "var(--souq-ink-muted)", {"fontSize": "36px"})],
            ),
            div(
                styles={
                    "padding": "8px",
                    "display": "flex",
                    "flexDirection": "column",
                    "gap": "4px",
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
        "gap": "8px",
        "marginTop": "18px",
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
        text("المنتجات التي قد تعجبك", "text-lg", TEXT, "var(--souq-weight-bold)"),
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
        "flex": "1",
        "minWidth": "0",
    },
    mobile={"padding": "16px 16px 24px"},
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
        "gap": "24px",
        "width": "100%",
        "maxWidth": "1180px",
        "margin": "0px auto",
        "padding": "24px 0px",
    },
    mobile={
        "flexDirection": "column-reverse",
        "gap": "0px",
        "padding": "0px",
        "margin": "0px",
        "maxWidth": "none",
    },
    children=[content, image_area],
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
                    "{{ isWishlisted(product.id) ? 'var(--souq-danger-bright)' : 'var(--souq-ink-subtle)' }}",
                    {"fontSize": "22px"},
                )
            ],
            events=run("click", "toggleWishlist(product.id)"),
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
            events=run("click", "router.push('/review/' + product.id)"),
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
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
