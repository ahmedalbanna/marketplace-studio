import { products, formatPrice } from "@app/data.js"

import { reactive, computed, ref, watch } from "vue"

const CATEGORY_IDS = {
	'إلكترونيات': 'electronics',
	'أزياء': 'fashion',
	'عناية وبشرة': 'beauty',
	'منتجات منزلية': 'home',
	'بن ومشروبات': 'coffee',
}

const STORAGE_KEY = "souq_marketplace_state_v1"

const STATE_VERSION = 2

function loadState() {
	try {
		const raw = localStorage.getItem(STORAGE_KEY)
		if (raw) {
			const parsed = JSON.parse(raw)
			if (parsed && parsed.version === STATE_VERSION) return parsed
		}
	} catch (error) {
		// Storage may be unavailable; fall back to in-memory state.
	}
	return {}
}

const saved = loadState()

export const cart = reactive(Array.isArray(saved.cart) ? saved.cart : [])
export const wishlist = reactive(Array.isArray(saved.wishlist) ? saved.wishlist : [])
export const orders = reactive(Array.isArray(saved.orders) ? saved.orders : [])
export const address = ref(saved.address || null)
export const points = ref(Number(saved.points || 0))
export const reviews = reactive(Array.isArray(saved.reviews) ? saved.reviews : [])
const seedAddresses = [
	{
		id: 'addr-1',
		label: 'المنزل',
		addressType: 'home',
		recipientName: 'أحمد محمد الكبسي',
		recipientPhone: '771234567',
		city: 'صنعاء',
		district: 'صنعاء الجديدة',
		street: 'شارع النصر',
		building: 'عمارة 12',
		landmark: 'بجوار مسجد السلام',
		isDefault: true,
	},
	{
		id: 'addr-2',
		label: 'العمل',
		addressType: 'work',
		recipientName: 'أحمد محمد الكبسي',
		recipientPhone: '771234567',
		city: 'عدن',
		district: 'المنصورة',
		street: 'شارع الزعفران',
		building: 'مكتب 4',
		landmark: 'قرب البنك',
		isDefault: false,
	},
]

const seedNotifications = [
	{ id: 'NT-1', title: 'تم تأكيد طلبك', detail: 'الطلب قيد التجهيز وسيصلك قريباً', icon: 'lucide-package-check', time: 'منذ 5 دقائق', read: false, route: '/orders' },
	{ id: 'NT-2', title: 'خصم جديد', detail: 'خصم 10% على الطلبات فوق 20,000 ر.ي', icon: 'lucide-tag', time: 'منذ ساعة', read: false, route: '/explore' },
	{ id: 'NT-3', title: 'مراجعة منتج', detail: 'يمكنك تقييم سماعات سبأ الآن', icon: 'lucide-star', time: 'أمس', read: true, route: '/review/earbuds' },
]

const seedMessageThreads = [
	{
		id: 'TH-1',
		storeId: 'saba',
		store: 'إلكترونيات سبأ',
		subject: 'سماعات سبأ',
		unread: 1,
		messages: [
			{ id: 'M-1', from: 'vendor', text: 'مرحباً، الضمان ساري لمدة سنة كاملة.', time: '10:30' },
		],
	},
]

const seedReturns = [
	{ id: 'RET-1', order: 'ORD-2024-0001', product: 'سامسونج جالاكسي S24 Ultra 256GB', status: 'pickup', stage: 2, tracking: 'RET-44120', refund: 302500, updated: 'اليوم 09:20' },
]
const seedPayoutRequests = [
	{ id: 'PAY-001', vendor: 'متجر محمد للإلكترونيات', bank: 'بنك الكريمي الإسلامي', amount: 528460, status: 'pending', date: '12 يناير 2024' },
	{ id: 'PAY-002', vendor: 'أزياء صنعاء', bank: 'بنك التضامن الإسلامي', amount: 312800, status: 'pending', date: '5 يناير 2024' },
]

export const payoutRequests = reactive(Array.isArray(saved.payoutRequests) ? saved.payoutRequests : seedPayoutRequests)

