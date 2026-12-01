from common import *


# ========================================================= Returns & refunds
def simple_field(label, variable, placeholder):
    return div(
        styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
        children=[
            text(label, "text-sm", TEXT, "var(--souq-weight-bold)"),
            block(
                "TextInput",
                props={
                    "placeholder": placeholder,
                    "modelValue": {"$type": "variable", "name": variable},
                },
                styles={"width": "100%", "minHeight": "var(--souq-size-44)"},
            ),
        ],
    )


return_stage_row = div(
    styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-3)"},
    children=[
        div(
            styles={
                "width": "var(--souq-size-22)",
                "height": "var(--souq-size-22)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": "{{ dataItem.done ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[
                icon(
                    "{{ dataItem.done ? 'lucide-check' : 'lucide-clock' }}",
                    "{{ dataItem.done ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}",
                    {"fontSize": "var(--souq-icon-13)"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("{{ dataItem.title }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ dataItem.detail }}", "text-xs", MUTED),
            ],
        ),
    ],
)

return_stages = block(
    "Repeater",
    props={"data": "{{ stages }}", "dataKey": "title"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
    slots={"default": {"slotName": "default", "slotContent": [return_stage_row]}},
)

return_detail = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
        "width": "100%",
    },
    visibility="{{ !!selected }}",
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"},
            children=[
                text("{{ selected.id }}", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
                text("{{ selected.tracking }}", "text-xs", BLUE_DARK, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
            ],
        ),
        text("{{ selected.product }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[
                text("مبلغ الاسترداد", "text-sm", MUTED),
                text("{{ refundLabel }}", "text-base", GREEN, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[
                text("آخر تحديث", "text-sm", MUTED),
                text("{{ selected.updated }}", "text-xs", MUTED),
            ],
        ),
    ],
    classes=["souq-card"],
)

return_form = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
        "width": "100%",
    },
    children=[
        text("طلب إرجاع جديد", "text-base", TEXT, "var(--souq-weight-bold)"),
        simple_field("رقم الطلب", "order", "SOQ-123456"),
        simple_field("المنتج", "product", "اسم المنتج"),
        simple_field("سبب الإرجاع", "reason", "منتج تالف"),
        div(styles={"backgroundColor": "var(--souq-success-soft)", "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2) var(--souq-space-3)"}, classes=["souq-alert", "souq-alert--success"], visibility="{{ !!message }}", children=[text("{{ message }}", "text-xs", GREEN, "var(--souq-weight-medium)")]),
        block(
            "Button",
            props={"label": "إرسال طلب الإرجاع", "variant": "solid", "theme": "blue", "size": "md"},
            styles={"width": "100%"},
            events=run("click", "submitReturn()"),
        ),
    ],
    classes=["souq-card"],
)

returns_content = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "maxWidth": "var(--souq-reading-width)",
        "width": "100%",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-4) var(--souq-space-7)",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("المرتجعات واسترداد المبلغ", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
                text("تابع حالة الإرجاع من الاستلام حتى التسوية", "text-xs", MUTED),
            ],
        ),
        return_detail,
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-3)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-3xl)",
                "padding": "var(--souq-space-4)",
            },
            visibility="{{ !!selected }}",
            children=[text("مراحل الإرجاع", "text-base", TEXT, "var(--souq-weight-bold)"), return_stages],
        ),
        return_form,
        div(
            children=[text("العودة لطلباتي ←", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")],
            events=run("click", "router.push('/orders')"),
        ),
    ],
)

returns_tree = phone_shell([simple_header("المرتجعات"), returns_content], active="store")

