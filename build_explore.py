from common import *


def runstop(event, script):
    return {event: {"action": "Run Script", "event": event, "script": script}}


HEADER = div(
    styles={
        "display": "none",
        "alignItems": "center",
        "justifyContent": "space-between",
        "padding": "14px 16px 10px",
        "gap": "8px",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
            children=[
                text("سوق اليمن", "text-xl", TEXT, "var(--souq-weight-bold)"),
                text("SOUQ YEMEN", "text-xs", MUTED, "var(--souq-weight-medium)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "12px"},
            children=[
                icon("lucide-shopping-bag", TEXT, {"fontSize": "22px"}),
                icon("lucide-search", TEXT, {"fontSize": "22px"}),
            ],
        ),
    ],
)

scan_btn = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "width": "44px",
        "height": "44px",
        "borderRadius": "8px",
        "backgroundColor": "var(--souq-primary-soft)",
        "flexShrink": 0,
    },
    children=[icon("lucide-scan-line", BLUE_DARK, {"fontSize": "22px"})],
)

search_box = block(
    "TextInput",
    props={
        "placeholder": "ابحث عن منتجات أو متاجر...",
        "modelValue": {"$type": "variable", "name": "search"},
    },
    styles={
        "flex": "1",
        "minWidth": "0",
        "height": "44px",
        "backgroundColor": BG,
        "borderRadius": "8px",
        "border": "none",
    },
)
search_row = div(
    styles={"display": "none", "gap": "8px", "padding": "8px 0px 12px"},
    mobile={"display": "flex", "padding": "0px 16px 10px"},
    children=[scan_btn, search_box],
)

chips = []
for label, ic, color, expr in [
    ("شحن مجاني", "lucide-truck", ORANGE, "freeOnly"),
    ("متاجر موثوقة", "lucide-badge-check", GREEN, "verifiedOnly"),
    ("تقييم 4.5+", "lucide-star", BLUE_DARK, "topRated"),
]:
    chips.append(
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "4px",
                "height": "30px",
                "padding": "0px 10px",
                "borderRadius": "9999px",
                "backgroundColor": "{{ " + expr + " ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
                "border": "1px solid {{ " + expr + " ? 'var(--souq-primary)' : 'var(--souq-border)' }}",
                "flexShrink": 0,
            },
            children=[
                icon(ic, color, {"fontSize": "14px"}),
                text(
                    label,
                    "text-sm",
                    "{{ " + expr + " ? 'var(--souq-primary)' : 'var(--souq-ink)' }}",
                    "var(--souq-weight-medium)",
                ),
            ],
            events=run("click", expr + ".value = !" + expr + ".value"),
        )
    )
chip_row = div(
    styles={
        "display": "flex",
        "gap": "8px",
        "padding": "0px 16px 12px",
        "overflowX": "auto",
    },
    children=chips,
)

# Sidebar
sidebar_items = []
side_cats = [
    ("all", "الكل", "lucide-layout-grid"),
    ("electronics", "إلكترونيات", "lucide-laptop"),
    ("fashion", "أزياء وملابس", "lucide-shirt"),
    ("beauty", "عناية وبشرة", "lucide-sparkles"),
    ("home", "مستلزمات منزلية", "lucide-house"),
    ("coffee", "بن ومشروبات", "lucide-coffee"),
]
for cat_id, label, ic in side_cats:
    selected = "activeCategory === '" + cat_id + "'"
    sidebar_items.append(
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "8px",
                "padding": "12px 10px",
                "borderRadius": "8px",
                "backgroundColor": "{{ " + selected + " ? 'var(--souq-primary-soft)' : 'var(--souq-surface-subtle-2)' }}",
                "marginBottom": "4px",
            },
            mobile={"flexShrink": "0", "marginBottom": "0", "padding": "8px 12px"},
            children=[
                icon(
                    ic,
                    "{{ " + selected + " ? 'var(--souq-primary)' : 'var(--souq-ink-subtle)' }}",
                    {"fontSize": "20px"},
                ),
                text(
                    label,
                    "text-sm",
                    "{{ " + selected + " ? 'var(--souq-primary)' : 'var(--souq-ink-subtle)' }}",
                    "{{ " + selected + " ? 'var(--souq-weight-bold)' : 'var(--souq-weight-semibold)' }}",
                    styles={"flex": "1", "whiteSpace": "nowrap"},
                ),
            ],
            events=run("click", "selectCategory('%s')" % cat_id),
        )
    )
sidebar = div(
    styles={
        "width": "220px",
        "flexShrink": 0,
        "backgroundColor": "var(--souq-surface-subtle)",
        "padding": "12px 10px",
        "minHeight": "100%",
    },
    mobile={
        "width": "100%",
        "minHeight": "auto",
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "center",
        "gap": "8px",
        "overflowX": "auto",
        "padding": "8px 16px",
        "borderBottom": "1px solid " + BORDER,
    },
    children=sidebar_items,
)