export const addresses = reactive(Array.isArray(saved.addresses) ? saved.addresses : seedAddresses)
export const followedStores = reactive(Array.isArray(saved.followedStores) ? saved.followedStores : [])
export const notifications = reactive(Array.isArray(saved.notifications) ? saved.notifications : seedNotifications)
export const messageThreads = reactive(Array.isArray(saved.messageThreads) ? saved.messageThreads : seedMessageThreads)
export const returnRequests = reactive(Array.isArray(saved.returnRequests) ? saved.returnRequests : seedReturns)
export const coupon = ref(saved.coupon || null)
export const themeMode = ref(saved.themeMode === 'dark' ? 'dark' : 'light')

if (typeof document !== 'undefined') {
	watch(themeMode, (mode) => {
		document.documentElement.dataset.theme = mode
	}, { immediate: true })
}

export function setThemeMode(mode) {
	themeMode.value = mode === 'dark' ? 'dark' : 'light'
	persist()
}

export function toggleThemeMode() {
	setThemeMode(themeMode.value === 'dark' ? 'light' : 'dark')
}

function syncPrimaryAddress() {
	const primary = addresses.find((item) => item.isDefault) || addresses[0]
	address.value = primary ? { ...primary } : null
}

if (!address.value && addresses.length) syncPrimaryAddress()

const seedVendorProducts = [
	{ id: 'vp-1', name: 'سامسونج جالاكسي S24 Ultra', sku: 'SAM-S24U-512-TI', price: 150000, oldPrice: 190000, stock: 15, status: 'active', icon: 'lucide-smartphone', tone: 'var(--souq-primary-soft)', views: 1240, orders: 6 },
	{ id: 'vp-2', name: 'غطاء سيليكون لآيفون 15', sku: 'CS-SIL-01', price: 5000, stock: 0, status: 'rejected', icon: 'lucide-smartphone', tone: 'var(--souq-surface-alt)', views: 860, orders: 1 },
	{ id: 'vp-3', name: 'محول طاقة شمسية 3.5KW', sku: 'SOL-3.5-KW', price: 185000, stock: 8, status: 'active', icon: 'lucide-sun', tone: 'var(--souq-warning-soft-2)', views: 512, orders: 3 },
	{ id: 'vp-4', name: 'باور بنك 30,000mAh', sku: 'PB-30K-YEM', price: 24500, stock: 25, status: 'active', icon: 'lucide-battery-charging', tone: 'var(--souq-success-soft)', views: 430, orders: 9 },
]

const seedVendorOrders = [
	{ id: 'ORD-001', customer: 'أحمد محمد الكبسي', city: 'صنعاء', product: 'سامسونج جالاكسي S24 Ultra (512GB)', total: 302500, status: 'new', time: '12 دقيقة', phone: '+967 771 234 567' },
	{ id: 'ORD-002', customer: 'خالد عبدالله', city: 'عدن', product: 'آيفون 13 برو (256GB)', total: 150000, status: 'preparing', time: '45 دقيقة', phone: '+967 733 456 789', cod: true },
	{ id: 'ORD-003', customer: 'منى أحمد', city: 'تعز', product: 'باور بنك 65W', total: 89000, status: 'shipped', time: 'ساعتان', phone: '+967 712 345 678', tracking: 'TRK-88902-YE' },
	{ id: 'ORD-004', customer: 'سالم بدر', city: 'الحديدة', product: 'عطر عود يمني فاخر', total: 90000, status: 'delivered', time: 'أمس', phone: '+967 777 888 999' },
]

const seedApprovalQueue = [
	{ id: 'AP-1', name: 'آيفون 15 Pro Max 256GB', sku: 'IP15PM-256-YE', price: 450000, vendor: 'متجر محمد للإلكترونيات', tone: 'var(--souq-primary-soft)', icon: 'lucide-smartphone', status: 'pending' },
	{ id: 'AP-2', name: 'شاحن GaN 65W سريع', sku: 'GAN-65W-C', price: 18500, vendor: 'طاقة صنعاء', tone: 'var(--souq-warning-soft)', icon: 'lucide-battery-charging', status: 'pending' },
]

export const vendorProducts = reactive(Array.isArray(saved.vendorProducts) ? saved.vendorProducts : seedVendorProducts)
export const vendorOrders = reactive(Array.isArray(saved.vendorOrders) ? saved.vendorOrders : seedVendorOrders)
export const approvalQueue = reactive(Array.isArray(saved.approvalQueue) ? saved.approvalQueue : seedApprovalQueue)
export const kycStatus = ref(saved.kycStatus || 'draft')