returns_script = """import { ref, computed } from "vue"
import { formatPrice } from "@app/data.js"
import { returnRequests, addReturnRequest } from "@app/store.js"

export default function setup({ route, router }) {
\tconst selectedId = ref(route.query?.id || returnRequests[0]?.id || "")
\tconst selected = computed(() => returnRequests.find((item) => item.id === selectedId.value) || returnRequests[0] || null)
\tconst refundLabel = computed(() => formatPrice(selected.value?.refund || 0) + " ر.ي")
\tconst stages = computed(() => {
\t\tconst current = Number(selected.value?.stage || 1)
\t\treturn [
\t\t\t{ title: "تم تقديم الطلب", detail: "استلمنا طلب الإرجاع", done: current >= 1 },
\t\t\t{ title: "استلام الشحنة", detail: "سيتواصل المندوب لاستلام المنتج", done: current >= 2 },
\t\t\t{ title: "فحص المنتج", detail: "التحقق من الحالة والملحقات", done: current >= 3 },
\t\t\t{ title: "استرداد المبلغ", detail: "إرجاع المبلغ لوسيلة الدفع", done: current >= 4 },
\t\t]
\t})
\tconst order = ref("")
\tconst product = ref("")
\tconst reason = ref("Product Damaged")
\tconst message = ref("")

\tfunction submitReturn() {
\t\tmessage.value = ""
\t\tif (!order.value.trim() || !product.value.trim()) {
\t\t\tmessage.value = "يرجى إدخال رقم الطلب واسم المنتج"
\t\t\treturn
\t\t}
\t\tconst created = addReturnRequest({
\t\t\torder: order.value.trim(),
\t\t\tproduct: product.value.trim(),
\t\t\treason: reason.value,
\t\t\trefund: 0,
\t\t})
\t\tselectedId.value = created.id
\t\torder.value = ""
\t\tproduct.value = ""
\t\tmessage.value = "تم إنشاء طلب الإرجاع: " + created.id
\t}

\treturn { selected, refundLabel, stages, order, product, reason, message, submitReturn }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/returns_page.json",
    returns_tree,
    returns_script,
    "Returns",
    "/returns",
    "المرتجعات",
)


# ========================================================= Buyer–vendor messaging
thread_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "{{ dataItem.id === selectedId ? 'var(--souq-primary-soft)' : 'var(--souq-surface)' }}",
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-xl)",
        "padding": "var(--souq-space-3) var(--souq-space-3)",
    },
    children=[
        icon("lucide-store", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "flex": "1", "minWidth": "0"},
            children=[
                text("{{ dataItem.store }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ dataItem.subject }}", "text-xs", MUTED),
            ],
        ),
        div(
            styles={"backgroundColor": BLUE_DARK, "borderRadius": "var(--souq-radius-pill)", "padding": "var(--souq-space-1) var(--souq-space-2)"},
            visibility="{{ dataItem.unread > 0 }}",
            classes=["souq-badge", "souq-badge--info"],
            children=[text("{{ dataItem.unread }}", "text-2xs", WHITE, "var(--souq-weight-bold)")],
        ),
    ],
    events=run("click", "selectThread(dataItem.id)"),
)

thread_list = block(
    "Repeater",
    props={"data": "{{ threads }}", "dataKey": "id", "emptyStateMessage": "لا توجد محادثات"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    slots={"default": {"slotName": "default", "slotContent": [thread_row]}},
)

message_row = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "{{ dataItem.from === 'buyer' ? 'flex-end' : 'flex-start' }}",
        "gap": "var(--souq-space-1)",
    },
    children=[
        div(
            styles={
                "backgroundColor": "{{ dataItem.from === 'buyer' ? 'var(--souq-border-active-color)' : 'var(--souq-surface-muted)' }}",
                "borderRadius": "var(--souq-radius-2xl)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
                "maxWidth": "82%",
            },
            children=[
                text("{{ dataItem.text }}", "text-sm", "{{ dataItem.from === 'buyer' ? 'var(--souq-surface)' : 'var(--souq-ink)' }}"),
            ],
        ),
        text("{{ dataItem.time }}", "text-2xs", LIGHT),
    ],
)

message_list = block(
    "Repeater",
    props={"data": "{{ messages }}", "dataKey": "id", "emptyStateMessage": "أرسل رسالة لبدء المحادثة"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "padding": "var(--souq-space-3) var(--souq-space-0)"},
    slots={"default": {"slotName": "default", "slotContent": [message_row]}},
)

conversation = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
        "minHeight": "var(--souq-size-360)",
    },
    visibility="{{ !!activeThread }}",
    children=[
        text("{{ activeThread.store }}", "text-base", TEXT, "var(--souq-weight-bold)"),
        message_list,
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)"},
            children=[
                block("TextInput", props={"placeholder": "اكتب رسالتك...", "modelValue": {"$type": "variable", "name": "draft"}}, styles={"flex": "1"}),
                block("Button", props={"label": "إرسال", "variant": "solid", "theme": "blue", "size": "md"}, events=run("click", "sendMessageNow()")),
            ],
        ),
    ],
)

messages_content = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "maxWidth": "var(--souq-reading-width)",
        "width": "100%",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-5) var(--souq-space-4) var(--souq-space-7)",
    },
    children=[
        text("الرسائل", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
        text("محادثاتك المباشرة مع المتاجر", "text-xs", MUTED),
        thread_list,
        conversation,
    ],
)

messages_tree = phone_shell([simple_header("الرسائل"), messages_content], active="store")

messages_script = """import { ref, computed } from "vue"
import { messageThreads, sendMessage } from "@app/store.js"

