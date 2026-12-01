from common import *


def runstop(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}


# ---------------- Public store profile ----------------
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
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "padding": "4px",
                    },
                    children=[icon("lucide-arrow-right", TEXT, {"fontSize": "22px"})],
                    events=run("click", "router.back()"),
                ),
                text("صفحة المتجر", "text-lg", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "12px"},
            children=[
                icon("lucide-share-2", TEXT, {"fontSize": "21px"}),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "width": "30px",
                        "height": "30px",
                    },
                    children=[icon("lucide-shopping-bag", TEXT, {"fontSize": "21px"})],
                    events=run("click", "router.push('/cart')"),
                ),
            ],
        ),
    ],
)

store_chip = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "2px",
        "flexShrink": "0",
        "minWidth": "150px",
        "padding": "9px 11px",
        "borderRadius": "10px",
        "backgroundColor": "{{ activeStoreId === dataItem.id ? 'var(--souq-primary)' : 'var(--souq-surface)' }}",
        "border": "1px solid {{ activeStoreId === dataItem.id ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
    },
    children=[
        text(
            "{{ dataItem.name }}",
            "text-xs",
            "{{ activeStoreId === dataItem.id ? 'var(--souq-surface)' : 'var(--souq-ink)' }}",
            "var(--souq-weight-bold)",
        ),
        text(
            "★ {{ dataItem.rating }} • {{ dataItem.category }}",
            "text-2xs",
            "{{ activeStoreId === dataItem.id ? 'var(--souq-primary-soft)' : 'var(--souq-ink-subtle)' }}",
        ),
    ],
    events=run("click", "selectStore(dataItem.id)"),
)

store_selector = block(
    "Repeater",
    props={"data": "{{ stores }}", "dataKey": "id"},
    styles={
        "display": "flex",
        "gap": "8px",
        "overflowX": "auto",
        "padding": "16px 16px 12px",
    },
    slots={"default": {"slotName": "default", "slotContent": [store_chip]}},
)

hero_avatar = div(
    styles={
        "width": "72px",
        "height": "72px",
        "borderRadius": "18px",
        "backgroundColor": "{{ activeStore.tone }}",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "flexShrink": "0",
    },
    children=[text("{{ activeStore.letter }}", "text-2xl", WHITE, "var(--souq-weight-bold)")],
)

hero_actions = div(
    styles={"display": "flex", "gap": "8px", "alignItems": "center", "flexWrap": "wrap"},
    children=[
        div(
            styles={
                "backgroundColor": "{{ following ? 'var(--souq-surface)' : 'var(--souq-primary-light)' }}",
                "borderRadius": "8px",
                "padding": "9px 14px",
            },
            children=[
                text(
                    "{{ following ? 'متابَع ✓' : 'متابعة المتجر' }}",
                    "text-sm",
                    "{{ following ? 'var(--souq-primary-dark)' : 'var(--souq-surface)' }}",
                    "var(--souq-weight-bold)",
                )
            ],
            events=run("click", "toggleFollow()"),
        ),
        div(
            styles={
                "backgroundColor": "rgba(255,255,255,0.14)",
                "borderRadius": "8px",
                "padding": "9px 14px",
            },
            children=[text("مشاركة", "text-sm", WHITE, "var(--souq-weight-bold)")],
            events=run("click", "shareStore()"),
        ),
    ],
)

store_hero = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "16px",
        "backgroundColor": "var(--souq-primary-dark)",
        "borderRadius": "16px",
        "padding": "20px",
        "margin": "0px 16px",
    },
    mobile={
        "flexDirection": "column",
        "alignItems": "flex-start",
        "padding": "18px",
    },
    children=[
        hero_avatar,
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "6px",
                "flex": "1",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "7px"},
                    children=[
                        text("{{ activeStore.name }}", "text-2xl", WHITE, "var(--souq-weight-bold)", "h1"),
                        div(
                            visibility="{{ activeStore.verified }}",
                            styles={
                                "backgroundColor": "var(--souq-success-bright)",
                                "borderRadius": "9999px",
                                "padding": "2px 8px",
                            },
                            children=[text("موثق", "text-2xs", WHITE, "var(--souq-weight-bold)")],
                        ),
                    ],
                ),
                text(
                    "{{ activeStore.category }} • صنعاء، اليمن",
                    "text-sm",
                    "var(--souq-primary-soft)",
                ),
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "8px"},
                    children=[
                        text("★ {{ activeStore.rating }}", "text-base", WHITE, "var(--souq-weight-bold)"),
                        text(
                            "• {{ reviewsCount }} تقييم من المشترين",
                            "text-sm",
                            "var(--souq-primary-soft)",
                        ),
                    ],
                ),
                hero_actions,
            ],
        ),
    ],
)