const seedDisputes = [
	{ id: 'DISP-004', order: 'ORD-2024-0001', product: 'سامسونج جالاكسي S24 Ultra 256GB', buyer: 'أحمد محمد الكبسي', vendor: 'متجر محمد للإلكترونيات', amount: 302500, reason: 'Product Damaged', status: 'open', time: 'منذ 3 أيام', city: 'صنعاء', detail: 'استلمت الطلب بعد 4 أيام من الموعد المتوقع. عند فتح العلبة وجدت خدشاً واضحاً على الشاشة وقطع غيار غير مكتملة.', resolution: 'refund', tracking: 'TRK-889021' },
	{ id: 'DISP-003', order: 'ORD-2024-0009', product: 'عباية نسائية مطرزة', buyer: 'منى أحمد', vendor: 'أزياء صنعاء', amount: 37500, reason: 'Not As Described', status: 'open', time: 'منذ يوم', city: 'تعز', detail: 'المنتج مختلف عن الصور المعروضة في الحجم واللون.', resolution: 'partial', tracking: 'TRK-771204' },
	{ id: 'DISP-002', order: 'ORD-2024-0011', product: 'عطر عود يمني فاخر', buyer: 'خالد عبدالله', vendor: 'دار العود', amount: 24500, reason: 'Delayed Delivery', status: 'resolved', time: 'منذ أسبوع', city: 'عدن', detail: 'تأخر في التوصيل لمدة أسبوع كامل.', resolution: 'refund', tracking: 'TRK-552190' },
]

const seedAdminKyc = [
	{ id: 'KY-1', store: 'متجر علي للتجارة والإلكترونيات', owner: 'علي حسن باوزير', phone: '+967 772 345 678', city: 'حضرموت - المكلا', license: '4421/م/2023', bank: 'بنك الكريمي الإسلامي', date: '20 يناير 2024', docs: 4, status: 'pending' },
	{ id: 'KY-2', store: 'سما عدن للعطور والبخور الدوعني', owner: 'فاطمة ناصر السقاف', phone: '+967 733 112 233', city: 'عدن - كريتر', license: '7781/م/2023', bank: 'بنك التضامن الإسلامي', date: '21 يناير 2024', docs: 3, status: 'pending' },
	{ id: 'KY-3', store: 'مؤسسة بن شهاب للوازم المنزلية', owner: 'عادل أحمد شهاب', phone: '+967 711 445 566', city: 'صنعاء - التحرير', license: '9012/م/2023', bank: 'بنك اليمن والكويت', date: '21 يناير 2024', docs: 4, status: 'pending' },
]

const seedAdminApprovals = [
	{ id: 'AA-1', name: 'آيفون 15 برو ماكس 256GB تيتانيوم', sku: 'APL-IP15PM-256', price: 450000, oldPrice: 490000, vendor: 'متجر محمد للإلكترونيات', city: 'صنعاء', category: 'electronics', stock: 10, tone: 'var(--souq-primary-soft)', icon: 'lucide-smartphone', status: 'pending' },
	{ id: 'AA-2', name: 'منظومة ألواح شمسية 600W مونوكريستالين', sku: 'SOL-600-Mono', price: 185000, oldPrice: 210000, vendor: 'مؤسسة سبأ للطاقة المتجددة', city: 'ذمار', category: 'energy', stock: 24, tone: 'var(--souq-warning-soft-2)', icon: 'lucide-sun', status: 'pending' },
	{ id: 'AA-3', name: 'عسل سدر دوعني ملكي 1 كجم', sku: 'HNY-DOAN-1KG', price: 75000, oldPrice: 0, vendor: 'مناحل وادي دوعن الملكية', city: 'حضرموت', category: 'food', stock: 40, tone: 'var(--souq-warning-soft)', icon: 'lucide-utensils', status: 'pending' },
	{ id: 'AA-4', name: 'شاحن جداري GaN 65W بتقنية PD', sku: 'GAN-65W-PD', price: 19500, oldPrice: 25000, vendor: 'المحترف تك', city: 'عدن', category: 'energy', stock: 60, tone: 'var(--souq-success-soft)', icon: 'lucide-battery-charging', status: 'pending' },
	{ id: 'AA-5', name: 'عباية تراثية مطرزة باليد', sku: 'ABA-TRD-01', price: 55000, oldPrice: 70000, vendor: 'أزياء صنعاء', city: 'صنعاء', category: 'fashion', stock: 18, tone: 'var(--souq-accent-purple-soft)', icon: 'lucide-shirt', status: 'pending' },
]

