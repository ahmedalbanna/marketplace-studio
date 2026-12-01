import "@app/theme.css"
import { ref, computed } from "vue"
import { cartCount } from "@app/store.js"

export default function setup({ router }) {
	const fullName = ref("")
	const phone = ref("")
	const password = ref("")
	const confirmPassword = ref("")
	const terms = ref(true)
	const errorMessage = ref("")
	const passwordScore = computed(() => {
		const value = password.value
		let score = 0
		if (value.length >= 8) score += 1
		if (value.length >= 12) score += 1
		if (/[0-9]/.test(value)) score += 1
		if (/[^A-Za-z0-9]/.test(value)) score += 1
		return score
	})
	const strengthLabel = computed(() => [
		"أدخل كلمة المرور", "ضعيفة", "متوسطة", "قوية", "قوية جداً",
	][passwordScore.value])
	const confirmHint = computed(() => {
		if (!confirmPassword.value) return "كلمتا المرور متطابقتان تماماً"
		return password.value === confirmPassword.value
			? "كلمتا المرور متطابقتان"
			: "كلمتا المرور غير متطابقتان"
	})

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
		passwordScore, strengthLabel, confirmHint,
		submitRegister, cartCount,
	}
}
