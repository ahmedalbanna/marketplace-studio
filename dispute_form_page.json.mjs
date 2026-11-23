import { ref, computed } from "vue"
import { addDispute } from "@app/store.js"

export default function setup({ router }) {
	const reason = ref("Product Damaged")
	const detail = ref("")
	const resolution = ref("refund")
	const errorMessage = ref("")
	const charCount = computed(() => detail.value.length)

	function submitDispute() {
		if (detail.value.trim().length < 10) {
			errorMessage.value = "يرجى كتابة تفاصيل المشكلة بوضوح (10 أحرف على الأقل)"
			return
		}
		const labels = { refund: "استرداد كامل المبلغ", replace: "استبدال المنتج", partial: "استرداد جزئي" }
		const created = addDispute({
			order: "ORD-2024-0001",
			product: "سامسونج جالاكسي S24 Ultra 256GB",
			buyer: "أحمد محمد الكبسي",
			vendor: "متجر محمد للإلكترونيات",
			amount: 302500,
			city: "صنعاء",
			reason: reason.value,
			detail: detail.value.trim(),
			resolution: resolution.value,
			resolutionLabel: labels[resolution.value] || "استرداد كامل المبلغ",
			tracking: "TRK-889021",
		})
		router.push("/admin/disputes/" + created.id)
	}

	return { reason, detail, resolution, errorMessage, charCount, submitDispute }
}