export const disputes = reactive(Array.isArray(saved.disputes) ? saved.disputes : seedDisputes)
export const adminKycQueue = reactive(Array.isArray(saved.adminKycQueue) ? saved.adminKycQueue : seedAdminKyc)
export const adminApprovalQueue = reactive(Array.isArray(saved.adminApprovalQueue) ? saved.adminApprovalQueue : seedAdminApprovals)

export const publishedProducts = reactive(Array.isArray(saved.publishedProducts) ? saved.publishedProducts : [])
for (const product of publishedProducts) {
	if (!products.some((entry) => entry.id === product.id)) products.push({ ...product })
}

for (const product of products) {
	if (product.baseReviews === undefined) {
		product.baseReviews = Number(product.reviews || 0)
		product.baseRating = Number(product.rating || 0)
	}
}

function applyProductReviews() {
	for (const product of products) {
		const own = reviews.filter((review) => review.productId === product.id)
		const baseCount = Number(product.baseReviews || 0)
		const baseRating = Number(product.baseRating || 0)
		const added = own.reduce((sum, review) => sum + Number(review.rating || 0), 0)
		product.reviews = baseCount + own.length
		product.rating = own.length
			? Math.round(((baseRating * baseCount + added) / (baseCount + own.length)) * 10) / 10
			: baseRating
	}
}

applyProductReviews()

function persist() {
	try {
		localStorage.setItem(
			STORAGE_KEY,
			JSON.stringify({
				version: STATE_VERSION,
				cart: cart.slice(),
				wishlist: wishlist.slice(),
				orders: orders.slice(),
				address: address.value,
				points: points.value,
				vendorProducts: vendorProducts.slice(),
				vendorOrders: vendorOrders.slice(),
				approvalQueue: approvalQueue.slice(),
				kycStatus: kycStatus.value,
				disputes: disputes.slice(),
				adminKycQueue: adminKycQueue.slice(),
				adminApprovalQueue: adminApprovalQueue.slice(),
				publishedProducts: publishedProducts.slice(),
				reviews: reviews.slice(),
				addresses: addresses.slice(),
				followedStores: followedStores.slice(),
				notifications: notifications.slice(),
				messageThreads: messageThreads.slice(),
				returnRequests: returnRequests.slice(),
				payoutRequests: payoutRequests.slice(),
				coupon: coupon.value,
				themeMode: themeMode.value,
			})
		)
	} catch (error) {
		// Keep in-memory state when storage is unavailable.
	}
}

export const cartCount = computed(() => cart.reduce((total, item) => total + Number(item.qty || 0), 0))
export const cartTotal = computed(() =>
	cart.reduce((total, item) => total + Number(item.price || 0) * Number(item.qty || 0), 0)
)
export const wishlistCount = computed(() => wishlist.length)
export const unreadNotificationCount = computed(() => notifications.filter((item) => !item.read).length)
export const couponDiscount = computed(() =>
	coupon.value ? Math.round(cartTotal.value * Number(coupon.value.rate || 0)) : 0
)
export const cartGrandTotal = computed(() => Math.max(0, cartTotal.value - couponDiscount.value))

export function addToCart(product, qty = 1, variant = null) {
	if (!product || !product.id) return
	const amount = Math.max(1, Math.min(99, Number(qty) || 1))
	const existing = cart.find((item) => item.id === product.id)
	if (existing) {
		existing.qty = Math.min(99, Number(existing.qty || 0) + amount)
	} else {
		cart.push({
			id: product.id,
			name: product.name,
			price: Number(product.price || 0),
			icon: product.icon,
			tone: product.tone,
			vendor: product.vendor,
			qty: amount,
			variant,
		})
	}
	persist()
}

export function setQty(id, qty) {
	const item = cart.find((entry) => entry.id === id)
	if (!item) return
	item.qty = Math.max(1, Math.min(99, Number(qty) || 1))
	persist()
}

