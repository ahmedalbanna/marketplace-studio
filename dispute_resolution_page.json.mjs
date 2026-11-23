import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { disputes, resolveDispute } from "@app/store.js"

export default function setup({ route, router }) {
	const caseList = disputes
	const currentId = ref(route.params?.id || (disputes[0] && disputes[0].id))
	const active = computed(() => disputes.find((d) => d.id === currentId.value) || disputes[0])
	const priceLabel = computed(() => active.value ? formatPrice(active.value.amount) : "0")
	const decision = ref("refund")
	const note = ref("")
	const resultMessage = ref("")

	function selectCase(id) {
		currentId.value = id
		resultMessage.value = ""
		router.push("/admin/disputes/" + id)
	}
	function resolve() {
		if (!active.value) return
		resolveDispute(active.value.id, "resolved", note.value.trim())
		resultMessage.value = "تم إتمام التحكيم وإطلاق المبلغ بنجاح"
	}
	return { caseList, currentId, active, priceLabel, decision, note, resultMessage, selectCase, resolve }
}
