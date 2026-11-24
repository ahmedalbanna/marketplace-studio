import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { orders, adminKycQueue, adminApprovalQueue, disputes } from "@app/store.js"

export default function setup() {
	const kycCount = computed(() => adminKycQueue.filter((x) => x.status === 'pending').length)
	const productCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'pending').length)
	const disputeCount = computed(() => disputes.filter((x) => x.status === 'open').length)
	const shipmentsCount = computed(() => orders.filter((x) => x.status === 'جاري التجهيز').length)
	const gmv = computed(() => orders.reduce((sum, x) => sum + Number(x.total || 0), 0))
	const gmvLabel = computed(() => formatPrice(gmv.value))
	const commissionLabel = computed(() => formatPrice(Math.round(gmv.value * 0.1)))
	return { kycCount, productCount, disputeCount, shipmentsCount, gmvLabel, commissionLabel }
}
