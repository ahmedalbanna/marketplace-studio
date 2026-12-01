import "@app/theme.css"
import { computed, ref } from "vue"
import { kycStatus, submitVendorKyc } from "@app/store.js"

export default function setup() {
	const c1 = ref(true)
	const c2 = ref(true)
	const c3 = ref(true)
	const c4 = ref(true)
	const kycNote = ref("")
	const kycLabel = computed(() => {
		if (kycStatus.value === 'approved') return 'تم توثيق المتجر رسمياً'
		if (kycStatus.value === 'rejected') return 'تم رفض طلب التوثيق'
		if (kycStatus.value === 'needs_info') return 'تطلب المنصة معلومات إضافية'
		if (kycStatus.value === 'pending_admin') return 'طلب التوثيق قيد مراجعة المنصة'
		return 'لم يتم إرسال طلب التوثيق'
	})
	const kycStatusMessage = computed(() => {
		if (kycStatus.value === 'pending_admin') return 'سيصلك القرار بعد مراجعة المنصة للمستندات'
		if (kycStatus.value === 'approved') return 'تم توثيق المتجر ولا يلزم إرسال طلب جديد'
		if (kycStatus.value === 'needs_info') return 'أضف المعلومات المطلوبة ثم أعد إرسال الطلب'
		if (kycStatus.value === 'rejected') return 'حدث المستندات ثم أعد إرسال الطلب'
		return 'أكمل المستندات ثم أرسل الطلب للمنصة'
	})
	const docsCount = computed(() => [c1.value, c2.value, c3.value, c4.value].filter(Boolean).length)
	const notesCount = computed(() => violations.length)
	const canSubmitKyc = computed(() => kycStatus.value !== 'pending_admin' && kycStatus.value !== 'approved')
	const violations = [
		{ id: 1, title: 'بلاغ تاجر: بيع منتجات مقلدة', detail: 'تمت المراجعة • تم إغلاق البلاغ' },
		{ id: 2, title: 'شكوى مشتري: تأخر في التوصيل', detail: 'بانتظار رد البائع • 3 أيام' },
	]

	function submitKyc() {
		submitVendorKyc({
			store: 'متجر محمد للإلكترونيات',
			owner: 'أحمد محمد الكبسي',
			phone: '+967 771 234 567',
			city: 'صنعاء',
			license: '4421/م/2023',
			bank: 'بنك الكريمي الإسلامي',
			docs: docsCount.value,
			note: kycNote.value,
		})
	}

	return {
		c1, c2, c3, c4, kycNote, kycStatus, kycLabel, kycStatusMessage,
		docsCount, notesCount, canSubmitKyc, violations, submitKyc,
	}
}