export function removeFromCart(id) {
	const index = cart.findIndex((entry) => entry.id === id)
	if (index >= 0) cart.splice(index, 1)
	persist()
}

export function clearCart() {
	cart.splice(0, cart.length)
	persist()
}

export function toggleWishlist(id) {
	const index = wishlist.indexOf(id)
	if (index >= 0) wishlist.splice(index, 1)
	else wishlist.push(id)
	persist()
}

export function clearWishlist() {
	wishlist.splice(0, wishlist.length)
	persist()
}

export function isWishlisted(id) {
	return wishlist.includes(id)
}

export function saveAddress(data) {
	if (!data) return null
	if (data.id) {
		updateAddress(data.id, data)
		return addresses.find((item) => item.id === data.id) || null
	}
	return addAddress(data)
}
export function addAddress(data) {
	const item = {
		id: data.id || 'addr-' + String(Date.now()).slice(-6),
		label: data.label || 'عنوان جديد',
		addressType: data.addressType || 'home',
		isDefault: Boolean(data.isDefault),
		...data,
	}
	if (item.isDefault) addresses.forEach((entry) => { entry.isDefault = false })
	addresses.push(item)
	syncPrimaryAddress()
	persist()
	return item
}

export function updateAddress(id, data) {
	const item = addresses.find((entry) => entry.id === id)
	if (!item) return null
	Object.assign(item, data)
	if (item.isDefault) addresses.forEach((entry) => { if (entry.id !== id) entry.isDefault = false })
	syncPrimaryAddress()
	persist()
	return item
}

export function removeAddress(id) {
	const index = addresses.findIndex((entry) => entry.id === id)
	if (index < 0) return
	const wasDefault = addresses[index].isDefault
	addresses.splice(index, 1)
	if (wasDefault && addresses.length) addresses[0].isDefault = true
	syncPrimaryAddress()
	persist()
}

export function setDefaultAddress(id) {
	addresses.forEach((entry) => { entry.isDefault = entry.id === id })
	syncPrimaryAddress()
	persist()
}

export function toggleFollowStore(id) {
	const index = followedStores.indexOf(id)
	if (index >= 0) followedStores.splice(index, 1)
	else followedStores.push(id)
	persist()
}

export function isFollowingStore(id) {
	return followedStores.includes(id)
}

export function awardPoints(amount) {
	points.value += Number(amount || 0)
	persist()
}

export function addReview(data) {
	if (!data?.productId) return null
	const product = products.find((entry) => entry.id === data.productId)
	if (!product) return null
	const tags = Array.isArray(data.tags) ? data.tags.slice() : []
	const review = {
		id: 'REV-' + String(Date.now()).slice(-6),
		productId: data.productId,
		rating: Number(data.rating || 0),
		text: String(data.text || '').trim(),
		tags,
		tagLabels: tags.join(' • '),
		recommend: Boolean(data.recommend),
		photos: Array.isArray(data.photos) ? data.photos.slice() : [],
		date: new Date().toLocaleDateString('en-GB'),
	}
	reviews.unshift(review)
	applyProductReviews()
	persist()
	return review
}

export function addVendorProduct(data) {
	const id = 'vp-' + Date.now()
	const status = data.status === 'draft' ? 'draft' : 'pending_admin'
	const product = {
		id,
		icon: 'lucide-package',
		tone: 'var(--souq-primary-soft)',
		views: 0,
		orders: 0,
		...data,
		status,
	}
	vendorProducts.unshift(product)
	if (status === 'pending_admin') {
		const stamp = String(Date.now()).slice(-6)
		approvalQueue.unshift({
			id: 'AP-' + stamp,
			name: product.name,
			sku: product.sku,
			price: Number(product.price || 0),
			vendor: product.vendor || 'متجر محمد للإلكترونيات',
			tone: product.tone,
			icon: product.icon,
			status: 'pending',
			sourceId: id,
		})
		adminApprovalQueue.unshift({
			id: 'AA-' + stamp,
			name: product.name,
			sku: product.sku,
			price: Number(product.price || 0),
			oldPrice: Number(product.oldPrice || 0),
			vendor: product.vendor || 'متجر محمد للإلكترونيات',
			city: 'صنعاء',
			category: CATEGORY_IDS[product.category] || product.category || 'electronics',
			stock: Number(product.stock || 0),
			tone: product.tone,
			icon: product.icon,
			status: 'pending',
			sourceId: id,
			submittedByVendor: true,
		})
	}
	persist()
}

