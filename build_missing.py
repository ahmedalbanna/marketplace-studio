from common import *


# ========================================================= Returns & refunds
def simple_field(label, variable, placeholder):
    return div(
        styles={"display": "flex", "flexDirection": "column", "gap": "6px"},
        children=[
            text(label, "text-sm", TEXT, "700"),
            block(
                "TextInput",
                props={
                    "placeholder": placeholder,
                    "modelValue": {"$type": "variable", "name": variable},
                },
                styles={"width": "100%", "minHeight": "44px"},
            ),
        ],
    )


return_stage_row = div(
    styles={"display": "flex", "alignItems": "flex-start", "gap": "10px"},
    children=[
        div(
            styles={
                "width": "22px",
                "height": "22px",
                "borderRadius": "9999px",
                "backgroundColor": "{{ dataItem.done ? '#2196F3' : '#E0E0E0' }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[
                icon(
                    "{{ dataItem.done ? 'lucide-check' : 'lucide-clock' }}",
                    "{{ dataItem.done ? '#FFFFFF' : '#757575' }}",
                    {"fontSize": "13px"},
                )
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
            children=[
                text("{{ dataItem.title }}", "text-sm", TEXT, "700"),
                text("{{ dataItem.detail }}", "text-xs", MUTED),
            ],
        ),
    ],
)

return_stages = block(
    "Repeater",
    props={"data": "{{ stages }}", "dataKey": "title"},
    styles={"display": "flex", "flexDirection": "column", "gap": "12px"},
    slots={"default": {"slotName": "default", "slotContent": [return_stage_row]}},
)

return_detail = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "10px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "14px",
        "padding": "16px",
        "width": "100%",
    },
    visibility="{{ !!selected }}",
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"},
            children=[
                text("{{ selected.id }}", "text-sm", TEXT, "700", styles={"direction": "ltr"}),
                text("{{ selected.tracking }}", "text-xs", BLUE_DARK, "700", styles={"direction": "ltr"}),
            ],
        ),
        text("{{ selected.product }}", "text-sm", TEXT, "700"),
        div(
            styles={"display": "flex", "justifyContent": "space-between"},
            children=[
                text("مبلغ الاسترداد", "text-sm", MUTED),
                text("{{ refundLabel }}", "text-base", GREEN, "700"),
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
)

return_form = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "12px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "14px",
        "padding": "16px",
        "width": "100%",
    },
    children=[
        text("طلب إرجاع جديد", "text-base", TEXT, "700"),
        simple_field("رقم الطلب", "order", "SOQ-123456"),
        simple_field("المنتج", "product", "اسم المنتج"),
        simple_field("سبب الإرجاع", "reason", "منتج تالف"),
        div(
            styles={"backgroundColor": "#E8F5E9", "borderRadius": "8px", "padding": "8px 10px"},
            visibility="{{ !!message }}",
            children=[text("{{ message }}", "text-xs", GREEN, "600")],
        ),
        block(
            "Button",
            props={"label": "إرسال طلب الإرجاع", "variant": "solid", "theme": "blue", "size": "md"},
            styles={"width": "100%"},
            events=run("click", "submitReturn()"),
        ),
    ],
)

returns_content = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "14px",
        "maxWidth": "760px",
        "width": "100%",
        "margin": "0px auto",
        "padding": "20px 16px 28px",
    },
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px"},
            children=[
                text("المرتجعات واسترداد المبلغ", "text-xl", TEXT, "700", "h1"),
                text("تابع حالة الإرجاع من الاستلام حتى التسوية", "text-xs", MUTED),
            ],
        ),
        return_detail,
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "12px",
                "backgroundColor": WHITE,
                "border": "1px solid " + BORDER,
                "borderRadius": "14px",
                "padding": "16px",
            },
            visibility="{{ !!selected }}",
            children=[text("مراحل الإرجاع", "text-base", TEXT, "700"), return_stages],
        ),
        return_form,
        div(
            children=[text("العودة لطلباتي ←", "text-sm", BLUE_DARK, "700")],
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
        "gap": "10px",
        "backgroundColor": "{{ dataItem.id === selectedId ? '#E3F2FD' : WHITE }}",
        "border": "1px solid " + BORDER,
        "borderRadius": "10px",
        "padding": "10px 12px",
    },
    children=[
        icon("lucide-store", BLUE_DARK, {"fontSize": "18px"}),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "2px", "flex": "1", "minWidth": "0"},
            children=[
                text("{{ dataItem.store }}", "text-sm", TEXT, "700"),
                text("{{ dataItem.subject }}", "text-xs", MUTED),
            ],
        ),
        div(
            styles={"backgroundColor": BLUE_DARK, "borderRadius": "9999px", "padding": "1px 7px"},
            visibility="{{ dataItem.unread > 0 }}",
            children=[text("{{ dataItem.unread }}", "text-2xs", WHITE, "700")],
        ),
    ],
    events=run("click", "selectThread(dataItem.id)"),
)

thread_list = block(
    "Repeater",
    props={"data": "{{ threads }}", "dataKey": "id", "emptyStateMessage": "لا توجد محادثات"},
    styles={"display": "flex", "flexDirection": "column", "gap": "8px"},
    slots={"default": {"slotName": "default", "slotContent": [thread_row]}},
)

message_row = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "{{ dataItem.from === 'buyer' ? 'flex-end' : 'flex-start' }}",
        "gap": "3px",
    },
    children=[
        div(
            styles={
                "backgroundColor": "{{ dataItem.from === 'buyer' ? '#2196F3' : '#F5F5F5' }}",
                "borderRadius": "12px",
                "padding": "9px 12px",
                "maxWidth": "82%",
            },
            children=[
                text("{{ dataItem.text }}", "text-sm", "{{ dataItem.from === 'buyer' ? '#FFFFFF' : '#212121' }}"),
            ],
        ),
        text("{{ dataItem.time }}", "text-2xs", LIGHT),
    ],
)

message_list = block(
    "Repeater",
    props={"data": "{{ messages }}", "dataKey": "id", "emptyStateMessage": "أرسل رسالة لبدء المحادثة"},
    styles={"display": "flex", "flexDirection": "column", "gap": "10px", "padding": "12px 0px"},
    slots={"default": {"slotName": "default", "slotContent": [message_row]}},
)

conversation = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "8px",
        "backgroundColor": WHITE,
        "border": "1px solid " + BORDER,
        "borderRadius": "14px",
        "padding": "14px",
        "minHeight": "360px",
    },
    visibility="{{ !!activeThread }}",
    children=[
        text("{{ activeThread.store }}", "text-base", TEXT, "700"),
        message_list,
        div(
            styles={"display": "flex", "gap": "8px"},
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
        "gap": "14px",
        "maxWidth": "760px",
        "width": "100%",
        "margin": "0px auto",
        "padding": "20px 16px 28px",
    },
    children=[
        text("الرسائل", "text-xl", TEXT, "700", "h1"),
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

print("missing pages json written")
