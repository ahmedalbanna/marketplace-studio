import "@app/theme.css"
import { ref, computed } from "vue"
import { products, categories, formatPrice } from "@app/data.js"
import { cartCount, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup({ route, router }) {
	const id = route.params?.id || ""
	const category = computed(() => categories.find((item) => item.id === id) || categories[0])
	const activeCategory = computed(() => category.value.id)
	const search = ref("")
	const sort = ref("recommended")
	const freeOnly = ref(false)
	const verifiedOnly = ref(false)

	const items = computed(() => {
		let list = products.filter((product) => product.category === category.value.label)
		const query = search.value.trim()
		if (query) {
			list = list.filter(
				(product) => product.name.includes(query) || product.vendor.includes(query)
			)
		}
		if (freeOnly.value) list = list.filter((product) => product.freeShipping)
		if (verifiedOnly.value) list = list.filter((product) => product.verified)
		if (sort.value === "price-asc") list = [...list].sort((a, b) => a.price - b.price)
		if (sort.value === "rating") list = [...list].sort((a, b) => b.rating - a.rating)
		return list.map((product) => ({ ...product, priceLabel: formatPrice(product.price) }))
	})

	function openProduct(product) {
		router.push("/product?id=" + product.id)
	}

	return {
		category, activeCategory, search, sort, freeOnly, verifiedOnly, items,
		cartCount, addToCart, toggleWishlist, isWishlisted, openProduct,
	}
}