export function setVendorProductStatus(id, status) {
	const item = vendorProducts.find((entry) => entry.id === id)
	if (item) item.status = status
	persist()
}

export function setVendorOrderStatus(id, status) {
	const vendorOrder = vendorOrders.find((entry) => entry.id === id)
	if (vendorOrder) vendorOrder.status = status
	const buyerOrder = orders.find((entry) => entry.id === id)
	if (buyerOrder) {
		const labels = {
			preparing: 'جاري التجهيز',
			shipped: 'تم الشحن',
			delivered: 'تم التسليم',
			rejected: 'ملغي',
		}
		buyerOrder.status = labels[status] || buyerOrder.status
		const delivered = status === 'delivered'
		const shipped = delivered || status === 'shipped'
		buyerOrder.timeline = [
			{ title: 'تم استلام الطلب', detail: 'تم تأكيد الطلب بنجاح', done: true },
			{ title: 'جاري التجهيز', detail: 'المتجر يجهز طلبك', done: true },
			{ title: 'تم الشحن', detail: shipped ? 'الشحنة في الطريق' : 'بانتظار استلام الشحنة من المتجر', done: shipped },
			{ title: 'تم التسليم', detail: delivered ? 'تم استلام الطلب بنجاح' : 'بانتظار التوصيل', done: delivered },
		]
		if (delivered) buyerOrder.proofOfDelivery = 'تم التسليم بواسطة المندوب • صورة مرفقة'
	}
	if (status === 'shipped') pushNotification('تم شحن طلبك', 'الطلب ' + id + ' في الطريق الآن', 'lucide-truck', '/orders/' + id)
	if (status === 'delivered') pushNotification('تم تسليم طلبك', 'الطلب ' + id + ' وصل بنجاح', 'lucide-package-check', '/orders/' + id)
	persist()
}

export function withdrawVendorProduct(id) {
	const item = vendorProducts.find((entry) => entry.id === id)
	if (!item) return
	item.status = 'withdrawn'
	const mirrorIndex = approvalQueue.findIndex((entry) => entry.sourceId === id)
	if (mirrorIndex >= 0) approvalQueue.splice(mirrorIndex, 1)
	const adminIndex = adminApprovalQueue.findIndex((entry) => entry.sourceId === id)
	if (adminIndex >= 0) adminApprovalQueue.splice(adminIndex, 1)
	persist()
}

export function submitVendorKyc(data = {}) {
	kycStatus.value = 'pending_admin'
	adminKycQueue.unshift({
		id: 'KY-' + String(Date.now()).slice(-6),
		store: data.store || 'متجر محمد للإلكترونيات',
		owner: data.owner || 'أحمد محمد الكبسي',
		phone: data.phone || '+967 771 234 567',
		city: data.city || 'صنعاء',
		license: data.license || '4421/م/2023',
		bank: data.bank || 'بنك الكريمي الإسلامي',
		date: new Date().toLocaleDateString('en-GB'),
		docs: Number(data.docs || 4),
		status: 'pending',
		sourceId: 'vendor-kyc',
		submittedByVendor: true,
	})
	persist()
}

export function addDispute(data) {
	const created = {
		id: 'DISP-' + String(Date.now()).slice(-5),
		status: 'open',
		time: 'الآن',
		...data,
	}
	disputes.unshift(created)
	pushNotification('تم تسجيل النزاع', 'رقم الحالة ' + created.id + ' قيد المراجعة', 'lucide-scale', '/disputes/' + created.id)
	persist()
	return created
}

export function resolveDispute(id, decision, note) {
	const item = disputes.find((entry) => entry.id === id)
	if (item) {
		item.status = decision
		if (note) item.resolutionNote = note
		pushNotification('تمت تسوية النزاع', 'الحالة ' + id + ' تمت تسويتها', 'lucide-check-circle', '/disputes/' + id)
	}
	persist()
}