store_stat_values = []
for value, label, color in [
    ("{{ productsCount }}", "منتج منشور", WHITE),
    ("★ {{ activeStore.rating }}", "تقييم المتجر", WHITE),
    ("{{ reviewsCount }}", "إجمالي التقييمات", WHITE),
]:
    store_stat_values.append(
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "3px",
                "flex": "1",
            },
            children=[
                text(value, "text-base", color, "var(--souq-weight-bold)"),
                text(label, "text-2xs", "var(--souq-primary-soft)"),
            ],
        )
    )

store_stats = div(
    styles={
        "display": "flex",
        "gap": "10px",
        "backgroundColor": "var(--souq-primary-dark)",
        "borderRadius": "0px 0px 12px 12px",
        "padding": "12px 20px",
        "margin": "-12px 16px 14px",
    },
    children=store_stat_values,
)


def section_title(label, action=None, script=None):
    kids = [text(label, "text-lg", TEXT, "var(--souq-weight-bold)")]
    if action:
        kids.append(text(action, "text-sm", BLUE_DARK, "var(--souq-weight-medium)"))
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "space-between",
            "padding": "8px 0px",
        },
        children=kids,
        events=run("click", script) if script else None,
    )


store_product_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "backgroundColor": WHITE,
        "overflow": "hidden",
    },
    events=run("click", "router.push('/product?id=' + dataItem.id)"),
    children=[
        div(
            styles={
                "height": "120px",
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
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "42px"},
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
                            {"fontSize": "15px"},
                        )
                    ],
                    events=runstop("click.stop", "toggleWishlist(dataItem.id)"),
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "5px",
                "padding": "10px",
            },
            children=[
                text("{{ dataItem.subcategory }}", "text-xs", MUTED),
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
                        icon("lucide-star", ORANGE, {"fontSize": "13px"}),
                        text(
                            "{{ dataItem.rating }} ({{ dataItem.reviews }})",
                            "text-xs",
                            MUTED,
                        ),
                    ],
                ),
                text("{{ dataItem.priceLabel }} ر.ي", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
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
        ),
    ],
)

store_product_grid = block(
    "Repeater",
    props={
        "data": "{{ storeProducts }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد منتجات منشورة في هذا المتجر بعد",
    },
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
        "gap": "12px",
    },
    mobile={"gridTemplateColumns": "repeat(2, minmax(0,1fr))", "gap": "8px"},
    slots={"default": {"slotName": "default", "slotContent": [store_product_card]}},
)

about_card = div(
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
        text("عن المتجر", "text-base", TEXT, "var(--souq-weight-bold)"),
        text("{{ storeDescription }}", "text-sm", MUTED, tag="p", styles={"lineHeight": "1.7"}),
        text("التخصصات", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("{{ subcategoryLabel }}", "text-xs", MUTED),
    ],
)

