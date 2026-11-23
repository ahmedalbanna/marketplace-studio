import { ref } from "vue"
import { cartCount } from "@app/store.js"

export default function setup({ router }) {
	const fullName = ref("")
	const phone = ref("")
	const password = ref("")
	const confirmPassword = ref("")
	const terms = ref(true)
	const errorMessage = ref("")

	function submitRegister() {
		if (!fullName.value.trim()) {
			errorMessage.value = "يرجى إدخال الاسم الكامل"
			return
		}
		if (phone.value.replace(/\D/g, "").length < 9) {
			errorMessage.value = "يرجى إدخال رقم هاتف يمني صحيح"
			return
		}
		if (password.value.length < 8) {
			errorMessage.value = "يجب أن تتكون كلمة المرور من 8 أحرف على الأقل"
			return
		}
		if (password.value !== confirmPassword.value) {
			errorMessage.value = "كلمتا المرور غير متطابقتان"
			return
		}
		if (!terms.value) {
			errorMessage.value = "يرجى الموافقة على الشروط والسياسة للمتابعة"
			return
		}
		errorMessage.value = ""
		router.push("/otp")
	}

	return {
		fullName, phone, password, confirmPassword, terms, errorMessage,
		submitRegister, cartCount,
	}
}
