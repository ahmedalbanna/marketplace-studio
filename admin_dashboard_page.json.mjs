import { computed } from "vue"
import { adminKycQueue, adminApprovalQueue, disputes } from "@app/store.js"

export default function setup() {
	const kycCount = computed(() => adminKycQueue.filter((x) => x.status === 'pending').length)
	const productCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'pending').length)
	const disputeCount = computed(() => disputes.filter((x) => x.status === 'open').length)
	return { kycCount, productCount, disputeCount }
}
