import "@app/theme.css"
import { ref } from "vue"
import { cartCount } from "@app/store.js"

export default function setup({ router }) {
	const phone = ref("")
	const password = ref("")
	const remember = ref(true)
	const showPassword = ref(false)
	const errorMessage = ref("")

	function submitLogin() {
		const digits = phone.value.replace(/\D/g, "")
		if (digits.length < 9) {
			errorMessage.value = "يرجى إدخال رقم هاتف يمني صحيح (مثلاً: 771234567)"
			return
		}
		if (!password.value) {
			errorMessage.value = "يرجى إدخال كلمة المرور"
			return
		}
		errorMessage.value = ""
		router.push("/otp")
	}

	function forgotPassword() {
		errorMessage.value = ""
		router.push("/forgot-password")
	}

	return { phone, password, remember, showPassword, errorMessage, submitLogin, forgotPassword, cartCount }
}
