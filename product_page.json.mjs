import "@app/theme.css"
import { ref, computed } from "vue"
import { products, formatPrice } from "@app/data.js"
import { reviews, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup({ route }) {
	const id = route.query?.id || "s24-ultra"
	const product = products.find((item) => item.id === id) || products[0]
	const selectedColor = ref("var(--souq-ink)")
	const selectedSize = ref("256GB")
	const qty = ref(1)
	const activeImage = ref(0)
	const cartFeedback = ref("")
	const colorNames = {
		'var(--souq-ink)': 'أسود',
		'var(--souq-ink-muted)': 'رمادي',
		'var(--souq-border-strong)': 'فضي',
	}
	const galleryIcons = [
		'lucide-smartphone',
		'lucide-camera',
		'lucide-headphones',
		'lucide-tablet',
	]
	const savedReviews = computed(() => reviews.filter((review) => review.productId === product.id))
	const selectedColorName = computed(() => colorNames[selectedColor.value] || selectedColor.value)
	const unitPriceLabel = computed(() => formatPrice(product.price))
	const oldPriceLabel = computed(() => product.oldPrice ? formatPrice(product.oldPrice) + " ر.ي" : "لا يوجد")
	const totalLabel = computed(() => formatPrice(Number(product.price || 0) * qty.value))
	const galleryIcon = computed(() => galleryIcons[activeImage.value] || 'lucide-smartphone')

	function notify(message) {
		cartFeedback.value = message
		setTimeout(() => { cartFeedback.value = "" }, 2200)
	}
	function addToCartCurrent() {
		const variant = selectedSize.value + " • " + selectedColorName.value
		addToCart(product, qty.value, variant)
		notify("تمت الإضافة للسلة")
	}
	async function shareProduct() {
		const url = window.location.href
		try {
			if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(url)
			notify("تم نسخ رابط المنتج")
		} catch (error) {
			notify("رابط المنتج جاهز للمشاركة")
		}
	}
	function resetProduct() {
		selectedColor.value = "var(--souq-ink)"
		selectedSize.value = "256GB"
		qty.value = 1
		activeImage.value = 0
		notify("تمت إعادة ضبط الاختيارات")
	}

	return {
		product, selectedColor, selectedSize, qty, activeImage, cartFeedback,
		selectedColorName, unitPriceLabel, oldPriceLabel, totalLabel, galleryIcon,
		savedReviews, addToCartCurrent, shareProduct, resetProduct,
		toggleWishlist, isWishlisted,
	}
}
