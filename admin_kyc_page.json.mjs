import { ref, computed } from "vue"
import { adminKycQueue, decideAdminKyc } from "@app/store.js"

export default function setup() {
	const filter = ref("pending")
	const currentId = ref("KY-1")
	const note = ref("")
	const reason = ref("")
	const resultMessage = ref("")
	const pendingCount = computed(() => adminKycQueue.filter((x) => x.status === 'pending').length)
	const approvedCount = computed(() => adminKycQueue.filter((x) => x.status === 'approved').length)
	const rejectedCount = computed(() => adminKycQueue.filter((x) => x.status === 'rejected' || x.status === 'needs_info').length)
	const queue = computed(() => adminKycQueue.filter((x) => (filter.value === 'pending' ? x.status === 'pending' : filter.value === 'done' ? x.status !== 'pending' : true)))
	const active = computed(() => adminKycQueue.find((x) => x.id === currentId.value) || queue.value[0] || null)
	const canDecide = computed(() => active.value && active.value.status === 'pending')

	function selectCase(id) {
		currentId.value = id
		resultMessage.value = ""
	}
	function decide(status) {
		if (!active.value) return
		decideAdminKyc(active.value.id, status)
		resultMessage.value = status === 'approved' ? 'تم توثيق التاجر وإشعاره' : status === 'rejected' ? 'تم رفض الطلب وإرسال الأسباب' : 'تم طلب وثائق إضافية من التاجر'
	}
	function approve() { decide('approved') }
	function reject() { decide('rejected') }
	function requestInfo() { decide('needs_info') }
	return { filter, currentId, note, reason, resultMessage, pendingCount, approvedCount, rejectedCount, queue, active, canDecide, selectCase, approve, reject, requestInfo }
}
