import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { cartCount, cartTotal, address, placeOrder } from "@app/store.js"

export default function setup({ router }) {
	const payment = ref("wallet")
	const totalLabel = computed(() => formatPrice(cartTotal.value) + " ر.ي")
	const addressLabel = computed(() => {
		const saved = address.value
		if (!saved) return "لم تقم بإضافة عنوان توصيل بعد"
		return [saved.city, saved.district, saved.street].filter(Boolean).join("، ")
	})
	const addressPhone = computed(() =>
		address.value ? "+967 " + (address.value.recipientPhone || "") : "أضف عنواناً لضمان وصول طلبك"
	)
	const addressAction = computed(() => (address.value ? "تغيير" : "إضافة"))

	function confirmOrder() {
		const order = placeOrder()
		if (order) router.push("/orders")
	}

	return { payment, cartCount, totalLabel, addressLabel, addressPhone, addressAction, confirmOrder }
}
