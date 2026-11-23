import { computed, ref } from "vue"
import { kycStatus, setKycStatus } from "@app/store.js"

export default function setup() {
	const c1 = ref(true)
	const c2 = ref(true)
	const c3 = ref(true)
	const c4 = ref(true)
	const kycNote = ref("")
	const kycLabel = computed(() => {
		if (kycStatus.value === 'approved') return 'تم توثيق المتجر رسمياً'
		if (kycStatus.value === 'rejected') return 'تم رفض طلب التوثيق'
		return 'الهوية قيد المراجعة'
	})
	const violations = [
		{ id: 1, title: 'بلاغ تاجر: بيع منتجات مقلدة', detail: 'تمت المراجعة • تم إغلاق البلاغ' },
		{ id: 2, title: 'شكوى مشتري: تأخر في التوصيل', detail: 'بانتظار رد البائع • 3 أيام' },
	]
	function approveKyc() { setKycStatus('approved') }
	function rejectKyc() { setKycStatus('rejected') }
	function requestInfo() { setKycStatus('pending') }
	return { c1, c2, c3, c4, kycNote, kycStatus, kycLabel, violations, approveKyc, rejectKyc, requestInfo }
}
