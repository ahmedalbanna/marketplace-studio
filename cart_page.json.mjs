import "@app/theme.css"
import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { cart, cartCount, cartTotal, setQty, removeFromCart, clearCart } from "@app/store.js"

export default function setup() {
	const payment = ref("wallet")
	const items = computed(() =>
		cart.map((item) => ({ ...item, priceLabel: formatPrice(item.price) }))
	)
	const totalLabel = computed(() => formatPrice(cartTotal.value) + " ر.ي")
	function formatLineTotal(item) {
		return formatPrice(Number(item.price || 0) * Number(item.qty || 1))
	}

	return { payment, items, cartCount, totalLabel, formatLineTotal, setQty, removeFromCart, clearCart }
}
