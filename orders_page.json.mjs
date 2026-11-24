import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { orders, cartCount, points, reorderOrder } from "@app/store.js"

export default function setup({ router }) {
	const filter = ref("all")
	const allCount = computed(() => orders.length)
	const preparingCount = computed(() => orders.filter((order) => order.status === 'جاري التجهيز').length)
	const deliveredCount = computed(() => orders.filter((order) => order.status === 'تم التسليم').length)
	const displayedOrders = computed(() =>
		orders
			.map((order) => {
				const preparing = order.status === 'جاري التجهيز'
				return {
					...order,
					total: formatPrice(order.total),
					items: order.items.map((item) => ({ ...item, price: formatPrice(item.price) })),
					statusColor: preparing ? '#E65100' : '#2E7D32',
					statusBg: preparing ? '#FFF3E0' : '#E8F5E9',
					statusNote: preparing ? 'جاري تجهيز طلبك • سيصلك قريباً' : 'تم تسليم الطلب • شكراً لتسوقك',
				}
			})
			.filter((order) => {
				if (filter.value === 'preparing') return order.status === 'جاري التجهيز'
				if (filter.value === 'delivered') return order.status === 'تم التسليم'
				return true
			})
	)
	const reviewProductId = computed(() => orders[0]?.items?.[0]?.id || 's24-ultra')

	function openReview() {
		router.push('/review/' + reviewProductId.value)
	}
	function openDispute() {
		router.push('/dispute/new')
	}

	return {
		filter, allCount, preparingCount, deliveredCount, displayedOrders,
		cartCount, points, reorderOrder, openReview, openDispute,
	}
}
