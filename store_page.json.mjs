import "@app/theme.css"
import { ref, computed } from "vue"
import { stores, products, formatPrice } from "@app/data.js"
import { cartCount, addToCart, toggleWishlist, isWishlisted, isFollowingStore, toggleFollowStore } from "@app/store.js"

export default function setup({ route, router }) {
	const activeStoreId = ref(route.query?.id || stores[0].id)
	const following = computed(() => isFollowingStore(activeStoreId.value))
	const contactMessage = ref("")
	const shareMessage = ref("")

	const activeStore = computed(() => stores.find((item) => item.id === activeStoreId.value) || stores[0])
	const storeProducts = computed(() =>
		products
			.filter((item) => item.category === activeStore.value.category)
			.map((item) => ({ ...item, priceLabel: formatPrice(item.price) }))
	)
	const productsCount = computed(() => storeProducts.value.length)
	const reviewsCount = computed(() =>
		storeProducts.value.reduce((sum, item) => sum + Number(item.reviews || 0), 0)
	)
	const subcategoryLabel = computed(() => activeStore.value.subcategories.join(" • "))
	const storeDescription = computed(() =>
		"متجر " + activeStore.value.name + " متخصص في " + activeStore.value.category +
		"، يقدم منتجات مختارة بعناية مع توصيل موثوق وخدمة عملاء باللغة العربية."
	)

	function selectStore(id) {
		activeStoreId.value = id
		router.push('/store/' + id)
		contactMessage.value = ""
		shareMessage.value = ""
	}
	function toggleFollow() {
		toggleFollowStore(activeStoreId.value)
	}
	async function shareStore() {
		try {
			if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(window.location.href)
			shareMessage.value = "تم نسخ رابط المتجر"
		} catch (error) {
			shareMessage.value = "رابط المتجر جاهز للمشاركة"
		}
		setTimeout(() => { shareMessage.value = "" }, 2200)
	}
	function contactStore() {
		router.push('/messages?store=' + activeStoreId.value)
	}

	return {
		stores, activeStoreId, activeStore, storeProducts, productsCount, reviewsCount,
		subcategoryLabel, storeDescription, following, contactMessage, shareMessage,
		cartCount, selectStore, toggleFollow, shareStore, contactStore,
		addToCart, toggleWishlist, isWishlisted,
	}
}
