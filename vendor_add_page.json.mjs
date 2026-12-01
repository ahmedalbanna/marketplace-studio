import "@app/theme.css"
import { ref, computed } from "vue"
import { addVendorProduct, updateVendorProduct, vendorProducts } from "@app/store.js"

export default function setup({ route, router }) {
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
	const photos = ref([
		{ id: 1, label: "صورة 1" },
		{ id: 2, label: "صورة 2" },
	])
	const errorMessage = ref("")
	const editId = route.query?.id || route.params?.id || ""
	const editing = editId ? vendorProducts.find((item) => item.id === editId) : null
	if (editing) {
		name.value = editing.name || ""
		category.value = editing.category || "إلكترونيات"
		subcategory.value = editing.subcategory || "هواتف ذكية"
		brand.value = editing.brand || ""
		description.value = editing.description || ""
		price.value = String(editing.price || "")
		oldPrice.value = String(editing.oldPrice || "")
		sku.value = editing.sku || ""
		barcode.value = editing.barcode || ""
		stock.value = String(editing.stock || "")
		weight.value = editing.weight || ""
		dimensions.value = editing.dimensions || ""
		fragile.value = Boolean(editing.fragile)
		photos.value = Array.isArray(editing.photos)
			? editing.photos.map((label, index) => ({ id: index + 1, label }))
			: [{ id: 1, label: "صورة 1" }]
	}
	const isEditing = computed(() => !!editing)

	const discountLabel = computed(() => {
		const p = Number(price.value || 0)
		const o = Number(oldPrice.value || 0)
		if (!p || !o || o <= p) return "لا يوجد خصم"
		return "%" + Math.round(((o - p) / o) * 100) + " خصم"
	})
	const nameReady = computed(() => !!name.value.trim())
	const priceReady = computed(() => Number(price.value || 0) > 0)
	const skuReady = computed(() => !!sku.value.trim())
	const stockReady = computed(() => Number(stock.value || 0) > 0)
	const photosReady = computed(() => photos.value.length > 0)
	const readyCount = computed(() => [
		nameReady.value, priceReady.value, skuReady.value, stockReady.value, photosReady.value,
	].filter(Boolean).length)

	function addPhoto() {
		if (photos.value.length >= 5) return
		photos.value.push({ id: Date.now(), label: "صورة جديدة" })
	}
	function removePhoto(id) {
		const index = photos.value.findIndex((photo) => photo.id === id)
		if (index >= 0) photos.value.splice(index, 1)
	}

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
			photos: photos.value.map((photo) => photo.label),
			status: status,
		}
	}

	function persistProduct(status) {
		const data = collect(status)
		if (editing) {
			updateVendorProduct(editing.id, data)
		} else {
			addVendorProduct(data)
		}
		router.push("/vendor/products")
	}
	function submitProduct() {
		errorMessage.value = ""
		if (!name.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم المنتج"
			return
		}
		if (Number(price.value || 0) <= 0) {
			errorMessage.value = "يرجى إدخال سعر صحيح"
			return
		}
		if (!sku.value.trim()) {
			errorMessage.value = "يرجى إدخال رمز SKU"
			return
		}
		if (Number(stock.value || 0) <= 0) {
			errorMessage.value = "يرجى إدخال كمية متوفرة صحيحة"
			return
		}
		if (!photos.value.length) {
			errorMessage.value = "يرجى إضافة صورة واحدة على الأقل"
			return
		}
		persistProduct("pending_admin")
	}

	function saveDraft() {
		persistProduct("draft")
	}

	return {
		name, category, subcategory, brand, description, price, oldPrice, sku,
		barcode, stock, weight, dimensions, fragile, photos, errorMessage, discountLabel,
		nameReady, priceReady, skuReady, stockReady, photosReady, readyCount,
		addPhoto, removePhoto, submitProduct, saveDraft, isEditing, editId,
	}
}
