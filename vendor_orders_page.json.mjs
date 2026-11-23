import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorOrders, setVendorOrderStatus } from "@app/store.js"

export default function setup() {
	const filter = ref("all")
	const newCount = computed(() => vendorOrders.filter((o) => o.status === 'new').length)
	const items = computed(() => {
		let list = vendorOrders
		if (filter.value !== 'all') list = list.filter((o) => o.status === filter.value)
		return list.map((o) => ({ ...o, totalLabel: formatPrice(o.total) }))
	})
	function accept(id) { setVendorOrderStatus(id, 'preparing') }
	function reject(id) { setVendorOrderStatus(id, 'rejected') }
	function ship(id) { setVendorOrderStatus(id, 'shipped') }
	return { filter, newCount, items, accept, reject, ship }
}
