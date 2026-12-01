from common import *


def runstop(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}


# ---------------- Public store profile ----------------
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
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "padding": "var(--souq-space-1)",
                    },
                    children=[icon("lucide-arrow-right", TEXT, {"fontSize": "var(--souq-icon-22)"})],
                    events=run("click", "router.back()"),
                ),
                text("صفحة المتجر", "text-lg", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
            children=[
                icon("lucide-share-2", TEXT, {"fontSize": "var(--souq-icon-21)"}),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "width": "var(--souq-size-30)",
                        "height": "var(--souq-size-30)",
                    },
                    children=[icon("lucide-shopping-bag", TEXT, {"fontSize": "var(--souq-icon-21)"})],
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
        "gap": "var(--souq-space-1)",
        "flexShrink": "0",
        "minWidth": "var(--souq-size-150)",
        "padding": "var(--souq-space-2) var(--souq-space-3)",
        "borderRadius": "var(--souq-radius-xl)",
        "backgroundColor": "{{ activeStoreId === dataItem.id ? 'var(--souq-border-active-color)' : 'var(--souq-surface)' }}",
        "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ activeStoreId === dataItem.id ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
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
        "gap": "var(--souq-space-2)",
        "overflowX": "auto",
        "padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-3)",
    },
    slots={"default": {"slotName": "default", "slotContent": [store_chip]}},
)

hero_avatar = div(
    styles={
        "width": "var(--souq-size-72)",
        "height": "var(--souq-size-72)",
        "borderRadius": "var(--souq-radius-5xl)",
        "backgroundColor": "{{ activeStore.tone }}",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "flexShrink": "0",
    },
    children=[text("{{ activeStore.letter }}", "text-2xl", WHITE, "var(--souq-weight-bold)")],
)

hero_actions = div(
    styles={"display": "flex", "gap": "var(--souq-space-2)", "alignItems": "center", "flexWrap": "wrap"},
    children=[
        div(
            styles={
                "backgroundColor": "{{ following ? 'var(--souq-surface)' : 'var(--souq-primary-light)' }}",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-4)",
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
                "backgroundColor": "var(--souq-surface-inverse-soft)",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-4)",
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
        "gap": "var(--souq-space-4)",
        "backgroundColor": "var(--souq-primary-dark)",
        "borderRadius": "var(--souq-radius-4xl)",
        "padding": "var(--souq-space-5)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    mobile={
        "flexDirection": "column",
        "alignItems": "flex-start",
        "padding": "var(--souq-space-5)",
    },
    children=[
        hero_avatar,
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-2)",
                "flex": "1",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        text("{{ activeStore.name }}", "text-2xl", WHITE, "var(--souq-weight-bold)", "h1"),
                        div(
                            visibility="{{ activeStore.verified }}",
                            styles={
                                "backgroundColor": "var(--souq-success-bright)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "padding": "var(--souq-space-1) var(--souq-space-2)",
                            },
                            classes=["souq-badge", "souq-badge--success"],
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
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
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
                "gap": "var(--souq-space-1)",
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
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-dark)",
        "borderRadius": "var(--souq-radius-bottom)",
        "padding": "var(--souq-space-3) var(--souq-space-5)",
        "margin": "-var(--souq-space-3) var(--souq-space-4) var(--souq-space-4)",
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
            "padding": "var(--souq-space-2) var(--souq-space-0)",
        },
        children=kids,
        events=run("click", script) if script else None,
    )


store_product_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "backgroundColor": WHITE,
        "overflow": "hidden",
    },
    events=run("click", "router.push('/product?id=' + dataItem.id)"),
    children=[
        div(
            styles={
                "height": "var(--souq-size-120)",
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
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "var(--souq-icon-42)"},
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
                            {"fontSize": "var(--souq-icon-15)"},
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
                "gap": "var(--souq-space-1)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text("{{ dataItem.subcategory }}", "text-xs", MUTED),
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
                        icon("lucide-star", ORANGE, {"fontSize": "var(--souq-icon-13)"}),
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
        "gap": "var(--souq-space-3)",
    },
    mobile={"gridTemplateColumns": "repeat(2, minmax(0,1fr))", "gap": "var(--souq-space-2)"},
    slots={"default": {"slotName": "default", "slotContent": [store_product_card]}},
)

