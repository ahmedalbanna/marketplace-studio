import "@app/theme.css"

import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { cartCount, cartTotal, address, addresses, saveAddress } from "@app/store.js"

export default function setup({ route, router }) {
	const addressType = ref("home")
	const totalLabel = computed(() => formatPrice(cartTotal.value) + " ر.ي")
	const recipientName = ref("")
	const recipientPhone = ref("")
	const city = ref("صنعاء")
	const district = ref("صنعاء القديمة")
	const street = ref("")
	const building = ref("")
	const landmark = ref("")
	const isDefault = ref(true)
	const errorMessage = ref("")
	const coverageLabel = computed(() => {
		const areas = {
			"صنعاء": "صنعاء القديمة - صنعاء الجديدة",
			"عدن": "كريتر - المنصورة",
			"تعز": "المظفر - القاهرة",
			"الحديدة": "الميناء - الجامعة",
			"إب": "المركز - الجبلة",
		}
		return "تغطية توصيل سريعة خلال 24 ساعة • نطاق " + (areas[city.value] || city.value)
	})

	const editingId = route.query?.id || ""
	const editing = addresses.find((item) => item.id === editingId)
	const existing = editing || address.value
	if (existing) {
		addressType.value = existing.addressType || "home"
		recipientName.value = existing.recipientName || ""
		recipientPhone.value = existing.recipientPhone || ""
		city.value = existing.city || "صنعاء"
		district.value = existing.district || "صنعاء القديمة"
		street.value = existing.street || ""
		building.value = existing.building || ""
		landmark.value = existing.landmark || ""
		isDefault.value = existing.isDefault !== false
	}

	function saveDeliveryAddress() {
		if (!recipientName.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم المستلم"
			return
		}
		if (recipientPhone.value.replace(/\D/g, "").length < 9) {
			errorMessage.value = "يرجى إدخال رقم هاتف صحيح للمستلم"
			return
		}
		if (!street.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم الشارع أو الحي"
			return
		}
		saveAddress({
			id: editingId || undefined,
			label: editing?.label || (addressType.value === 'work' ? 'العمل' : 'المنزل'),
			addressType: addressType.value,
			recipientName: recipientName.value,
			recipientPhone: recipientPhone.value,
			city: city.value,
			district: district.value,
			street: street.value,
			building: building.value,
			landmark: landmark.value,
			isDefault: isDefault.value,
		})
		errorMessage.value = ""
		router.push(editingId ? "/addresses" : "/checkout")
	}

	return {
		addressType, recipientName, recipientPhone, city, district, street,
		building, landmark, isDefault, errorMessage, totalLabel, coverageLabel,
		saveDeliveryAddress, cartCount, editingId,
	}
}
