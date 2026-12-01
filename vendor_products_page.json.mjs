import "@app/theme.css"
import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { vendorProducts, setVendorProductStatus } from "@app/store.js"

export default function setup() {
	const search = ref("")
	const filter = ref("all")
	const totalCount = computed(() => vendorProducts.length)
	const activeCount = computed(() => vendorProducts.filter((p) => p.status === 'active').length)
	const outCount = computed(() => vendorProducts.filter((p) => Number(p.stock) <= 0).length)
	const rejectedCount = computed(() => vendorProducts.filter((p) => p.status === 'rejected').length)
	const pendingApprovalCount = computed(() => vendorProducts.filter((p) => p.status === 'pending_admin').length)
	const lowCount = computed(() => vendorProducts.filter((p) => Number(p.stock) <= 20).length)
	const totalViews = computed(() => vendorProducts.reduce((sum, p) => sum + Number(p.views || 0), 0).toLocaleString("en-US"))
	const totalOrders = computed(() => vendorProducts.reduce((sum, p) => sum + Number(p.orders || 0), 0))
	const conversionLabel = computed(() => {
		const views = vendorProducts.reduce((sum, p) => sum + Number(p.views || 0), 0)
		const orders = vendorProducts.reduce((sum, p) => sum + Number(p.orders || 0), 0)
		return views ? Math.round((orders / views) * 100) + '%' : '0%'
	})
	const approvalBannerText = computed(() =>
		pendingApprovalCount.value ? pendingApprovalCount.value + ' منتجات بانتظار موافقة المنصة' : 'لا توجد منتجات بانتظار الموافقة'
	)

	const items = computed(() => {
		let list = vendorProducts
		const query = search.value.trim()
		if (query) list = list.filter((p) => p.name.includes(query) || (p.sku || '').includes(query))
		if (filter.value === 'active') list = list.filter((p) => p.status === 'active')
		if (filter.value === 'rejected') list = list.filter((p) => p.status === 'rejected')
		if (filter.value === 'low') list = list.filter((p) => Number(p.stock) <= 20)
		return list.map((p) => ({ ...p, priceLabel: formatPrice(p.price) }))
	})

	function activate(id) {
		const item = vendorProducts.find((entry) => entry.id === id)
		if (item && (item.status === 'approved' || item.status === 'active')) setVendorProductStatus(id, 'active')
	}

	return {
		search, filter, totalCount, activeCount, outCount, rejectedCount,
		lowCount, totalViews, totalOrders, conversionLabel,
		pendingApprovalCount, approvalBannerText, items, activate,
	}
}
