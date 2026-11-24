import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { approvalQueue, decideApproval } from "@app/store.js"

export default function setup() {
	const filter = ref("all")
	const current = ref(0)
	const checkSpecs = ref(true)
	const checkImages = ref(true)
	const checkSerial = ref(true)
	const checkPrice = ref(true)
	const note = ref("")

	const queue = computed(() =>
		approvalQueue
			.filter((item) => (filter.value === 'done' ? item.status !== 'pending' : item.status === 'pending'))
			.map((item) => ({ ...item, priceLabel: formatPrice(item.price) }))
	)
	const activeItem = computed(() => queue.value[Math.min(current.value, queue.value.length - 1)] || null)
	const canDecide = computed(() => activeItem.value && activeItem.value.status === 'pending')

	function decide(decision) {
		if (!activeItem.value) return
		decideApproval(activeItem.value.id, decision)
		note.value = ""
		if (current.value >= queue.value.length - 1) current.value = 0
	}
	function approve() { decide('approved') }
	function reject() { decide('rejected') }
	function requestEdit() { decide('needs_edit') }
	function selectItem(id) {
		const index = queue.value.findIndex((item) => item.id === id)
		if (index >= 0) current.value = index
	}

	return {
		filter, current, checkSpecs, checkImages, checkSerial, checkPrice, note,
		queue, activeItem, canDecide, approve, reject, requestEdit, selectItem,
	}
}