about_card = div(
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
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        text("لماذا تتسوق من هذا المتجر؟", "text-base", "var(--souq-success-dark)", "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-badge-check", GREEN, {"fontSize": "var(--souq-icon-17)"}),
                text("متجر موثق من سوق اليمن", "text-xs", "var(--souq-success)", "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-truck", GREEN, {"fontSize": "var(--souq-icon-17)"}),
                text("توصيل إلى جميع المحافظات", "text-xs", "var(--souq-success)", "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-rotate-ccw", GREEN, {"fontSize": "var(--souq-icon-17)"}),
                text("إرجاع مجاني خلال 12 يوماً", "text-xs", "var(--souq-success)", "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

contact_card = div(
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
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "flex": "1", "minWidth": "0"},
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
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-320)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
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
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "gap": "var(--souq-space-0)"},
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
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
        "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)",
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-3)",
    },
    children=[
        icon("lucide-map-pin", BLUE_DARK, {"fontSize": "var(--souq-icon-20)"}),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                text("عنوان التوصيل", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ addressLabel }}", "text-xs", MUTED),
                text("{{ addressPhone }}", "text-xs", MUTED),
            ],
        ),
        div(
            styles={"padding": "var(--souq-space-1) var(--souq-space-1)"},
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
        "gap": "var(--souq-space-2)",
        "padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)",
    },
    children=[
        text("طريقة الدفع", "text-base", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-3)",
                "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ payment === 'wallet' ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
                "borderRadius": "var(--souq-radius-xl)",
                "backgroundColor": "{{ payment === 'wallet' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
                "padding": "var(--souq-space-3)",
            },
            children=[
                icon("lucide-wallet", BLUE_DARK, {"fontSize": "var(--souq-icon-20)"}),
                text("المحفظة الإلكترونية", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"flex": "1"}),
                icon(
                    "lucide-circle-check",
                    "{{ payment === 'wallet' ? 'var(--souq-border-active-color)' : 'transparent' }}",
                    {"fontSize": "var(--souq-icon-18)"},
                ),
            ],
            events=run("click", "payment.value = 'wallet'"),
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-3)",
                "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ payment === 'cod' ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
                "borderRadius": "var(--souq-radius-xl)",
                "backgroundColor": "{{ payment === 'cod' ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
                "padding": "var(--souq-space-3)",
            },
            children=[
                icon("lucide-banknote", MUTED, {"fontSize": "var(--souq-icon-20)"}),
                text("الدفع عند الاستلام", "text-sm", TEXT, "var(--souq-weight-medium)", styles={"flex": "1"}),
                icon(
                    "lucide-circle-check",
                    "{{ payment === 'cod' ? 'var(--souq-border-active-color)' : 'transparent' }}",
                    {"fontSize": "var(--souq-icon-18)"},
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
        "gap": "var(--souq-space-2)",
        "padding": "var(--souq-space-2) var(--souq-space-0)",
        "borderBottom": "var(--souq-border-hairline)",
    },
    children=[
        div(
            styles={
                "width": "var(--souq-size-36)",
                "height": "var(--souq-size-36)",
                "borderRadius": "var(--souq-radius-md)",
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
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "var(--souq-icon-18)"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "flex": "1"},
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
    styles={"display": "flex", "flexDirection": "column", "marginBottom": "var(--souq-space-2)"},
    slots={"default": {"slotName": "default", "slotContent": [checkout_item_row]}},
)

summary = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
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
                "borderTop": "var(--souq-border-hairline)",
                "paddingTop": "var(--souq-space-3)",
                "marginTop": "var(--souq-space-2)",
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
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
    },
    children=[
        text("كود الخصم", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)"},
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
        "gap": "var(--souq-space-2)",
        "backgroundColor": "var(--souq-success-soft)",
        "borderRadius": "var(--souq-radius-xl)",
        "padding": "var(--souq-space-3)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-18)"}),
        text(
            "دفع آمن ومحمي • استرداد كامل إن لم يصل طلبك", "text-xs", "var(--souq-success-dark)", "var(--souq-weight-medium)"
        ),
    ],
)

place = div(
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
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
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
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-340)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[
        summary,
        success,
        div(
            styles={"display": "flex", "marginTop": "var(--souq-space-1)"},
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
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-6) var(--souq-space-0)",
    },
    mobile={"flexDirection": "column-reverse", "gap": "var(--souq-space-0)", "padding": "var(--souq-space-0)", "maxWidth": "none"},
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
        "width": "var(--souq-size-76)",
        "height": "var(--souq-size-76)",
        "borderRadius": "var(--souq-radius-pill)",
        "backgroundColor": "var(--souq-success-soft)",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
    },
    children=[icon("lucide-circle-check", GREEN, {"fontSize": "var(--souq-icon-42)"})],
)

