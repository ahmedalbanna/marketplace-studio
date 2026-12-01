import "@app/theme.css"
import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { disputes, resolveDispute } from "@app/store.js"

export default function setup({ route, router }) {
	const caseList = disputes
	const currentId = ref(route.params?.id || (disputes[0] && disputes[0].id))
	const active = computed(() => disputes.find((d) => d.id === currentId.value) || disputes[0])
	const priceLabel = computed(() => active.value ? formatPrice(active.value.amount) : "0")
	const halfLabel = computed(() => active.value ? formatPrice(Math.round(Number(active.value.amount || 0) / 2)) : "0")
	const openCount = computed(() => disputes.filter((x) => x.status === 'open').length)
	const resolvedCount = computed(() => disputes.filter((x) => x.status !== 'open').length)
	const canResolve = computed(() => !!active.value && active.value.status === 'open')
	const evidenceLabel = computed(() => {
		const labels = ["صورة العلبة", "صورة الخدش", "رقم IMEI", "إيصال الاستلام", "تقرير الفحص"]
		const evidence = active.value?.evidence
		if (Array.isArray(evidence) && evidence.length) {
			return evidence.map((i) => labels[i] || `مرفق ${i + 1}`).join(" • ")
		}
		return "صورة العلبة • صورة الخدش • رقم IMEI"
	})
	const decision = ref("refund")
	const note = ref("")
	const resultMessage = ref("")

	function selectCase(id) {
		currentId.value = id
		resultMessage.value = ""
		router.push("/admin/disputes/" + id)
	}
	function resolve() {
		if (!active.value || !canResolve.value) return
		const labels = {
			refund: "استرداد كامل للمبلغ",
			partial: "استرداد جزئي (50%)",
			vendor: "صالح البائع",
			custom: "تسوية مخصصة",
		}
		active.value.resolution = decision.value
		active.value.resolutionLabel = labels[decision.value]
		resolveDispute(active.value.id, "resolved", note.value.trim())
		resultMessage.value = "تم إتمام التحكيم: " + labels[decision.value]
		note.value = ""
	}
	return {
		caseList, currentId, active, priceLabel, halfLabel,
		openCount, resolvedCount, canResolve, evidenceLabel,
		decision, note, resultMessage, selectCase, resolve,
	}
}
