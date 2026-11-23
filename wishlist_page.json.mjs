import { computed } from "vue"
import { products, formatPrice } from "@app/data.js"
import { wishlist, cartCount, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup({ router }) {
	const items = computed(() =>
		wishlist
			.map((id) => products.find((product) => product.id === id))
			.filter(Boolean)
			.map((product) => ({ ...product, priceLabel: formatPrice(product.price) }))
	)

	function openProduct(product) {
		router.push("/product")
	}

	return { items, cartCount, addToCart, toggleWishlist, isWishlisted, openProduct }
}
