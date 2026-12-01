import "@app/theme.css"
import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { adminApprovalQueue, decideAdminApproval } from "@app/store.js"

export default function setup() {
	const filter = ref("all")
	const currentId = ref("AA-1")
	const note = ref("")
	const resultMessage = ref("")
	const pendingCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'pending').length)
	const allCount = computed(() => adminApprovalQueue.length)
	const approvedCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'approved').length)
	const revisedCount = computed(() => adminApprovalQueue.filter((x) => x.status === 'rejected' || x.status === 'needs_edit').length)
	const countCategory = (category) => adminApprovalQueue.filter((x) => x.status === 'pending' && x.category === category).length
	const electronicsCount = computed(() => countCategory('electronics'))
	const energyCount = computed(() => countCategory('energy'))
	const foodCount = computed(() => countCategory('food'))
	const fashionCount = computed(() => countCategory('fashion'))
	const queue = computed(() =>
		adminApprovalQueue
			.filter((x) => {
				if (filter.value === 'done') return x.status !== 'pending'
				if (filter.value === 'all') return true
				return x.status === 'pending' && x.category === filter.value
			})
			.map((x) => ({ ...x, priceLabel: formatPrice(x.price) }))
	)
	const active = computed(() => adminApprovalQueue.find((x) => x.id === currentId.value) || queue.value[0] || null)
	const canDecide = computed(() => active.value && active.value.status === 'pending')
	const priceLabel = computed(() => active.value ? formatPrice(active.value.price) : "0")
	const oldLabel = computed(() => active.value && active.value.oldPrice ? formatPrice(active.value.oldPrice) + " ر.ي" : "لا يوجد")
	const reviewPosition = computed(() => {
		if (!active.value || !queue.value.length) return 'لا توجد منتجات للمراجعة'
		const index = queue.value.findIndex((x) => x.id === active.value.id) + 1
		return `منتج ${index} من ${queue.value.length} • ${pendingCount.value} بانتظار التدقيق`
	})

	function selectCase(id) {
		currentId.value = id
		resultMessage.value = ""
	}
	function decide(status) {
		if (!active.value) return
		active.value.reviewNote = note.value
		decideAdminApproval(active.value.id, status)
		resultMessage.value = status === 'approved' ? 'تم اعتماد المنتج وطرحه في السوق' : status === 'rejected' ? 'تم رفض المنتج وإشعار التاجر' : 'تم طلب تعديل السعر أو المواصفات'
		note.value = ""
	}
	function approve() { decide('approved') }
	function reject() { decide('rejected') }
	function requestEdit() { decide('needs_edit') }
	return {
		filter, currentId, note, resultMessage,
		pendingCount, allCount, approvedCount, revisedCount,
		electronicsCount, energyCount, foodCount, fashionCount, reviewPosition,
		queue, active, canDecide, priceLabel, oldLabel,
		selectCase, approve, reject, requestEdit,
	}
}
