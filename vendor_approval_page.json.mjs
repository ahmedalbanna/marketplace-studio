import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { approvalQueue, withdrawVendorProduct } from "@app/store.js"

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
	const canWithdraw = computed(() => activeItem.value && activeItem.value.status === 'pending')
	const statusLabel = computed(() => {
		const status = activeItem.value?.status
		if (status === 'approved') return 'تمت موافقة المنصة - المنتج جاهز للنشر'
		if (status === 'rejected') return 'تم رفض المنتج من المنصة'
		if (status === 'needs_edit') return 'تطلب المنصة تعديل المنتج'
		return 'قيد مراجعة المنصة'
	})

	function withdraw() {
		if (!activeItem.value) return
		withdrawVendorProduct(activeItem.value.id)
		current.value = 0
	}
	function selectItem(id) {
		const index = queue.value.findIndex((item) => item.id === id)
		if (index >= 0) current.value = index
	}

	return {
		filter, current, checkSpecs, checkImages, checkSerial, checkPrice, note,
		queue, activeItem, canWithdraw, statusLabel, withdraw, selectItem,
	}
}