success_summary = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-4)",
        "width": "100%",
    },
    children=[
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("رقم الطلب", "text-sm", MUTED), text("#{{ orderId }}", "text-sm", TEXT, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[text("حالة الطلب", "text-sm", MUTED), div(classes=["souq-badge", "souq-badge--success"], children=[text("{{ statusLabel }}", "text-xs", GREEN, "var(--souq-weight-bold)")])],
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
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)", "width": "100%"},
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
        "gap": "var(--souq-space-4)",
        "maxWidth": "var(--souq-form-width)",
        "width": "100%",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-12) var(--souq-space-4)",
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
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[
        text("{{ productName }}", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
        div(classes=["souq-badge", "souq-badge--warning"], children=[text("تقييمات العملاء • {{ productRating }} من 5 • {{ items.length }} مراجعة", "text-xs", MUTED)]),
    ],
)

reviews_filters = div(
    styles={"display": "flex", "gap": "var(--souq-space-2)", "overflowX": "auto", "padding": "var(--souq-space-3) var(--souq-space-4)"},
    children=[
        div(styles={"backgroundColor": "{{ filter === 'all' ? 'var(--souq-border-active-color)' : 'var(--souq-surface-muted)' }}", "borderRadius": "var(--souq-radius-pill)", "padding": "var(--souq-space-2) var(--souq-space-3)"}, children=[text("الكل", "text-xs", "var(--souq-surface)", "var(--souq-weight-bold)")], events=run("click", "filter.value = 'all'")),
        div(styles={"backgroundColor": "{{ filter === '5' ? 'var(--souq-border-active-color)' : 'var(--souq-surface-muted)' }}", "borderRadius": "var(--souq-radius-pill)", "padding": "var(--souq-space-2) var(--souq-space-3)"}, children=[text("5 نجوم", "text-xs", "{{ filter === '5' ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}", "var(--souq-weight-bold)")], events=run("click", "filter.value = '5'")),
        div(styles={"backgroundColor": "{{ filter === '4' ? 'var(--souq-border-active-color)' : 'var(--souq-surface-muted)' }}", "borderRadius": "var(--souq-radius-pill)", "padding": "var(--souq-space-2) var(--souq-space-3)"}, children=[text("4 نجوم", "text-xs", "{{ filter === '4' ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}", "var(--souq-weight-bold)")], events=run("click", "filter.value = '4'")),
        div(styles={"backgroundColor": "{{ filter === '3' ? 'var(--souq-border-active-color)' : 'var(--souq-surface-muted)' }}", "borderRadius": "var(--souq-radius-pill)", "padding": "var(--souq-space-2) var(--souq-space-3)"}, children=[text("3 نجوم", "text-xs", "{{ filter === '3' ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}", "var(--souq-weight-bold)")], events=run("click", "filter.value = '3'")),
    ],
)

reviews_card = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-4)"},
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
    classes=["souq-card"],
)

reviews_list = block(
    "Repeater",
    props={"data": "{{ items }}", "dataKey": "id", "emptyStateMessage": "لا توجد مراجعات تطابق هذا التصنيف"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "padding": "var(--souq-space-0) var(--souq-space-4) var(--souq-space-7)"},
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
    styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between", "gap": "var(--souq-space-3)", "padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[
        div(styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"}, children=[text("الإشعارات", "text-xl", TEXT, "var(--souq-weight-bold)"), div(classes=["souq-badge", "souq-badge--info"], children=[text("{{ unread }} غير مقروء", "text-xs", MUTED)])]),
        div(children=[text("تعليم الكل كمقروء", "text-xs", BLUE_DARK, "var(--souq-weight-bold)")], events=run("click", "readAll()")),
    ],
)

notification_row = div(
    styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-3)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"},
    children=[
        icon("{{ dataItem.icon }}", "{{ dataItem.read ? 'var(--souq-ink-subtle)' : 'var(--souq-border-active-color)' }}", {"fontSize": "var(--souq-icon-20)"}),
        div(styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "flex": "1"}, children=[
            text("{{ dataItem.title }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
            text("{{ dataItem.detail }}", "text-xs", MUTED),
            text("{{ dataItem.time }}", "text-2xs", LIGHT),
        ]),
        div(styles={"width": "var(--souq-size-8)", "height": "var(--souq-size-8)", "borderRadius": "var(--souq-radius-pill)", "backgroundColor": "{{ dataItem.read ? 'var(--souq-border-inactive-color)' : 'var(--souq-border-active-color)' }}"}),
    ],
    events=run("click", "openNotification(dataItem)"),
)

notifications_list = block(
    "Repeater",
    props={"data": "{{ notifications }}", "dataKey": "id", "emptyStateMessage": "لا توجد إشعارات حالياً"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-7)"},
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