export function decideAdminKyc(id, decision) {
	const item = adminKycQueue.find((entry) => entry.id === id)
	if (!item) return
	item.status = decision
	if (item.sourceId === 'vendor-kyc') {
		kycStatus.value = decision === 'approved' ? 'approved' : decision === 'rejected' ? 'rejected' : 'needs_info'
	}
	pushNotification('قرار التوثيق', 'تم تحديث حالة توثيق المتجر إلى ' + decision, 'lucide-badge-check', '/vendor/kyc')
	persist()
}

function publishApprovedProduct(source) {
	if (!source || products.some((entry) => entry.id === source.id)) return
	const price = Number(source.price || 0)
	const oldPrice = Number(source.oldPrice || 0)
	const discount = oldPrice > price ? Math.round((1 - price / oldPrice) * 100) + '%' : '0%'
	const published = {
		id: source.id,
		name: source.name,
		category: source.category || 'إلكترونيات',
		subcategory: source.subcategory || 'عام',
		price,
		oldPrice,
		rating: 5,
		reviews: 0,
		baseRating: 5,
		baseReviews: 0,
		vendor: source.vendor || 'متجر محمد للإلكترونيات',
		verified: true,
		icon: source.icon || 'lucide-package',
		tone: source.tone || 'var(--souq-primary-soft)',
		discount,
		freeShipping: false,
	}
	products.push(published)
	publishedProducts.push({ ...published })
}

export function decideAdminApproval(id, decision) {
	const item = adminApprovalQueue.find((entry) => entry.id === id)
	if (!item) return
	item.status = decision
	if (item.sourceId) {
		const linked = vendorProducts.find((entry) => entry.id === item.sourceId)
		if (linked) linked.status = decision === 'approved' ? 'approved' : decision === 'needs_edit' ? 'needs_edit' : 'rejected'
		const mirror = approvalQueue.find((entry) => entry.sourceId === item.sourceId)
		if (mirror) mirror.status = decision
		if (decision === 'approved' && linked) publishApprovedProduct(linked)
	}
	pushNotification('قرار مراجعة المنتج', 'تم تحديث حالة المنتج إلى ' + decision, 'lucide-package-check', '/vendor/products')
	persist()
}

export function updateVendorProduct(id, data) {
	const item = vendorProducts.find((entry) => entry.id === id)
	if (!item) return null
	Object.assign(item, data)
	persist()
	return item
}

export function applyCoupon(code) {
	const normalized = String(code || '').trim().toUpperCase()
	const rules = {
		SOUQ10: { rate: 0.1, min: 20000, label: 'خصم 10%' },
		YEMEN20: { rate: 0.2, min: 100000, label: 'خصم 20%' },
		WELCOME5: { rate: 0.05, min: 0, label: 'خصم ترحيبي 5%' },
	}
	const rule = rules[normalized]
	if (!rule) return { ok: false, message: 'كود الخصم غير صالح' }
	if (cartTotal.value < rule.min) {
		return { ok: false, message: 'الحد الأدنى للكود هو ' + formatPrice(rule.min) + ' ر.ي' }
	}
	coupon.value = { code: normalized, rate: rule.rate, label: rule.label }
	persist()
	return { ok: true, message: 'تم تطبيق ' + rule.label }
}

export function removeCoupon() {
	coupon.value = null
	persist()
}

export function markNotificationRead(id) {
	const item = notifications.find((entry) => entry.id === id)
	if (item) item.read = true
	persist()
}

export function markAllNotificationsRead() {
	notifications.forEach((item) => { item.read = true })
	persist()
}
function pushNotification(title, detail, icon, route) {
	notifications.unshift({
		id: 'NT-' + String(Date.now()).slice(-6),
		title,
		detail,
		icon,
		time: 'الآن',
		read: false,
		route,
	})
}