export default function setup({ route }) {
\tconst threads = messageThreads
\tconst requestedStore = route.query?.store || ""
\tconst matched = requestedStore ? threads.find((thread) => thread.storeId === requestedStore) : null
\tconst selectedId = ref(matched?.id || threads[0]?.id || "")
\tconst activeThread = computed(() => threads.find((thread) => thread.id === selectedId.value) || null)
\tconst messages = computed(() => activeThread.value?.messages || [])
\tconst draft = ref("")

\tfunction selectThread(id) {
\t\tselectedId.value = id
\t}
\tfunction sendMessageNow() {
\t\tconst body = draft.value.trim()
\t\tif (!body || !activeThread.value) return
\t\tsendMessage(activeThread.value.id, body)
\t\tdraft.value = ""
\t}

\treturn { threads, selectedId, activeThread, messages, draft, selectThread, sendMessageNow }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/messages_page.json",
    messages_tree,
    messages_script,
    "Messages",
    "/messages",
    "الرسائل",
)


# ========================================================= Buyer disputes
my_dispute_row = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-4)"},
    children=[
        div(styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"}, children=[
            text("{{ dataItem.id }}", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
            div(classes=["souq-badge", "{{ dataItem.status === 'open' ? 'souq-badge--warning' : 'souq-badge--success' }}"], children=[text("{{ dataItem.statusLabel }}", "text-xs", "{{ dataItem.status === 'open' ? 'var(--souq-warning-bright)' : 'var(--souq-success-bright)' }}", "var(--souq-weight-bold)")]),
        ]),
        text("{{ dataItem.product }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
        text("{{ dataItem.reasonLabel }} • {{ dataItem.time }}", "text-xs", MUTED),
        div(styles={"display": "flex", "justifyContent": "space-between"}, children=[
            text("المبلغ", "text-xs", MUTED),
            text("{{ dataItem.amountLabel }}", "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
        ]),
    ],
    events=run("click", "router.push('/disputes/' + dataItem.id)"),
)

my_dispute_list = block(
    "Repeater",
    props={"data": "{{ items }}", "dataKey": "id", "emptyStateMessage": "لا توجد نزاعات مسجلة"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "padding": "var(--souq-space-0) var(--souq-space-4) var(--souq-space-6)"},
    slots={"default": {"slotName": "default", "slotContent": [my_dispute_row]}},
)

my_disputes_content = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-4)", "maxWidth": "var(--souq-list-width)", "width": "100%", "margin": "var(--souq-space-0) auto", "padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-7)"},
    children=[
        div(styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"}, children=[
            div(styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"}, children=[text("نزاعاتي", "text-xl", TEXT, "var(--souq-weight-bold)"), text("تابع حالات التحكيم لطلباتك", "text-xs", MUTED)]),
            div(styles={"backgroundColor": BLUE_DARK, "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2) var(--souq-space-3)"}, children=[text("نزاع جديد", "text-xs", WHITE, "var(--souq-weight-bold)")], events=run("click", "router.push('/dispute/new')")),
        ]),
        my_dispute_list,
    ],
)

