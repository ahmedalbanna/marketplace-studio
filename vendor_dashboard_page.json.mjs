import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorOrders, kycStatus, setVendorOrderStatus } from "@app/store.js"

export default function setup() {
	const recentOrders = computed(() =>
		vendorOrders.slice(0, 3).map((order) => ({ ...order, totalLabel: formatPrice(order.total) }))
	)
	const kycLabel = computed(() => {
		if (kycStatus.value === 'approved') return 'تم توثيق المتجر بنجاح'
		if (kycStatus.value === 'rejected') return 'تم رفض التوثيق - يرجى تحديث المستندات'
		return 'الهوية قيد المراجعة'
	})
	function acceptOrder(id) { setVendorOrderStatus(id, 'preparing') }
	function rejectOrder(id) { setVendorOrderStatus(id, 'rejected') }
	return { recentOrders, kycLabel, acceptOrder, rejectOrder }
}