# Main content
banner = div(
    styles={
        "backgroundColor": BLUE_DARK,
        "borderRadius": "16px",
        "padding": "20px",
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "position": "relative",
        "overflow": "hidden",
    },
    children=[
        div(
            styles={
                "alignSelf": "flex-start",
                "backgroundColor": "var(--souq-primary-light)",
                "borderRadius": "9999px",
                "padding": "2px 8px",
            },
            children=[text("تخفيضات الأسرع", "text-xs", WHITE, "var(--souq-weight-bold)")],
        ),
        text(
            "عروض التكنولوجيا والأجهزة",
            "text-2xl",
            WHITE,
            "var(--souq-weight-bold)",
            "h2",
            {"lineHeight": "1.3"},
        ),
        text("خصم حتى 35% مع ضمان محلي معتمد", "text-sm", "var(--souq-primary-soft)"),
        text("تصفح الخصومات ←", "text-base", "var(--souq-success-mid)", "var(--souq-weight-bold)"),
    ],
)


def section_head(label, action=None):
    kids = [text(label, "text-lg", TEXT, "var(--souq-weight-medium)")]
    if action:
        kids.append(text(action, "text-sm", BLUE_DARK, "var(--souq-weight-medium)"))
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "space-between",
            "marginTop": "8px",
        },
        children=kids,
    )


subcat_card = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "6px"},
    children=[
        div(
            styles={
                "height": "76px",
                "borderRadius": "12px",
                "backgroundColor": "{{ dataItem.tone }}",
                "border": "2px solid {{ subCategory === dataItem.label ? 'var(--souq-primary)' : 'transparent' }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[
                block(
                    "Icon",
                    props={"icon": "{{ dataItem.icon }}"},
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "32px"},
                )
            ],
        ),
        text(
            "{{ dataItem.label }}",
            "text-sm",
            "{{ subCategory === dataItem.label ? 'var(--souq-primary)' : 'var(--souq-ink)' }}",
            "{{ subCategory === dataItem.label ? 'var(--souq-weight-bold)' : 'var(--souq-weight-medium)' }}",
        ),
    ],
    events=run("click", "selectSubcategory(dataItem.label)"),
)

subcat_grid = block(
    "Repeater",
    props={
        "data": "{{ subcats }}",
        "dataKey": "label",
        "emptyStateMessage": "لا توجد تصنيفات فرعية",
    },
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(6, minmax(0,1fr))",
        "gap": "10px",
        "marginTop": "8px",
    },
    mobile={"gridTemplateColumns": "repeat(3, minmax(0,1fr))", "gap": "8px"},
    slots={"default": {"slotName": "default", "slotContent": [subcat_card]}},
)

store_card = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "8px",
        "flex": "1",
        "minWidth": "140px",
        "borderRadius": "8px",
        "backgroundColor": BG,
        "padding": "8px",
    },
    children=[
        div(
            styles={
                "width": "32px",
                "height": "32px",
                "borderRadius": "9999px",
                "backgroundColor": "{{ dataItem.tone }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[text("{{ dataItem.letter }}", "text-sm", WHITE, "var(--souq-weight-bold)")],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "2px",
                "flex": "1",
            },
            children=[
                text("{{ dataItem.name }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("تقييم {{ dataItem.rating }} ★", "text-xs", MUTED),
            ],
        ),
    ],
)
store_row = block(
    "Repeater",
    props={
        "data": "{{ stores }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد متاجر مطابقة للاختيار الحالي",
    },
    styles={"display": "flex", "gap": "8px", "marginTop": "8px"},
    slots={"default": {"slotName": "default", "slotContent": [store_card]}},
)

product_card = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "6px",
        "borderRadius": "12px",
        "border": "1px solid " + BORDER,
        "overflow": "hidden",
        "backgroundColor": WHITE,
    },
    children=[
        div(
            styles={
                "height": "110px",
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
                    styles={"color": "var(--souq-ink-muted)", "fontSize": "40px"},
                ),
                div(
                    styles={
                        "position": "absolute",
                        "top": "6px",
                        "left": "6px",
                        "width": "26px",
                        "height": "26px",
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
                "gap": "4px",
                "padding": "8px",
            },
            children=[
                text(
                    "{{ dataItem.name }}",
                    "text-sm",
                    TEXT,
                    "var(--souq-weight-medium)",
                    styles={"minHeight": "36px", "lineHeight": "1.4"},
                ),
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "4px"},
                    children=[
                        icon("lucide-star", ORANGE, {"fontSize": "12px"}),
                        text("{{ dataItem.rating }}", "text-xs", MUTED),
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
    events=run("click", "router.push('/product')"),
)
product_grid = block(
    "Repeater",
    props={
        "data": "{{ items }}",
        "dataKey": "id",
        "emptyStateMessage": "لا توجد منتجات مطابقة لبحثك",
    },
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(4, minmax(0,1fr))",
        "gap": "12px",
        "marginTop": "8px",
    },
    mobile={"gridTemplateColumns": "repeat(2, minmax(0,1fr))", "gap": "8px"},
    slots={"default": {"slotName": "default", "slotContent": [product_card]}},
)

tip = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "10px",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "12px",
        "padding": "12px",
        "marginTop": "16px",
    },
    children=[
        icon("lucide-lightbulb", BLUE_DARK, {"fontSize": "22px"}),
        text(
            "هل تبحث عن متجر بعملة محددة؟ ابحث عن متجر موثق واطلب توصيلاً سريعاً لمنطقتك.",
            "text-sm",
            "var(--souq-primary-dark)",
        ),
    ],
)