export function sendMessage(threadId, text) {
	const thread = messageThreads.find((entry) => entry.id === threadId)
	const body = String(text || '').trim()
	if (!thread || !body) return null
	const message = { id: 'M-' + String(Date.now()).slice(-5), from: 'buyer', text: body, time: new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' }) }
	thread.messages.push(message)
	thread.unread = 0
	persist()
	return message
}

export function addReturnRequest(data) {
	const created = { id: 'RET-' + String(Date.now()).slice(-5), status: 'requested', stage: 1, updated: 'الآن', ...data }
	returnRequests.unshift(created)
	pushNotification('تم إنشاء طلب إرجاع', 'رقم الطلب ' + created.id + ' بانتظار المراجعة', 'lucide-undo-2', '/returns?id=' + created.id)
	persist()
	return created
}

export function updateReturnStatus(id, stage) {
	const item = returnRequests.find((entry) => entry.id === id)
	if (!item) return null
	const labels = { 2: 'pickup', 3: 'inspecting', 4: 'refunded' }
	item.stage = Math.max(Number(item.stage || 1), Number(stage || 1))
	item.status = labels[item.stage] || item.status
	item.updated = 'الآن'
	pushNotification('تحديث طلب الإرجاع', 'الطلب ' + id + ' انتقل إلى المرحلة ' + item.stage, 'lucide-undo-2', '/returns?id=' + id)
	persist()
	return item
}

export function decidePayout(id, decision) {
	const item = payoutRequests.find((entry) => entry.id === id)
	if (!item) return null
	item.status = decision
	pushNotification('قرار التسوية', 'تم تحديث طلب التحويل ' + id + ' إلى ' + decision, 'lucide-wallet', '/vendor/earnings')
	persist()
	return item
}

export function requestPasswordReset(phone) {
	const digits = String(phone || '').replace(/\D/g, '')
	if (digits.length < 9) return { ok: false, message: 'يرجى إدخال رقم هاتف صحيح' }
	return { ok: true, code: '482915', message: 'تم إرسال رمز الاستعادة إلى رقمك' }
}

export function resetPassword(code, password) {
	if (String(code || '') !== '482915') return { ok: false, message: 'رمز الاستعادة غير صحيح' }
	if (String(password || '').length < 6) return { ok: false, message: 'كلمة المرور يجب أن تكون 6 أحرف على الأقل' }
	return { ok: true, message: 'تم تحديث كلمة المرور بنجاح' }
}
export function placeOrder(details = {}) {
	if (!cart.length) return null
	const appliedCoupon = coupon.value
	const tracking = 'TRK-' + String(Date.now()).slice(-6)
	const firstItem = cart[0]
	const order = {
		id: 'SOQ-' + String(Date.now()).slice(-6),
		date: new Date().toLocaleDateString('en-GB'),
		placedAt: new Date().toLocaleString('en-GB'),
		items: cart.slice(),
		total: details.total ?? cartGrandTotal.value,
		subtotal: cartTotal.value,
		discount: couponDiscount.value,
		couponCode: appliedCoupon?.code || '',
		status: 'جاري التجهيز',
		payment: details.payment || 'wallet',
		paymentLabel: details.payment === 'cod' ? 'الدفع عند الاستلام' : 'المحفظة الإلكترونية',
		cod: details.payment !== 'wallet',
		address: details.address ? { ...details.address } : address.value ? { ...address.value } : null,
		courier: 'سوق اليمن إكسبريس',
		tracking,
		timeline: [
			{ title: 'تم استلام الطلب', detail: 'تم تأكيد الطلب بنجاح', done: true },
			{ title: 'جاري التجهيز', detail: 'المتجر يجهز طلبك', done: true },
			{ title: 'تم الشحن', detail: 'بانتظار استلام الشحنة من المتجر', done: false },
			{ title: 'تم التسليم', detail: 'بانتظار التوصيل', done: false },
		],
		proofOfDelivery: null,
	}
	orders.unshift(order)
	vendorOrders.unshift({
		id: order.id,
		customer: order.address?.recipientName || 'أحمد محمد الكبسي',
		city: order.address?.city || 'صنعاء',
		product: firstItem?.name || 'منتجات متعددة',
		total: order.total,
		status: 'new',
		time: 'الآن',
		phone: order.address?.recipientPhone || '+967 771 234 567',
		cod: order.cod,
		tracking,
	})
	cart.splice(0, cart.length)
	coupon.value = null
	pushNotification('تم تأكيد طلبك', 'الطلب ' + order.id + ' قيد التجهيز', 'lucide-package-check', '/orders/' + order.id)
	persist()
	return order
}

export function reorderOrder(id) {
	const order = orders.find((entry) => entry.id === id)
	if (!order) return
	order.items.forEach((item) => addToCart(item, item.qty))
}
