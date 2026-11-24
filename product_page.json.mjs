import { ref, computed } from "vue"
import { products, formatPrice } from "@app/data.js"
import { reviews, addToCart, toggleWishlist, isWishlisted } from "@app/store.js"

export default function setup({ route }) {
	const id = route.query?.id || "s24-ultra"
	const product = products.find((item) => item.id === id) || products[0]
	const selectedColor = ref("#212121")
	const selectedSize = ref("256GB")
	const qty = ref(1)
	const activeImage = ref(0)
	const cartFeedback = ref("")
	const colorNames = {
		'#212121': 'أسود',
		'#546E7A': 'رمادي',
		'#B0BEC5': 'فضي',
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

	function addToCartCurrent() {
		addToCart(product, qty.value)
		cartFeedback.value = "تمت الإضافة للسلة"
		setTimeout(() => { cartFeedback.value = "" }, 2200)
	}

	return {
		product, selectedColor, selectedSize, qty, activeImage, cartFeedback,
		selectedColorName, unitPriceLabel, oldPriceLabel, totalLabel, galleryIcon,
		savedReviews, addToCartCurrent, toggleWishlist, isWishlisted,
	}
}
