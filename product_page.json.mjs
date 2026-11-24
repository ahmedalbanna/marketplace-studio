import { computed } from "vue"
import { products } from "@app/data.js"
import { reviews, cartCount, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup({ route }) {
	const id = route.query?.id || "s24-ultra"
	const product = products.find((item) => item.id === id) || products[0]
	const savedReviews = computed(() => reviews.filter((review) => review.productId === product.id))
	return { product, savedReviews, cartCount, addToCart, toggleWishlist, isWishlisted }
}
