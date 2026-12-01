import "@app/theme.css"
import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { orders, addDispute } from "@app/store.js"

export default function setup({ router }) {
	const reason = ref("Product Damaged")
	const detail = ref("")
	const resolution = ref("refund")
	const evidence = ref([])
	const errorMessage = ref("")
	const charCount = computed(() => detail.value.length)
	const evidenceCount = computed(() => evidence.value.length)
	const disputeOrder = computed(() => {
		const latest = orders[0]
		if (latest) {
			return {
				id: latest.id,
				product: latest.items?.[0]?.name || "منتج الطلب",
				vendor: latest.items?.[0]?.vendor || "متجر اليمن",
				date: latest.date,
				amount: latest.total,
				amountLabel: formatPrice(latest.total),
				icon: latest.items?.[0]?.icon || "lucide-package",
				tone: latest.items?.[0]?.tone || "var(--souq-primary-soft)",
			}
		}
		return {
			id: "ORD-2024-0001",
			product: "سامسونج جالاكسي S24 Ultra 256GB",
			vendor: "متجر محمد للإلكترونيات",
			date: "14 أكتوبر 2024",
			amount: 302500,
			amountLabel: formatPrice(302500),
			icon: "lucide-smartphone",
			tone: "var(--souq-primary-soft)",
		}
	})

	function toggleEvidence(index) {
		if (evidence.value.includes(index)) {
			evidence.value = evidence.value.filter((i) => i !== index)
		} else if (evidence.value.length < 5) {
			evidence.value = [...evidence.value, index]
		}
	}

	function submitDispute() {
		errorMessage.value = ""
		if (detail.value.trim().length < 10) {
			errorMessage.value = "يرجى كتابة تفاصيل المشكلة بوضوح (10 أحرف على الأقل)"
			return
		}
		if (detail.value.trim().length > 250) {
			errorMessage.value = "يجب ألا تتجاوز التفاصيل 250 حرفاً"
			return
		}
		if (!evidence.value.length) {
			errorMessage.value = "يرجى إرفاق دليل صوري واحد على الأقل"
			return
		}
		const labels = { refund: "استرداد كامل المبلغ", replace: "استبدال المنتج", partial: "استرداد جزئي" }
		const order = disputeOrder.value
		const created = addDispute({
			order: order.id,
			product: order.product,
			buyer: "أحمد محمد الكبسي",
			vendor: order.vendor,
			amount: order.amount,
			city: "صنعاء",
			reason: reason.value,
			detail: detail.value.trim(),
			resolution: resolution.value,
			resolutionLabel: labels[resolution.value] || "استرداد كامل المبلغ",
			evidence: evidence.value.slice(),
			tracking: "TRK-889021",
		})
		router.push("/disputes/" + created.id)
	}

	return {
		reason, detail, resolution, evidence, errorMessage,
		charCount, evidenceCount, disputeOrder, toggleEvidence, submitDispute,
	}
}
