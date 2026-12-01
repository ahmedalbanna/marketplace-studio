import "@app/theme.css"
import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { orders, vendorOrders, adminKycQueue, adminApprovalQueue, disputes } from "@app/store.js"

export default function setup() {
	const kycCount = computed(() => adminKycQueue.filter((x) => x.status === 'pending').length)
	const productCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'pending').length)
	const disputeCount = computed(() => disputes.filter((x) => x.status === 'open').length)
	const shipmentsCount = computed(() => vendorOrders.filter((x) => x.status === 'new' || x.status === 'preparing').length)
	const gmv = computed(() => [...vendorOrders, ...orders].reduce((sum, x) => sum + Number(x.total || 0), 0))
	const gmvLabel = computed(() => formatPrice(gmv.value))
	const commissionLabel = computed(() => formatPrice(Math.round(gmv.value * 0.1)))
	const pendingTotal = computed(() => kycCount.value + productCount.value + disputeCount.value)
	return {
		kycCount, productCount, disputeCount, shipmentsCount,
		gmvLabel, commissionLabel, pendingTotal,
	}
}
