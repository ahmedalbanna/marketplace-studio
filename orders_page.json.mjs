import { formatPrice } from "@app/data.js"
import { orders, cartCount } from "@app/store.js"

export default function setup() {
	const displayOrders = orders.map((order) => ({
		...order,
		total: formatPrice(order.total),
		items: order.items.map((item) => ({ ...item, price: formatPrice(item.price) })),
	}))
	return { orders: displayOrders, cartCount }
}
