import { products } from "@app/data.js"
import { cartCount, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup() {
	const product = products.find((item) => item.id === "s24-ultra") || products[0]
	return { product, cartCount, addToCart, toggleWishlist, isWishlisted }
}