trust_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "10px",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "12px",
        "padding": "14px",
    },
    children=[
        text("لماذا تتسوق من هذا المتجر؟", "text-base", "var(--souq-success-dark)", "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                icon("lucide-badge-check", GREEN, {"fontSize": "17px"}),
                text("متجر موثق من سوق اليمن", "text-xs", "var(--souq-success)", "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                icon("lucide-truck", GREEN, {"fontSize": "17px"}),
                text("توصيل إلى جميع المحافظات", "text-xs", "var(--souq-success)", "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "8px"},
            children=[
                icon("lucide-rotate-ccw", GREEN, {"fontSize": "17px"}),
                text("إرجاع مجاني خلال 12 يوماً", "text-xs", "var(--souq-success)", "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

contact_card = div(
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
        text("تواصل مع المتجر", "text-base", TEXT, "var(--souq-weight-bold)"),
        text(
            "للاستفسار عن المنتجات أو التوصيل، تواصل مع فريق المتجر مباشرة.",
            "text-xs",
            MUTED,
        ),
        block(
            "Button",
            props={
                "label": "إرسال رسالة للمتجر",
                "variant": "solid",
                "theme": "blue",
                "size": "md",
            },
            events=run("click", "contactStore()"),
        ),
        div(
            visibility="{{ contactMessage }}",
            children=[text("{{ contactMessage }}", "text-xs", GREEN)],
        ),
        div(
            visibility="{{ shareMessage }}",
            children=[text("{{ shareMessage }}", "text-xs", BLUE_DARK)],
        ),
    ],
)

store_main = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "12px", "flex": "1", "minWidth": "0"},
    children=[
        section_title("منتجات المتجر", "{{ storeProducts.length }} منتج"),
        store_product_grid,
        about_card,
    ],
)

store_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "14px",
        "width": "320px",
        "flexShrink": 0,
        "position": "sticky",
        "top": "16px",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[trust_card, contact_card],
)

store_layout = div(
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
    mobile={"flexDirection": "column", "gap": "0px"},
    children=[store_main, store_sidebar],
)

store_tree = phone_shell(
    [HEADER, store_selector, store_hero, store_stats, store_layout],
    active="store",
)

store_script = """import { ref, computed } from "vue"
import { stores, products, formatPrice } from "@app/data.js"
import { cartCount, addToCart, toggleWishlist, isWishlisted, isFollowingStore, toggleFollowStore } from "@app/store.js"

export default function setup({ route, router }) {
	const activeStoreId = ref(route.query?.id || stores[0].id)
\tconst following = computed(() => isFollowingStore(activeStoreId.value))
	const contactMessage = ref("")
	const shareMessage = ref("")

	const activeStore = computed(() => stores.find((item) => item.id === activeStoreId.value) || stores[0])
	const storeProducts = computed(() =>
		products
			.filter((item) => item.category === activeStore.value.category)
			.map((item) => ({ ...item, priceLabel: formatPrice(item.price) }))
	)
	const productsCount = computed(() => storeProducts.value.length)
	const reviewsCount = computed(() =>
		storeProducts.value.reduce((sum, item) => sum + Number(item.reviews || 0), 0)
	)
	const subcategoryLabel = computed(() => activeStore.value.subcategories.join(" • "))
	const storeDescription = computed(() =>
		"متجر " + activeStore.value.name + " متخصص في " + activeStore.value.category +
		"، يقدم منتجات مختارة بعناية مع توصيل موثوق وخدمة عملاء باللغة العربية."
	)

	function selectStore(id) {
\t\tactiveStoreId.value = id
\t\trouter.push('/store/' + id)
		contactMessage.value = ""
		shareMessage.value = ""
	}
\tfunction toggleFollow() {
\t\ttoggleFollowStore(activeStoreId.value)
\t}
	async function shareStore() {
		try {
			if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(window.location.href)
			shareMessage.value = "تم نسخ رابط المتجر"
		} catch (error) {
			shareMessage.value = "رابط المتجر جاهز للمشاركة"
		}
		setTimeout(() => { shareMessage.value = "" }, 2200)
	}
\tfunction contactStore() {
\t\trouter.push('/messages?store=' + activeStoreId.value)
\t}

	return {
		stores, activeStoreId, activeStore, storeProducts, productsCount, reviewsCount,
		subcategoryLabel, storeDescription, following, contactMessage, shareMessage,
		cartCount, selectStore, toggleFollow, shareStore, contactStore,
		addToCart, toggleWishlist, isWishlisted,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/store_page.json",
    store_tree,
    store_script,
    "Store",
    "/store",
    "المتجر",
)

# ---------------- Checkout ----------------
checkout_header = simple_header("إتمام الطلب")

address = div(
    styles={
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
        "margin": "16px 16px 0px",
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "10px",
    },
    children=[
        icon("lucide-map-pin", BLUE_DARK, {"fontSize": "20px"}),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "4px",
                "flex": "1",
            },
            children=[
                text("عنوان التوصيل", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ addressLabel }}", "text-xs", MUTED),
                text("{{ addressPhone }}", "text-xs", MUTED),
            ],
        ),
        div(
            styles={"padding": "4px 2px"},
            children=[text("{{ addressAction }}", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")],
            events=run("click", "router.push('/address')"),
        ),
    ],
    events=run("click", "router.push('/address')"),
)

payment = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "padding": "16px 16px 0px",
    },
    children=[
        text("طريقة الدفع", "text-base", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "10px",
                "border": "1px solid {{ payment === 'wallet' ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
                "borderRadius": "10px",
                "backgroundColor": "{{ payment === 'wallet' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
                "padding": "12px",
            },
            children=[
                icon("lucide-wallet", BLUE_DARK, {"fontSize": "20px"}),
                text("المحفظة الإلكترونية", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"flex": "1"}),
                icon(
                    "lucide-circle-check",
                    "{{ payment === 'wallet' ? 'var(--souq-primary)' : 'transparent' }}",
                    {"fontSize": "18px"},
                ),
            ],
            events=run("click", "payment.value = 'wallet'"),
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "10px",
                "border": "1px solid {{ payment === 'cod' ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
                "borderRadius": "10px",
                "backgroundColor": "{{ payment === 'cod' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
                "padding": "12px",
            },
            children=[
                icon("lucide-banknote", MUTED, {"fontSize": "20px"}),
                text("الدفع عند الاستلام", "text-sm", TEXT, "var(--souq-weight-medium)", styles={"flex": "1"}),
                icon(
                    "lucide-circle-check",
                    "{{ payment === 'cod' ? 'var(--souq-primary)' : 'transparent' }}",
                    {"fontSize": "18px"},
                ),
            ],
            events=run("click", "payment.value = 'cod'"),
        ),
    ],
)

checkout_item_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "8px",
        "padding": "6px 0px",
        "borderBottom": "1px solid " + BORDER,
    },
    children=[
        div(
            styles={
                "width": "36px",
                "height": "36px",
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
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "18px"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px", "flex": "1"},
            children=[
                text("{{ dataItem.name }}", "text-xs", TEXT, "var(--souq-weight-bold)"),
                text("الكمية {{ dataItem.qty }}", "text-2xs", MUTED),
            ],
        ),
        text("{{ dataItem.lineTotal }} ر.ي", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
    ],
)

checkout_items = block(
    "Repeater",
    props={"data": "{{ checkoutItems }}", "dataKey": "id", "emptyStateMessage": ""},
    styles={"display": "flex", "flexDirection": "column", "marginBottom": "8px"},
    slots={"default": {"slotName": "default", "slotContent": [checkout_item_row]}},
)

summary = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "6px",
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
    },
    children=[
        text("ملخص الطلب", "text-base", TEXT, "var(--souq-weight-bold)"),
        checkout_items,
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[
                text("المنتجات ({{ cartCount }})", "text-sm", MUTED),
                text("{{ totalLabel }}", "text-sm", TEXT, "var(--souq-weight-medium)"),
            ],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[
                text("الشحن", "text-sm", MUTED),
                text("مجاني", "text-sm", GREEN, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between", "visibility": "{{ !!couponLabel }}"},
            children=[
                text("الخصم", "text-sm", MUTED),
                text("- {{ discountLabel }}", "text-sm", GREEN, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "justifyContent": "space-between",
                "borderTop": "1px solid " + BORDER,
                "paddingTop": "10px",
                "marginTop": "6px",
            },
            children=[
                text("الإجمالي بعد الخصم", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ grandTotalLabel }}", "text-lg", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

promo = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
    },
    children=[
        text("كود الخصم", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "gap": "8px"},
            children=[
                block("TextInput", props={"placeholder": "SOUQ10", "modelValue": {"$type": "variable", "name": "promoCode"}}, styles={"flex": "1"}),
                block("Button", props={"label": "تطبيق", "variant": "outline", "theme": "blue", "size": "md"}, events=run("click", "applyPromo()")),
            ],
        ),
        div(visibility="{{ !!promoMessage }}", children=[text("{{ promoMessage }}", "text-xs", MUTED)]),
        div(
            styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"},
            visibility="{{ !!promoLabel }}",
            children=[
                text("{{ promoLabel }}", "text-xs", GREEN, "var(--souq-weight-bold)"),
                div(children=[text("إزالة", "text-xs", RED, "var(--souq-weight-bold)")], events=run("click", "clearPromo()")),
            ],
        ),
    ],
)
success = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "8px",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "10px",
        "padding": "12px",
        "margin": "0px 16px",
    },
    children=[
        icon("lucide-shield-check", GREEN, {"fontSize": "18px"}),
        text(
            "دفع آمن ومحمي • استرداد كامل إن لم يصل طلبك", "text-xs", "var(--souq-success-dark)", "var(--souq-weight-medium)"
        ),
    ],
)

place = div(
    styles={
        "display": "none",
        "alignItems": "center",
        "gap": "12px",
        "backgroundColor": WHITE,
        "borderTop": "1px solid " + BORDER,
        "padding": "12px",
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "67px",
        "zIndex": "9",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
            children=[
                text("{{ totalLabel }}", "text-lg", TEXT, "var(--souq-weight-bold)"),
                text(
                    "{{ cartCount }} {{ cartCount === 1 ? 'منتج' : 'منتجات' }}",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        block(
            "Button",
            props={
                "label": "تأكيد الطلب",
                "variant": "solid",
                "theme": "blue",
                "size": "md",
            },
            styles={"flex": "1"},
            events=run("click", "confirmOrder()"),
        ),
    ],
)

checkout_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "14px",
        "width": "340px",
        "flexShrink": 0,
        "position": "sticky",
        "top": "16px",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[
        summary,
        success,
        div(
            styles={"display": "flex", "marginTop": "4px"},
            mobile={"display": "none"},
            children=[
                block(
                    "Button",
                    props={"label": "تأكيد الطلب", "variant": "solid", "theme": "blue", "size": "md"},
                    styles={"width": "100%"},
                    events=run("click", "confirmOrder()"),
                )
            ],
        ),
    ],
)

checkout_main = div(
    styles={"display": "flex", "flexDirection": "column", "flex": "1", "minWidth": "0"},
    children=[address, payment, promo],
)

checkout_content = div(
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
    mobile={"flexDirection": "column-reverse", "gap": "0px", "padding": "0px", "maxWidth": "none"},
    children=[checkout_sidebar, checkout_main],
)

checkout_tree = phone_shell([checkout_header, checkout_content, place], action_bar=True)

checkout_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { cart, cartCount, cartTotal, address, placeOrder, applyCoupon, removeCoupon, coupon, couponDiscount, cartGrandTotal } from "@app/store.js"

export default function setup({ router }) {
	const payment = ref("wallet")
\tconst promoCode = ref("")
\tconst promoMessage = ref("")
\tconst promoLabel = computed(() => coupon.value ? coupon.value.code + " • " + coupon.value.label : "")
\tconst discountLabel = computed(() => formatPrice(couponDiscount.value) + " ر.ي")
\tconst grandTotalLabel = computed(() => formatPrice(cartGrandTotal.value) + " ر.ي")
\tfunction applyPromo() {
\t\tconst result = applyCoupon(promoCode.value)
\t\tpromoMessage.value = result.message
\t}
\tfunction clearPromo() {
\t\tremoveCoupon()
\t\tpromoCode.value = ""
\t\tpromoMessage.value = "تمت إزالة الكود"
\t}
\tconst totalLabel = computed(() => grandTotalLabel.value)
	const checkoutItems = computed(() =>
		cart.map((item) => ({
			...item,
			lineTotal: formatPrice(Number(item.price || 0) * Number(item.qty || 0)),
		}))
	)
	const addressLabel = computed(() => {
		const saved = address.value
		if (!saved) return "لم تقم بإضافة عنوان توصيل بعد"
		return [saved.city, saved.district, saved.street].filter(Boolean).join("، ")
	})
	const formError = ref("")
	const addressPhone = computed(() => {
		if (formError.value) return formError.value
		return address.value ? "+967 " + (address.value.recipientPhone || "") : "أضف عنواناً لضمان وصول طلبك"
	})
	const addressAction = computed(() => (address.value ? "تغيير" : "إضافة"))

	function confirmOrder() {
		if (!address.value) {
			formError.value = "يرجى إضافة عنوان توصيل قبل تأكيد الطلب"
			router.push("/address")
			return
		}
		formError.value = ""
\t\tconst order = placeOrder({ payment: payment.value, address: address.value })
\t\tif (order) router.push("/checkout/success?id=" + order.id)
	}

\treturn {
\t\tpayment, cartCount, totalLabel, checkoutItems, addressLabel,
\t\taddressPhone, addressAction, formError, confirmOrder,
\t\tpromoCode, promoMessage, promoLabel, discountLabel, grandTotalLabel,
\t\tapplyPromo, clearPromo,
\t}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/checkout_page.json",
    checkout_tree,
    checkout_script,
    "Checkout",
    "/checkout",
    "إتمام الطلب",
)


# ---------------- Checkout success ----------------
success_icon = div(
    styles={
        "width": "76px",
        "height": "76px",
        "borderRadius": "9999px",
        "backgroundColor": "var(--souq-success-soft)",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
    },
    children=[icon("lucide-circle-check", GREEN, {"fontSize": "42px"})],
)

success_summary = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "10px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "12px",
        "padding": "14px",
        "width": "100%",
    },
    children=[
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("رقم الطلب", "text-sm", MUTED), text("#{{ orderId }}", "text-sm", TEXT, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("حالة الطلب", "text-sm", MUTED), text("{{ statusLabel }}", "text-sm", GREEN, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("المجموع الفرعي", "text-sm", MUTED), text("{{ subtotalLabel }}", "text-sm", TEXT, "var(--souq-weight-medium)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("الخصم", "text-sm", MUTED), text("{{ discountLabel }}", "text-sm", GREEN, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("كود الخصم", "text-sm", MUTED), text("{{ couponLabel }}", "text-sm", TEXT, "var(--souq-weight-medium)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("رقم التتبع", "text-sm", MUTED), text("{{ trackingLabel }}", "text-sm", BLUE_DARK, "var(--souq-weight-bold)", styles={"direction": "ltr"})],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("الإجمالي", "text-sm", MUTED), text("{{ totalLabel }}", "text-base", BLUE_DARK, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("طريقة الدفع", "text-sm", MUTED), text("{{ paymentLabel }}", "text-sm", TEXT, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("التوصيل", "text-sm", MUTED), text("{{ addressLabel }}", "text-sm", TEXT, "var(--souq-weight-bold)")],
        ),
    ],
)

success_actions = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "8px", "width": "100%"},
    children=[
        block("Button", props={"label": "تتبع الطلب", "variant": "solid", "theme": "blue", "size": "md"}, events=run("click", "trackOrder()")),
        block("Button", props={"label": "متابعة التسوق", "variant": "outline", "theme": "blue", "size": "md"}, events=run("click", "router.push('/explore')")),
        block("Button", props={"label": "كل طلباتي", "variant": "outline", "theme": "blue", "size": "md"}, events=run("click", "router.push('/orders')")),
    ],
)

success_content = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center",
        "gap": "14px",
        "maxWidth": "560px",
        "width": "100%",
        "margin": "0px auto",
        "padding": "48px 16px",
    },
    children=[
        success_icon,
        text("تم تأكيد طلبك!", "text-2xl", TEXT, "var(--souq-weight-bold)", "h1"),
        text("سنتواصل معك عند تجهيز الطلب، ويمكنك متابعة الحالة في أي وقت.", "text-sm", MUTED, tag="p", styles={"textAlign": "center"}),
        success_summary,
        success_actions,
    ],
)

success_tree = phone_shell([simple_header("تم الطلب"), success_content], active="cart")

success_script = """import { computed } from "vue"
import { formatPrice } from "@app/data.js"
\timport { orders, address } from "@app/store.js"

export default function setup({ route, router }) {
\tconst orderId = route.query?.id || orders[0]?.id || ""
\tconst order = computed(() => orders.find((item) => item.id === orderId) || orders[0] || null)
\tconst totalLabel = computed(() => formatPrice(order.value?.total || 0) + " ر.ي")
\tconst subtotalLabel = computed(() => formatPrice(order.value?.subtotal || order.value?.total || 0) + " ر.ي")
\tconst discountLabel = computed(() => formatPrice(order.value?.discount || 0) + " ر.ي")
\tconst couponLabel = computed(() => order.value?.couponCode || "لا يوجد")
\tconst paymentLabel = computed(() => order.value?.paymentLabel || "المحفظة الإلكترونية")
\tconst addressLabel = computed(() => {
\t\tconst saved = order.value?.address || address.value
\t\tif (!saved) return "لم يتم حفظ عنوان"
\t\treturn [saved.city, saved.district, saved.street].filter(Boolean).join("، ")
\t})
\tconst statusLabel = computed(() => order.value?.status || "جاري التجهيز")
\tconst trackingLabel = computed(() => order.value?.tracking || "—")

	function trackOrder() {
		router.push('/orders/' + (order.value?.id || orderId))
	}

\treturn { orderId, order, totalLabel, subtotalLabel, discountLabel, couponLabel, paymentLabel, addressLabel, statusLabel, trackingLabel, trackOrder }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/checkout_success_page.json",
    success_tree,
    success_script,
    "Checkout Success",
    "/checkout/success",
    "تم الطلب",
)

# ---------------- Store detail route ----------------
store_detail_script = store_script.replace(
    "route.query?.id || stores[0].id",
    "route.params?.id || stores[0].id",
).replace(
    "export default function setup({ route, router }) {",
    "export default function setup({ route, router }) {\n\tconst detail = true",
)
write_page(
    r"/home/ahmed/marketplace-studio/store_detail_page.json",
    store_tree,
    store_detail_script,
    "Store Detail",
    "/store/:id",
    "المتجر",
)

# ---------------- All reviews ----------------
reviews_header = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "4px", "padding": "16px 16px 0px"},
    children=[
        text("{{ productName }}", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
        text("تقييمات العملاء • {{ productRating }} من 5 • {{ items.length }} مراجعة", "text-xs", MUTED),
    ],
)

reviews_filters = div(
    styles={"display": "flex", "gap": "8px", "overflowX": "auto", "padding": "12px 16px"},
    children=[
        div(styles={"backgroundColor": "{{ filter === 'all' ? 'var(--souq-primary)' : 'var(--souq-surface-muted)' }}", "borderRadius": "9999px", "padding": "6px 12px"}, children=[text("الكل", "text-xs", "var(--souq-surface)", "var(--souq-weight-bold)")], events=run("click", "filter.value = 'all'")),
        div(styles={"backgroundColor": "{{ filter === '5' ? 'var(--souq-primary)' : 'var(--souq-surface-muted)' }}", "borderRadius": "9999px", "padding": "6px 12px"}, children=[text("5 نجوم", "text-xs", "{{ filter === '5' ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}", "var(--souq-weight-bold)")], events=run("click", "filter.value = '5'")),
        div(styles={"backgroundColor": "{{ filter === '4' ? 'var(--souq-primary)' : 'var(--souq-surface-muted)' }}", "borderRadius": "9999px", "padding": "6px 12px"}, children=[text("4 نجوم", "text-xs", "{{ filter === '4' ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}", "var(--souq-weight-bold)")], events=run("click", "filter.value = '4'")),
        div(styles={"backgroundColor": "{{ filter === '3' ? 'var(--souq-primary)' : 'var(--souq-surface-muted)' }}", "borderRadius": "9999px", "padding": "6px 12px"}, children=[text("3 نجوم", "text-xs", "{{ filter === '3' ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}", "var(--souq-weight-bold)")], events=run("click", "filter.value = '3'")),
    ],
)

reviews_card = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "8px", "backgroundColor": WHITE, "border": "1px solid " + BORDER, "borderRadius": "12px", "padding": "14px"},
    children=[
        div(styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"}, children=[
            text("{{ dataItem.author }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
            text("{{ dataItem.stars }}", "text-sm", ORANGE, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
        ]),
        text("{{ dataItem.date }}", "text-2xs", MUTED),
        text("{{ dataItem.text }}", "text-sm", MUTED, tag="p", styles={"lineHeight": "1.7"}),
        div(visibility="{{ !!dataItem.photoLabel }}", children=[text("{{ dataItem.photoLabel }}", "text-xs", BLUE_DARK)]),
        div(visibility="{{ !!dataItem.tagLabel }}", children=[text("{{ dataItem.tagLabel }}", "text-2xs", MUTED)]),
    ],
)

