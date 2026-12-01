import "@app/theme.css"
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
	const statusMap = {
		pending: ["قيد مراجعة المنصة", "var(--souq-primary-soft)", "var(--souq-primary)"],
		approved: ["موافقة المنصة", "var(--souq-success-soft)", "var(--souq-success)"],
		rejected: ["مرفوض", "var(--souq-danger-soft)", "var(--souq-danger)"],
		needs_edit: ["يحتاج تعديل", "var(--souq-warning-soft)", "var(--souq-warning)"],
	}
	const allCount = computed(() => approvalQueue.length)
	const pendingCount = computed(() => approvalQueue.filter((item) => item.status === 'pending').length)
	const approvedCount = computed(() => approvalQueue.filter((item) => item.status === 'approved').length)
	const rejectedCount = computed(() => approvalQueue.filter((item) => item.status === 'rejected' || item.status === 'needs_edit').length)
	const electronicsCount = computed(() => approvalQueue.filter((item) => item.category === 'electronics').length)
	const fashionCount = computed(() => approvalQueue.filter((item) => item.category === 'fashion').length)

	const queue = computed(() =>
		approvalQueue
			.filter((item) => (filter.value === 'done' ? item.status !== 'pending' : filter.value === 'all' ? true : item.category === filter.value))
			.map((item) => {
				const status = statusMap[item.status] || statusMap.pending
				return {
					...item,
					priceLabel: formatPrice(item.price),
					statusLabel: status[0],
					statusBg: status[1],
					statusColor: status[2],
				}
			})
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
	const reviewPosition = computed(() => {
		if (!activeItem.value || !queue.value.length) return 'لا توجد منتجات للمراجعة'
		const index = queue.value.findIndex((item) => item.id === activeItem.value.id) + 1
		return 'منتج ' + index + ' من ' + queue.value.length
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
		allCount, pendingCount, approvedCount, rejectedCount, electronicsCount, fashionCount,
		queue, activeItem, canWithdraw, statusLabel, reviewPosition, withdraw, selectItem,
	}
}
