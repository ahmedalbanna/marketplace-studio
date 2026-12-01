import "@app/theme.css"
import { computed } from "vue"
import { products, formatPrice } from "@app/data.js"
import { wishlist, cartCount, addToCart, toggleWishlist, isWishlisted, clearWishlist } from "@app/store.js"

export default function setup({ router }) {
	const items = computed(() =>
		wishlist
			.map((id) => products.find((product) => product.id === id))
			.filter(Boolean)
			.map((product) => ({ ...product, priceLabel: formatPrice(product.price) }))
	)

	function openProduct(product) {
		router.push("/product?id=" + product.id)
	}
	function addAllToCart() {
		items.value.forEach((product) => addToCart(product))
	}

	return {
		items, cartCount, addToCart, toggleWishlist, isWishlisted,
		openProduct, addAllToCart, clearWishlist,
	}
}
