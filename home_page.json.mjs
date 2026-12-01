import "@app/theme.css"
import { products, formatPrice } from "@app/data.js"
import { cartCount, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup() {
	const featured = products.map((product) => ({
		...product,
		priceLabel: formatPrice(product.price),
	}))

	return { featured, cartCount, addToCart, toggleWishlist, isWishlisted }
}
