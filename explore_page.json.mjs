import "@app/theme.css"
import { ref, computed } from "vue"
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
