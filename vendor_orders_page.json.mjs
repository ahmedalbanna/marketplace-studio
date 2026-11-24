import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorOrders, setVendorOrderStatus } from "@app/store.js"

export default function setup() {
	const filter = ref("all")
	const allCount = computed(() => vendorOrders.length)
	const newCount = computed(() => vendorOrders.filter((o) => o.status === 'new').length)
	const preparingCount = computed(() => vendorOrders.filter((o) => o.status === 'preparing').length)
	const shippedCount = computed(() => vendorOrders.filter((o) => o.status === 'shipped').length)
	const deliveredCount = computed(() => vendorOrders.filter((o) => o.status === 'delivered').length)
	const salesLabel = computed(() => formatPrice(vendorOrders.reduce((sum, o) => sum + Number(o.total || 0), 0)))
	const alertText = computed(() => newCount.value ? 'لديك ' + newCount.value + ' طلب جديد بحاجة للرد' : 'لا توجد طلبات جديدة بحاجة للرد')
	const items = computed(() => {
		let list = vendorOrders
		if (filter.value !== 'all') list = list.filter((o) => o.status === filter.value)
		return list.map((o) => ({ ...o, totalLabel: formatPrice(o.total) }))
	})
	function accept(id) { setVendorOrderStatus(id, 'preparing') }
	function reject(id) { setVendorOrderStatus(id, 'rejected') }
	function ship(id) { setVendorOrderStatus(id, 'shipped') }
	return {
		filter, allCount, newCount, preparingCount, shippedCount, deliveredCount,
		salesLabel, alertText, items, accept, reject, ship,
	}
}
