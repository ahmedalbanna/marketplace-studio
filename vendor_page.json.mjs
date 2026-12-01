import "@app/theme.css"
import { ref } from "vue"
import { cartCount } from "@app/store.js"

export default function setup() {
	const storeName = ref("")
	const ownerName = ref("")
	const phone = ref("")
	const city = ref("")
	const category = ref("")
	const submitted = ref(false)
	const errorMessage = ref("")

	function submitApplication() {
		errorMessage.value = ""
		if (!storeName.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم المتجر"
			return
		}
		if (!ownerName.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم المالك"
			return
		}
		if (phone.value.replace(/\D/g, "").length < 9) {
			errorMessage.value = "يرجى إدخال رقم هاتف صحيح"
			return
		}
		if (!city.value.trim()) {
			errorMessage.value = "يرجى إدخال المدينة"
			return
		}
		if (!category.value.trim()) {
			errorMessage.value = "يرجى تحديد نوع المنتجات"
			return
		}
		submitted.value = true
	}

	return {
		storeName, ownerName, phone, city, category,
		submitted, errorMessage, submitApplication, cartCount,
	}
}
