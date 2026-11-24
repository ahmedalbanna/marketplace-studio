import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorProducts, vendorOrders, kycStatus, setVendorOrderStatus } from "@app/store.js"

export default function setup() {
	const recentOrders = computed(() =>
		vendorOrders.slice(0, 3).map((order) => ({ ...order, totalLabel: formatPrice(order.total) }))
	)
	const pendingApprovalCount = computed(() => vendorProducts.filter((p) => p.status === 'pending_admin').length)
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
	return { recentOrders, pendingApprovalCount, approvalBannerText, kycLabel, acceptOrder, rejectOrder }
}
