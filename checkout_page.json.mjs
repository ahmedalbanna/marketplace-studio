import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { cart, cartCount, cartTotal, address, placeOrder } from "@app/store.js"

export default function setup({ router }) {
	const payment = ref("wallet")
	const totalLabel = computed(() => formatPrice(cartTotal.value) + " ر.ي")
	const checkoutItems = computed(() =>
		cart.map((item) => ({
			...item,
			lineTotal: formatPrice(Number(item.price || 0) * Number(item.qty || 0)),
		}))
	)
	const addressLabel = computed(() => {
		const saved = address.value
		if (!saved) return "لم تقم بإضافة عنوان توصيل بعد"
		return [saved.city, saved.district, saved.street].filter(Boolean).join("، ")
	})
	const formError = ref("")
	const addressPhone = computed(() => {
		if (formError.value) return formError.value
		return address.value ? "+967 " + (address.value.recipientPhone || "") : "أضف عنواناً لضمان وصول طلبك"
	})
	const addressAction = computed(() => (address.value ? "تغيير" : "إضافة"))

	function confirmOrder() {
		if (!address.value) {
			formError.value = "يرجى إضافة عنوان توصيل قبل تأكيد الطلب"
			router.push("/address")
			return
		}
		formError.value = ""
		const order = placeOrder()
		if (order) router.push("/checkout/success?id=" + order.id)
	}

	return {
		payment, cartCount, totalLabel, checkoutItems, addressLabel,
		addressPhone, addressAction, formError, confirmOrder,
	}
}
