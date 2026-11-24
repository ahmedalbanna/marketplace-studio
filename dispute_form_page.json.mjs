import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { orders, addDispute } from "@app/store.js"

export default function setup({ router }) {
	const reason = ref("Product Damaged")
	const detail = ref("")
	const resolution = ref("refund")
	const errorMessage = ref("")
	const charCount = computed(() => detail.value.length)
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
				tone: latest.items?.[0]?.tone || "#E3F2FD",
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
			tone: "#E3F2FD",
		}
	})

	function submitDispute() {
		if (detail.value.trim().length < 10) {
			errorMessage.value = "يرجى كتابة تفاصيل المشكلة بوضوح (10 أحرف على الأقل)"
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
			tracking: "TRK-889021",
		})
		router.push("/admin/disputes/" + created.id)
	}

	return { reason, detail, resolution, errorMessage, charCount, disputeOrder, submitDispute }
}
