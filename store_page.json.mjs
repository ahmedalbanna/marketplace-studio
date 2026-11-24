import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorOrders, vendorProducts, orders, points } from "@app/store.js"

export default function setup() {
	const statusMap = {
		new: ["جديد", "#E3F2FD", "#2196F3"],
		preparing: ["قيد التجهيز", "#FFF3E0", "#E65100"],
		shipped: ["تم الشحن", "#E8F5E9", "#2E7D32"],
		delivered: ["تم التسليم", "#E8F5E9", "#2E7D32"],
	}
	const newOrderCount = computed(() => vendorOrders.filter((order) => order.status === 'new').length)
	const activeProductCount = computed(() => vendorProducts.filter((product) => product.status === 'active').length)
	const salesLabel = computed(() => formatPrice(orders.reduce((sum, order) => sum + Number(order.total || 0), 0)))
	const recentOrders = computed(() =>
		vendorOrders.slice(0, 3).map((order) => {
			const status = statusMap[order.status] || [order.status, "#F5F5F5", "#757575"]
			return {
				name: order.id,
				customer: order.customer + " • " + order.city,
				status: status[0],
				statusBg: status[1],
				statusColor: status[2],
			}
		})
	)
	return { newOrderCount, activeProductCount, salesLabel, recentOrders, points }
}
