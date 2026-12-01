import "@app/theme.css"
import { ref, computed, onMounted, onUnmounted } from "vue"
import { cartCount } from "@app/store.js"

export default function setup({ router }) {
	const d1 = ref("")
	const d2 = ref("")
	const d3 = ref("")
	const d4 = ref("")
	const d5 = ref("")
	const d6 = ref("")
	const seconds = ref(59)
	const errorMessage = ref("")
	const cells = [d1, d2, d3, d4, d5, d6]

	const code = computed(() => cells.map((cell) => cell.value).join(""))
	const otpHint = computed(() => {
		const remaining = 6 - code.value.length
		return remaining > 0 ? "تبقى " + remaining + " أرقام لاكتمال الرمز" : "اكتمل الرمز بالكامل"
	})

	let timer = null
	onMounted(() => {
		timer = setInterval(() => {
			if (seconds.value > 0) seconds.value -= 1
		}, 1000)
	})
	onUnmounted(() => {
		if (timer) clearInterval(timer)
	})

	function fillDemo() {
		"482915".split("").forEach((digit, index) => {
			cells[index].value = digit
		})
		errorMessage.value = ""
	}

	function resendCode() {
		seconds.value = 59
	}

	function verifyOtp() {
		if (code.value.length < 6) {
			errorMessage.value = "يرجى إدخال الرمز المكون من 6 أرقام أو استخدام اللصق التلقائي"
			return
		}
		errorMessage.value = ""
		router.push("/home")
	}

	return {
		d1, d2, d3, d4, d5, d6, seconds, otpHint, errorMessage,
		fillDemo, resendCode, verifyOtp, cartCount,
	}
}
