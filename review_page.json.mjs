import { ref, computed } from "vue"
import { products, formatPrice } from "@app/data.js"
import { cartCount, points, awardPoints } from "@app/store.js"

export default function setup({ route, router }) {
	const id = route.params?.id || "s24-ultra"
	const product = products.find((item) => item.id === id) || products[0]

	const rating = ref(5)
	const reviewText = ref("")
	const tags = ref([])
	const photos = ref([
		{ id: 1, label: "صورة 1" },
		{ id: 2, label: "صورة 2" },
	])
	const recommend = ref(true)
	const errorMessage = ref("")

	const ratingLabel = computed(() => {
		const labels = ["ضعيف", "مقبول", "جيد", "جيد جداً", "ممتاز جداً"]
		return labels[Math.max(0, Math.min(4, rating.value - 1))] + " (" + rating.value + "/5)"
	})

	function tagActive(label) {
		return tags.value.includes(label)
	}

	function toggleTag(label) {
		const index = tags.value.indexOf(label)
		if (index >= 0) tags.value.splice(index, 1)
		else tags.value.push(label)
	}

	function addPhoto() {
		if (photos.value.length >= 5) return
		photos.value.push({ id: Date.now(), label: "صورة جديدة" })
	}

	function removePhoto(id) {
		const index = photos.value.findIndex((photo) => photo.id === id)
		if (index >= 0) photos.value.splice(index, 1)
	}

	function submitReview() {
		if (!reviewText.value.trim()) {
			errorMessage.value = "يرجى كتابة رأيك قبل إرسال التقييم"
			return
		}
		awardPoints(50)
		errorMessage.value = ""
		router.push("/orders")
	}

	return {
		product, formatPrice, rating, ratingLabel, reviewText, tags, photos,
		recommend, errorMessage, tagActive, toggleTag, addPhoto, removePhoto,
		submitReview, cartCount, points,
	}
}
