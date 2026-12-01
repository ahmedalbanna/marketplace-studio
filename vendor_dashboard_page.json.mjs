import "@app/theme.css"
import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorProducts, vendorOrders, kycStatus, points, setVendorOrderStatus } from "@app/store.js"

export default function setup() {
	const recentOrders = computed(() =>
		vendorOrders.slice(0, 3).map((order) => ({ ...order, totalLabel: formatPrice(order.total) }))
	)
	const pendingApprovalCount = computed(() => vendorProducts.filter((p) => p.status === 'pending_admin').length)
	const newOrderCount = computed(() => vendorOrders.filter((order) => order.status === 'new').length)
	const preparingCount = computed(() => vendorOrders.filter((order) => order.status === 'preparing').length)
	const deliveredCount = computed(() => vendorOrders.filter((order) => order.status === 'delivered').length)
	const salesLabel = computed(() => formatPrice(vendorOrders.filter((o) => o.status !== 'rejected').reduce((sum, order) => sum + Number(order.total || 0), 0)))
	const activeProductsCount = computed(() => vendorProducts.filter((p) => p.status === 'active').length)
	const pendingProductsCount = computed(() => vendorProducts.filter((p) => p.status === 'pending_admin').length)
	const outOfStockCount = computed(() => vendorProducts.filter((p) => Number(p.stock || 0) === 0).length)
	const approvalBannerText = computed(() =>
		pendingApprovalCount.value ? pendingApprovalCount.value + ' منتجات بانتظار موافقة المنصة' : 'لا توجد منتجات بانتظار الموافقة'
	)
	const kycLabel = computed(() => {
		if (kycStatus.value === 'approved') return 'تم توثيق المتجر بنجاح'
		if (kycStatus.value === 'rejected') return 'تم رفض التوثيق - يرجى تحديث المستندات'
		if (kycStatus.value === 'needs_info') return 'تطلب المنصة معلومات إضافية'
		if (kycStatus.value === 'pending_admin') return 'طلب التوثيق قيد مراجعة المنصة'
		return 'لم يتم إرسال طلب التوثيق'
	})
	function acceptOrder(id) { setVendorOrderStatus(id, 'preparing') }
	function rejectOrder(id) { setVendorOrderStatus(id, 'rejected') }
	return {
		recentOrders, pendingApprovalCount, newOrderCount, preparingCount,
		deliveredCount, salesLabel, approvalBannerText, kycLabel, points,
		activeProductsCount, pendingProductsCount, outOfStockCount,
		acceptOrder, rejectOrder,
	}
}