reviews_list = block(
    "Repeater",
    props={"data": "{{ items }}", "dataKey": "id", "emptyStateMessage": "لا توجد مراجعات تطابق هذا التصنيف"},
    styles={"display": "flex", "flexDirection": "column", "gap": "12px", "padding": "0px 16px 28px"},
    slots={"default": {"slotName": "default", "slotContent": [reviews_card]}},
)

reviews_tree = phone_shell([simple_header("التقييمات"), reviews_header, reviews_filters, reviews_list], active="store")

reviews_script = """import { ref, computed } from "vue"
import { products } from "@app/data.js"
import { reviews } from "@app/store.js"

export default function setup({ route, router }) {
\tconst productId = route.params?.id || "s24-ultra"
\tconst product = computed(() => products.find((item) => item.id === productId) || products[0])
\tconst productName = computed(() => product.value?.name || "المنتج")
\tconst productRating = computed(() => Number(product.value?.rating || 0).toFixed(1))
\tconst filter = ref("all")
\tconst items = computed(() =>
\t\treviews
\t\t\t.filter((item) => item.productId === product.value?.id)
\t\t\t.filter((item) => filter.value === "all" || String(item.rating) === filter.value)
\t\t\t.map((item) => ({
\t\t\t\t...item,
\t\t\t\tauthor: "عميل سوق اليمن",
\t\t\t\tstars: "★".repeat(Number(item.rating || 0)),
\t\t\t\tphotoLabel: Array.isArray(item.photos) && item.photos.length ? "صور المرفقات: " + item.photos.join(" • ") : "",
\t\t\t\ttagLabel: Array.isArray(item.tags) ? item.tags.join(" • ") : "",
\t\t\t}))
\t)
\treturn { product, productName, productRating, filter, items }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/reviews_page.json",
    reviews_tree,
    reviews_script,
    "All Reviews",
    "/reviews/:id",
    "تقييمات المنتج",
)

# ---------------- Notifications ----------------
notifications_header = div(
    styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between", "gap": "10px", "padding": "16px 16px 0px"},
    children=[
        div(styles={"display": "flex", "flexDirection": "column", "gap": "2px"}, children=[text("الإشعارات", "text-xl", TEXT, "var(--souq-weight-bold)"), text("{{ unread }} غير مقروء", "text-xs", MUTED)]),
        div(children=[text("تعليم الكل كمقروء", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")], events=run("click", "readAll()")),
    ],
)

notification_row = div(
    styles={"display": "flex", "alignItems": "flex-start", "gap": "10px", "backgroundColor": WHITE, "border": "1px solid " + BORDER, "borderRadius": "12px", "padding": "12px"},
    children=[
        icon("{{ dataItem.icon }}", "{{ dataItem.read ? 'var(--souq-ink-subtle)' : 'var(--souq-primary)' }}", {"fontSize": "20px"}),
        div(styles={"display": "flex", "flexDirection": "column", "gap": "3px", "flex": "1"}, children=[
            text("{{ dataItem.title }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
            text("{{ dataItem.detail }}", "text-xs", MUTED),
            text("{{ dataItem.time }}", "text-2xs", LIGHT),
        ]),
        div(styles={"width": "8px", "height": "8px", "borderRadius": "9999px", "backgroundColor": "{{ dataItem.read ? 'var(--souq-border)' : 'var(--souq-primary)' }}"}),
    ],
    events=run("click", "openNotification(dataItem)"),
)

notifications_list = block(
    "Repeater",
    props={"data": "{{ notifications }}", "dataKey": "id", "emptyStateMessage": "لا توجد إشعارات حالياً"},
    styles={"display": "flex", "flexDirection": "column", "gap": "10px", "padding": "14px 16px 28px"},
    slots={"default": {"slotName": "default", "slotContent": [notification_row]}},
)

notifications_tree = phone_shell([simple_header("الإشعارات"), notifications_header, notifications_list], active="home")

notifications_script = """import { computed } from "vue"
import { notifications, unreadNotificationCount, markNotificationRead, markAllNotificationsRead } from "@app/store.js"

export default function setup({ router }) {
\tconst unread = computed(() => unreadNotificationCount.value)
\tfunction openNotification(item) {
\t\tmarkNotificationRead(item.id)
\t\tif (item.route) router.push(item.route)
\t}
\tfunction readAll() {
\t\tmarkAllNotificationsRead()
\t}
\treturn { notifications, unread, openNotification, readAll }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/notifications_page.json",
    notifications_tree,
    notifications_script,
    "Notifications",
    "/notifications",
    "الإشعارات",
)
print("store and checkout page json written")