main = div(
    styles={
        "flex": "1",
        "display": "flex",
        "flexDirection": "column",
        "gap": "12px",
        "padding": "12px",
        "minWidth": "0",
    },
    mobile={"padding": "12px 16px", "flex": "none"},
    children=[
        banner,
        section_head("{{ subcatTitle }}", "{{ subcats.length }} تصنيف"),
        subcat_grid,
        section_head("{{ storeSectionTitle }}"),
        store_row,
        section_head("{{ productSectionTitle }}", "المزيد"),
        product_grid,
        tip,
    ],
)

body = div(
    styles={"display": "flex", "flexDirection": "row", "alignItems": "stretch"},
    mobile={"flexDirection": "column", "alignItems": "stretch"},
    children=[sidebar, main],
)

tree = phone_shell([HEADER, search_row, chip_row, body], active="explore")

script = """import { ref, computed } from "vue"
import { products, categories, subcategories, stores as storesData, formatPrice } from "@app/data.js"
import { cartCount, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup() {
	const search = ref("")
	const activeCategory = ref("all")
	const subCategory = ref(null)
	const freeOnly = ref(false)
	const verifiedOnly = ref(false)
	const topRated = ref(false)

	const activeCategoryLabel = computed(() => {
		const category = categories.find((item) => item.id === activeCategory.value)
		return category ? category.label : "الكل"
	})

	const productSectionTitle = computed(() => {
		if (subCategory.value) return "منتجات " + subCategory.value
		return activeCategory.value === "all"
			? "الأكثر طلباً واستكشافاً"
			: "الأكثر طلباً في " + activeCategoryLabel.value
	})

	const subcats = computed(() => subcategories[activeCategory.value] || subcategories.all)

	const subcatTitle = computed(() =>
		activeCategory.value === "all"
			? "التصنيفات الفرعية"
			: "تصنيفات " + activeCategoryLabel.value
	)

	const storeSectionTitle = computed(() => {
		if (subCategory.value) return "متاجر موثوقة في " + subCategory.value
		if (activeCategory.value !== "all")
			return "متاجر موثوقة في " + activeCategoryLabel.value
		return "متاجر موثوقة"
	})

	const stores = computed(() => {
		let list = storesData
		if (subCategory.value) {
			list = list.filter((store) => store.subcategories.includes(subCategory.value))
		} else if (activeCategory.value !== "all") {
			list = list.filter((store) => store.category === activeCategoryLabel.value)
		}
		if (verifiedOnly.value) list = list.filter((store) => store.verified)
		return list
	})

	const items = computed(() => {
		let list = products
		if (activeCategory.value !== "all") {
			list = list.filter((product) => product.category === activeCategoryLabel.value)
		}
		if (subCategory.value) {
			list = list.filter((product) => product.subcategory === subCategory.value)
		}
		const query = search.value.trim()
		if (query) {
			list = list.filter(
				(product) =>
					product.name.includes(query) ||
					product.vendor.includes(query) ||
					product.category.includes(query)
			)
		}
		if (freeOnly.value) list = list.filter((product) => product.freeShipping)
		if (verifiedOnly.value) list = list.filter((product) => product.verified)
		if (topRated.value) list = list.filter((product) => product.rating >= 4.5)
		return list.map((product) => ({ ...product, priceLabel: formatPrice(product.price) }))
	})

	function selectCategory(id) {
		activeCategory.value = id
		subCategory.value = null
	}

	function selectSubcategory(label) {
		subCategory.value = subCategory.value === label ? null : label
	}

	return {
		search, activeCategory, activeCategoryLabel, productSectionTitle, selectCategory,
		subCategory, selectSubcategory, subcats, subcatTitle, storeSectionTitle, stores,
		freeOnly, verifiedOnly, topRated, items,
		cartCount, addToCart, toggleWishlist, isWishlisted,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/explore_page.json",
    tree,
    script,
    "Explore",
    "/explore",
    "استكشاف",
)
print("explore page json written")
