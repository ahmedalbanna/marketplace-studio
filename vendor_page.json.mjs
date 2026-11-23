import { ref } from "vue"
import { cartCount } from "@app/store.js"

export default function setup() {
	const storeName = ref("")
	const ownerName = ref("")
	const phone = ref("")
	const city = ref("")
	const category = ref("")
	const submitted = ref(false)

	function submitApplication() {
		if (!storeName.value || !phone.value) return
		submitted.value = true
	}

	return { storeName, ownerName, phone, city, category, submitted, submitApplication, cartCount }
}