my_disputes_tree = phone_shell([simple_header("نزاعاتي"), my_disputes_content], active="store")

my_disputes_script = """import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { disputes } from "@app/store.js"

export default function setup({ router }) {
\tconst reasons = {
\t\t'Product Damaged': 'منتج تالف',
\t\t'Not As Described': 'مختلف عن الوصف',
\t\t'Delayed Delivery': 'تأخر التوصيل',
\t}
\tconst items = computed(() => disputes.map((item) => ({
\t\t...item,
\t\tamountLabel: formatPrice(item.amount) + " ر.ي",
\t\treasonLabel: reasons[item.reason] || item.reason,
\t\tstatusLabel: item.status === 'open' ? 'قيد المراجعة' : 'تمت التسوية',
\t})))
\treturn { items }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/disputes_page.json",
    my_disputes_tree,
    my_disputes_script,
    "My Disputes",
    "/disputes",
    "نزاعاتي",
)

dispute_detail_card = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-3xl)", "padding": "var(--souq-space-4)", "width": "100%"},
    visibility="{{ !!active }}",
    children=[
        div(styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"}, children=[
            text("{{ caseId }}", "text-sm", TEXT, "var(--souq-weight-bold)", styles={"direction": "ltr"}),
            div(classes=["souq-badge", "{{ active.status === 'open' ? 'souq-badge--warning' : 'souq-badge--success' }}"], children=[text("{{ statusLabel }}", "text-xs", "{{ active.status === 'open' ? 'var(--souq-warning-bright)' : 'var(--souq-success-bright)' }}", "var(--souq-weight-bold)")]),
        ]),
        text("{{ active.product }}", "text-base", TEXT, "var(--souq-weight-bold)"),
        text("الطلب {{ active.order }} • {{ active.time }}", "text-xs", MUTED),
        div(styles={"display": "flex", "justifyContent": "space-between"}, children=[text("المبلغ", "text-sm", MUTED), text("{{ amountLabel }}", "text-base", BLUE_DARK, "var(--souq-weight-bold)")]),
        text("{{ active.detail }}", "text-sm", MUTED, tag="p", styles={"lineHeight": "1.7"}),
        div(styles={"backgroundColor": "var(--souq-surface-muted)", "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-3)"}, children=[text("{{ resolutionLabel }}", "text-xs", TEXT, "var(--souq-weight-medium)")]),
    ],
)

dispute_detail_content = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-4)", "maxWidth": "var(--souq-list-width)", "width": "100%", "margin": "var(--souq-space-0) auto", "padding": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-7)"},
    children=[
        text("تفاصيل النزاع", "text-xl", TEXT, "var(--souq-weight-bold)", "h1"),
        dispute_detail_card,
        div(children=[text("العودة لنزاعاتي ←", "text-sm", BLUE_DARK, "var(--souq-weight-bold)")], events=run("click", "router.push('/disputes')")),
    ],
)

dispute_detail_tree = phone_shell([simple_header("تفاصيل النزاع"), dispute_detail_content], active="store")

dispute_detail_script = """import { computed } from "vue"
import { formatPrice } from "@app/data.js"
import { disputes } from "@app/store.js"

export default function setup({ route }) {
\tconst caseId = route.params?.id || disputes[0]?.id || ""
\tconst active = computed(() => disputes.find((item) => item.id === caseId) || null)
\tconst amountLabel = computed(() => formatPrice(active.value?.amount || 0) + " ر.ي")
\tconst statusLabel = computed(() => active.value?.status === 'open' ? 'قيد المراجعة' : 'تمت التسوية')
\tconst resolutionLabel = computed(() => {
\t\tconst item = active.value
\t\tif (!item) return ""
\t\tif (item.status === 'open') return "بانتظار قرار المنصة"
\t\treturn item.resolutionLabel || "تم إتمام التسوية"
\t})
\treturn { caseId, active, amountLabel, statusLabel, resolutionLabel }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/dispute_detail_page.json",
    dispute_detail_tree,
    dispute_detail_script,
    "Dispute Detail",
    "/disputes/:id",
    "تفاصيل النزاع",
)
print("missing pages json written")
