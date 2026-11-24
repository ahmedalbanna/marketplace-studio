import { ref, computed } from "vue"
import { addVendorProduct } from "@app/store.js"

export default function setup({ router }) {
	const name = ref("")
	const category = ref("إلكترونيات")
	const subcategory = ref("هواتف ذكية")
	const brand = ref("")
	const description = ref("")
	const price = ref("")
	const oldPrice = ref("")
	const sku = ref("")
	const barcode = ref("")
	const stock = ref("")
	const weight = ref("")
	const dimensions = ref("")
	const fragile = ref(false)
	const errorMessage = ref("")

	const discountLabel = computed(() => {
		const p = Number(price.value || 0)
		const o = Number(oldPrice.value || 0)
		if (!p || !o || o <= p) return "لا يوجد خصم"
		return "%" + Math.round(((o - p) / o) * 100) + " خصم"
	})

	function collect(status) {
		return {
			name: name.value.trim() || "منتج جديد",
			category: category.value,
			subcategory: subcategory.value,
			brand: brand.value,
			description: description.value,
			price: Number(price.value || 0),
			oldPrice: Number(oldPrice.value || 0),
			sku: sku.value || "SKU-" + String(Date.now()).slice(-6),
			barcode: barcode.value,
			stock: Number(stock.value || 0),
			weight: weight.value,
			dimensions: dimensions.value,
			fragile: fragile.value,
			status: status,
		}
	}

	function submitProduct() {
		if (!name.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم المنتج"
			return
		}
		if (Number(price.value || 0) <= 0) {
			errorMessage.value = "يرجى إدخال سعر صحيح"
			return
		}
		addVendorProduct(collect("pending_admin"))
		router.push("/vendor/products")
	}

	function saveDraft() {
		addVendorProduct(collect("draft"))
		router.push("/vendor/products")
	}

	return {
		name, category, subcategory, brand, description, price, oldPrice, sku,
		barcode, stock, weight, dimensions, fragile, errorMessage, discountLabel,
		submitProduct, saveDraft,
	}
}
