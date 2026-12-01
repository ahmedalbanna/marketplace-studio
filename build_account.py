from common import *


def mobile_header(title):
    return div(
        styles={
            "display": "none",
            "alignItems": "center",
            "justifyContent": "space-between",
            "padding": "var(--souq-space-3) var(--souq-space-4)",
            "minHeight": "var(--souq-size-56)",
            "gap": "var(--souq-space-2)",
            "borderBottom": "var(--souq-border-hairline)",
        },
        mobile={"display": "flex"},
        children=[
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
                children=[
                    div(
                        styles={
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                            "width": "var(--souq-size-28)",
                            "height": "var(--souq-size-28)",
                        },
                        children=[
                            icon("lucide-arrow-right", TEXT, {"fontSize": "var(--souq-icon-22)"})
                        ],
                        events=run("click", "router.back()"),
                    ),
                    text(title, "text-lg", TEXT, "var(--souq-weight-bold)"),
                ],
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
                children=[
                    div(
                        styles={
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                            "width": "var(--souq-size-28)",
                            "height": "var(--souq-size-28)",
                        },
                        children=[
                            icon("lucide-user-round", TEXT, {"fontSize": "var(--souq-icon-21)"})
                        ],
                        events=run("click", "router.push('/account')"),
                    ),
                    div(
                        styles={
                            "display": "flex",
                            "alignItems": "center",
                            "justifyContent": "center",
                            "width": "var(--souq-size-28)",
                            "height": "var(--souq-size-28)",
                        },
                        children=[
                            icon("lucide-shopping-bag", TEXT, {"fontSize": "var(--souq-icon-21)"})
                        ],
                        events=run("click", "router.push('/cart')"),
                    ),
                ],
            ),
        ],
    )


# ---------------------------------------------------------------- helpers
def card(children, margin="var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)", padding="var(--souq-space-4)", mobile_margin="var(--souq-space-4)"):
    return div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "gap": "var(--souq-space-3)",
            "backgroundColor": WHITE,
            "border": "var(--souq-border-hairline)",
            "borderRadius": "var(--souq-radius-3xl)",
            "padding": padding,
            "margin": margin,
        },
        mobile={"margin": mobile_margin},
        children=children,
    )


def page_intro(title, subtitle, icon_name="lucide-user-round", tone="var(--souq-primary-soft)"):
    return div(
        styles={
            "display": "flex",
            "alignItems": "center",
            "gap": "var(--souq-space-3)",
            "backgroundColor": tone,
            "borderRadius": "var(--souq-radius-3xl)",
            "padding": "var(--souq-space-4)",
            "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)",
        },
        mobile={"margin": "var(--souq-space-4)", "borderRadius": "var(--souq-radius-2xl)"},
        children=[
            div(
                styles={
                    "width": "var(--souq-size-44)",
                    "height": "var(--souq-size-44)",
                    "borderRadius": "var(--souq-radius-2xl)",
                    "backgroundColor": WHITE,
                    "display": "flex",
                    "alignItems": "center",
                    "justifyContent": "center",
                    "flexShrink": "0",
                },
                children=[icon(icon_name, BLUE_DARK, {"fontSize": "var(--souq-icon-24)"})],
            ),
            div(
                styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                children=[
                    text(title, "text-lg", TEXT, "var(--souq-weight-bold)", "h1"),
                    text(subtitle, "text-xs", MUTED),
                ],
            ),
        ],
    )


def labelled_input(
    label,
    variable,
    placeholder,
    icon_name=None,
    input_type="text",
    hint=None,
    align="right",
):
    props = {
        "placeholder": placeholder,
        "modelValue": {"$type": "variable", "name": variable},
    }
    if input_type != "text":
        props["type"] = input_type
    inner = [
        block("TextInput", props=props, styles={"width": "100%", "flex": "1"}),
    ]
    row_styles = {
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "backgroundColor": "var(--souq-surface-muted)",
        "borderRadius": "var(--souq-radius-xl)",
        "padding": "var(--souq-space-0) var(--souq-space-3)",
        "minHeight": "var(--souq-size-48)",
    }
    if align == "left":
        row_styles["direction"] = "ltr"
        inner[0]["baseStyles"]["textAlign"] = "left"
    if icon_name:
        inner.insert(0, icon(icon_name, MUTED, {"fontSize": "var(--souq-icon-20)"}))
    kids = [
        text(label, "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(styles=row_styles, children=inner),
    ]
    if hint:
        kids.append(text(hint, "text-2xs", MUTED))
    return div(
        styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
        children=kids,
    )


def wide_button(label, script, theme="blue", outline=False):
    return block(
        "Button",
        props={
            "label": label,
            "variant": "outline" if outline else "solid",
            "theme": theme,
            "size": "md",
        },
        styles={"width": "100%", "minHeight": "var(--souq-size-48)"},
        events=run("click", script),
    )


def inline_button(label, script, color=BLUE_DARK):
    return div(
        styles={"padding": "var(--souq-space-2) var(--souq-space-1)"},
        children=[text(label, "text-sm", color, "var(--souq-weight-bold)")],
        events=run("click", script),
    )


def error_line(expr):
    return div(
        styles={
            "backgroundColor": "var(--souq-danger-soft)",
            "borderRadius": "var(--souq-radius-md)",
            "padding": "var(--souq-space-2) var(--souq-space-3)",
        },
        mobile={"margin": "var(--souq-space-0) var(--souq-space-4)"},
        children=[text(expr, "text-xs", RED, "var(--souq-weight-medium)")],
        visibility=expr,
        classes=["souq-alert", "souq-alert--error"],
    )


def form_body(children):
    return div(
        styles={
            "display": "flex",
            "flexDirection": "column",
            "gap": "var(--souq-space-4)",
            "width": "100%",
            "maxWidth": "var(--souq-form-width)",
            "margin": "var(--souq-space-0) auto",
            "padding": "var(--souq-space-0) var(--souq-space-10) var(--souq-space-7)",
        },
        mobile={"padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-7)"},
        children=children,
        classes=["souq-form"],
    )


# ========================================================= Login
login_trust = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft-2)",
        "borderRadius": "var(--souq-radius-4xl)",
        "padding": "var(--souq-space-4)",
        "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)",
    },
    mobile={"margin": "var(--souq-space-4)", "borderRadius": "var(--souq-radius-2xl)"},
    children=[
        div(
            styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-3)"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-50)",
                        "height": "var(--souq-size-50)",
                        "borderRadius": "var(--souq-radius-2xl)",
                        "backgroundColor": BLUE_DARK,
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "flexShrink": "0",
                    },
                    children=[icon("lucide-lock-keyhole", WHITE, {"fontSize": "var(--souq-icon-26)"})],
                ),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-2)",
                            },
                            children=[
                                div(
                                    styles={
                                        "backgroundColor": GREEN,
                                        "borderRadius": "var(--souq-radius-pill)",
                                        "padding": "var(--souq-space-1) var(--souq-space-2)",
                                    },
                                    children=[text("موثوق", "text-2xs", WHITE, "var(--souq-weight-bold)")],
                                ),
                                text("بوابة التسوّق الآمنة", "text-2xs", MUTED, "var(--souq-weight-medium)"),
                            ],
                        ),
                        text("تسجيل الدخول", "text-xl", TEXT, "var(--souq-weight-bold)", "h2"),
                        text(
                            "مرحباً بك مجدداً في سوق اليمن، يرجى إدخال بياناتك للمتابعة والوصول لطلباتك",
                            "text-xs",
                            MUTED,
                            tag="p",
                            styles={"lineHeight": "1.7"},
                        ),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "gap": "var(--souq-space-2)",
                "backgroundColor": "var(--souq-success-soft)",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-17)"}),
                        text(
                            "ضمان محلي معتمد في كافة المحافظات",
                            "text-xs",
                            "var(--souq-success-dark)",
                            "var(--souq-weight-medium)",
                        ),
                    ],
                ),
                text("صنعاء • عدن • تعز", "text-xs", BLUE_DARK, "var(--souq-weight-bold)"),
            ],
        ),
    ],
)

phone_field = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("رقم الهاتف المحمول", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("(يمن موبايل، يو، سبأفون، واي)", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-xl)",
                "minHeight": "var(--souq-size-52)",
                "overflow": "hidden",
            },
            children=[
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "var(--souq-space-1)",
                        "padding": "var(--souq-space-0) var(--souq-space-3)",
                        "backgroundColor": BG,
                        "height": "var(--souq-size-52)",
                        "direction": "ltr",
                    },
                    children=[
                        text("+967", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        icon("lucide-chevron-down", MUTED, {"fontSize": "var(--souq-icon-14)"}),
                    ],
                ),
                block(
                    "TextInput",
                    props={
                        "type": "tel",
                        "placeholder": "77XXXXXXX",
                        "modelValue": {"$type": "variable", "name": "phone"},
                    },
                    styles={"flex": "1", "textAlign": "left", "direction": "ltr"},
                ),
                icon(
                    "lucide-phone",
                    MUTED,
                    {"fontSize": "var(--souq-icon-20)"},
                ),
            ],
        ),
        text("أدخل رقم الهاتف المكون من 9 أرقام بدون الصفر الدولي", "text-2xs", MUTED),
    ],
)

password_field = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("كلمة المرور", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("مشفرة بالكامل", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-xl)",
                "padding": "var(--souq-space-0) var(--souq-space-3)",
                "minHeight": "var(--souq-size-52)",
            },
            children=[
                icon("lucide-lock", MUTED, {"fontSize": "var(--souq-icon-20)"}),
                block(
                    "TextInput",
                    props={
                        "type": "{{ showPassword ? 'text' : 'password' }}",
                        "placeholder": "••••••••",
                        "modelValue": {"$type": "variable", "name": "password"},
                    },
                    styles={"flex": "1"},
                ),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "width": "var(--souq-size-34)",
                        "height": "var(--souq-size-34)",
                    },
                    children=[
                        icon(
                            "{{ showPassword ? 'lucide-eye-off' : 'lucide-eye' }}",
                            MUTED,
                            {"fontSize": "var(--souq-icon-20)"},
                        )
                    ],
                    events=run("click", "showPassword.value = !showPassword.value"),
                ),
            ],
        ),
    ],
)

login_form = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    mobile={"margin": "var(--souq-space-0) var(--souq-space-4)"},
    children=[
        phone_field,
        password_field,
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "gap": "var(--souq-space-2)",
            },
            children=[
                block(
                    "Checkbox",
                    props={
                        "label": "تذكرني على هذا الجهاز",
                        "modelValue": {"$type": "variable", "name": "remember"},
                        "size": "sm",
                    },
                ),
                inline_button("نسيت كلمة المرور؟", "forgotPassword()"),
            ],
        ),
        error_line("{{ errorMessage }}"),
        wide_button("تسجيل الدخول", "submitLogin()"),
    ],
)

login_separator = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "margin": "var(--souq-space-5) var(--souq-space-4) var(--souq-space-3)",
    },
    children=[
        div(styles={"flex": "1", "height": "var(--souq-size-1)", "backgroundColor": BORDER}),
        text("أو تسجيل الدخول السريع عبر", "text-xs", MUTED),
        div(styles={"flex": "1", "height": "var(--souq-size-1)", "backgroundColor": BORDER}),
    ],
)

quick_login = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
                "gap": "var(--souq-space-3)",
                "backgroundColor": "var(--souq-success)",
                "borderRadius": "var(--souq-radius-xl)",
                "padding": "var(--souq-space-3) var(--souq-space-4)",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
                    children=[
                        icon("lucide-message-circle", WHITE, {"fontSize": "var(--souq-icon-22)"}),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                text(
                                    "الدخول بضغطة زر عبر WhatsApp",
                                    "text-sm",
                                    WHITE,
                                    "var(--souq-weight-bold)",
                                ),
                                text(
                                    "استلام رمز التحقق الفوري OTP",
                                    "text-2xs",
                                    "var(--souq-success-soft-2)",
                                ),
                            ],
                        ),
                    ],
                ),
                icon("lucide-chevron-left", WHITE, {"fontSize": "var(--souq-icon-18)"}),
            ],
            events=run("click", "router.push('/otp')"),
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": WHITE,
                "border": "var(--souq-border-hairline)",
                "borderRadius": "var(--souq-radius-xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                icon("lucide-message-square", MUTED, {"fontSize": "var(--souq-icon-19)"}),
                text("الدخول برمز تحقق لمرة واحدة (SMS)", "text-sm", TEXT, "var(--souq-weight-medium)"),
            ],
            events=run("click", "router.push('/otp')"),
        ),
    ],
)

register_promo = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "textAlign": "center",
        "backgroundColor": BG,
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
        "margin": "var(--souq-space-5) var(--souq-space-4) var(--souq-space-0)",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-user-plus", BLUE_DARK, {"fontSize": "var(--souq-icon-20)"}),
                text("جديد في سوق اليمن؟", "text-base", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        text(
            "انضم إلى أكبر شبكة تجارية يمنية للبيع والشراء والتوصيل بين جميع المحافظات بكل سهولة وأمان.",
            "text-xs",
            MUTED,
            tag="p",
            styles={"lineHeight": "1.7"},
        ),
        block(
            "Button",
            props={
                "label": "إنشاء حساب جديد",
                "variant": "outline",
                "theme": "blue",
                "size": "md",
            },
            styles={"width": "100%"},
            events=run("click", "router.push('/register')"),
        ),
    ],
)

login_footer = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center",
        "gap": "var(--souq-space-1)",
        "textAlign": "center",
        "margin": "var(--souq-space-5) var(--souq-space-4) var(--souq-space-0)",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-badge-check", GREEN, {"fontSize": "var(--souq-icon-17)"}),
                text(
                    "منصة تجارية يمنية آمنة ومحمية بضمان سوق اليمن",
                    "text-xs",
                    "var(--souq-success)",
                    "var(--souq-weight-bold)",
                ),
            ],
        ),
        text(
            "جميع المعاملات والمدفوعات محمية بنظام الحجز المالي حتى استلام وفحص البضاعة بنجاح",
            "text-2xs",
            MUTED,
            tag="p",
            styles={"lineHeight": "1.7"},
        ),
    ],
)

login_advantages = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-sparkles", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                text("لماذا سوق اليمن؟", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
            children=[
                div(
                    styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-2)"},
                    children=[
                        icon(ic, GREEN, {"fontSize": "var(--souq-icon-17)"}),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                text(title, "text-xs", TEXT, "var(--souq-weight-bold)"),
                                text(detail, "text-2xs", MUTED),
                            ],
                        ),
                    ],
                )
                for ic, title, detail in [
                    (
                        "lucide-badge-check",
                        "بائعون موثقون",
                        "متاجر مراجعة في جميع المحافظات",
                    ),
                    (
                        "lucide-wallet",
                        "دفع محمي بالضمان",
                        "المبلغ محجوز حتى فحص الطلب واستلامه",
                    ),
                    (
                        "lucide-truck",
                        "توصيل بين المحافظات",
                        "تغطية صنعاء وعدن وتعز وبقية المحافظات",
                    ),
                    (
                        "lucide-headset",
                        "دعم بالعربية",
                        "متابعة الطلبات والنزاعات دون تعقيد",
                    ),
                ]
            ],
        ),
    ]
)

login_stats = card(
    [
        text("سوق اليمن بالأرقام", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                div(
                    styles={
                        "display": "flex",
                        "flexDirection": "column",
                        "alignItems": "center",
                        "gap": "var(--souq-space-1)",
                        "backgroundColor": BG,
                        "borderRadius": "var(--souq-radius-xl)",
                        "padding": "var(--souq-space-3)",
                    },
                    children=[
                        text(value, "text-sm", BLUE_DARK, "var(--souq-weight-bold)"),
                        text(label, "text-2xs", MUTED),
                    ],
                )
                for value, label in [
                    ("5K+", "تاجر نشط"),
                    ("14", "محافظة"),
                    ("98%", "طلبات مكتملة"),
                ]
            ],
        ),
    ]
)

login_form_column = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "flex": "1",
        "minWidth": "0",
    },
    children=[login_form, login_separator, quick_login],
)

login_side_column = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "flex": "1",
        "minWidth": "var(--souq-size-300)",
    },
    children=[
        login_advantages,
        login_stats,
        register_promo,
        login_footer,
    ],
)

login_layout = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container-mid)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-0) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-7)"},
    children=[login_form_column, login_side_column],
)

login_tree = phone_shell(
    [mobile_header("تسجيل الدخول"), login_trust, login_layout],
    active="home",
)

login_script = """import { ref } from "vue"
import { cartCount } from "@app/store.js"

export default function setup({ router }) {
	const phone = ref("")
	const password = ref("")
	const remember = ref(true)
	const showPassword = ref(false)
	const errorMessage = ref("")

	function submitLogin() {
		const digits = phone.value.replace(/\\D/g, "")
		if (digits.length < 9) {
			errorMessage.value = "يرجى إدخال رقم هاتف يمني صحيح (مثلاً: 771234567)"
			return
		}
		if (!password.value) {
			errorMessage.value = "يرجى إدخال كلمة المرور"
			return
		}
		errorMessage.value = ""
		router.push("/otp")
	}

\tfunction forgotPassword() {
\t\terrorMessage.value = ""
\t\trouter.push("/forgot-password")
\t}

	return { phone, password, remember, showPassword, errorMessage, submitLogin, forgotPassword, cartCount }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/login_page.json",
    login_tree,
    login_script,
    "Login",
    "/login",
    "تسجيل الدخول",
)


# ========================================================= OTP verification
otp_hero = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center",
        "textAlign": "center",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-6) var(--souq-space-4) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "width": "var(--souq-size-76)",
                "height": "var(--souq-size-76)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": "var(--souq-primary-soft)",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "position": "relative",
            },
            children=[
                icon("lucide-message-circle", BLUE_DARK, {"fontSize": "var(--souq-icon-36)"}),
                div(
                    styles={
                        "position": "absolute",
                        "bottom": "calc(-1 * var(--souq-size-2))",
                        "left": "calc(-1 * var(--souq-size-2))",
                        "width": "var(--souq-size-26)",
                        "height": "var(--souq-size-26)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": GREEN,
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[icon("lucide-shield-check", WHITE, {"fontSize": "var(--souq-icon-14)"})],
                ),
            ],
        ),
        text("رمز التحقق (OTP)", "text-xl", TEXT, "var(--souq-weight-bold)", "h2", {"marginTop": "var(--souq-space-2)"}),
        text(
            "تم إرسال رمز التحقق المكون من 6 أرقام عبر رسالة SMS إلى رقم هاتفك:",
            "text-sm",
            MUTED,
            tag="p",
            styles={"lineHeight": "1.7"},
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-3)",
                "backgroundColor": "var(--souq-surface-alt)",
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-2) var(--souq-space-4)",
                "marginTop": "var(--souq-space-1)",
            },
            children=[
                icon("lucide-smartphone", BLUE_DARK, {"fontSize": "var(--souq-icon-17)"}),
                text(
                    "+967 771 234 567",
                    "text-sm",
                    TEXT,
                    "var(--souq-weight-bold)",
                    styles={"direction": "ltr"},
                ),
                inline_button("تعديل", "router.push('/login')"),
            ],
        ),
    ],
)

otp_cells = []
for i in range(1, 7):
    otp_cells.append(
        div(
            styles={
                "backgroundColor": "var(--souq-surface-muted)",
                "borderRadius": "var(--souq-radius-xl)",
                "minHeight": "var(--souq-size-56)",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[
                block(
                    "TextInput",
                    props={
                        "placeholder": "•",
                        "modelValue": {"$type": "variable", "name": f"d{i}"},
                    },
                    styles={"width": "100%", "textAlign": "center", "fontSize": "var(--souq-icon-20)"},
                )
            ],
        )
    )

otp_box = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("أدخل الأرقام بالترتيب:", "text-sm", MUTED, "var(--souq-weight-medium)"),
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
                    children=[
                        icon("lucide-lock", GREEN, {"fontSize": "var(--souq-icon-14)"}),
                        text("اتصال مشفر وآمن", "text-2xs", GREEN, "var(--souq-weight-bold)"),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(6, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
                "direction": "ltr",
            },
            children=otp_cells,
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
                    children=[
                        icon("lucide-info", ORANGE, {"fontSize": "var(--souq-icon-15)"}),
                        text("{{ otpHint }}", "text-xs", MUTED),
                    ],
                ),
                inline_button("لصق تلقائي", "fillDemo()"),
            ],
        ),
    ],
)

otp_verify = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-3)",
        "margin": "var(--souq-space-4)",
    },
    children=[
        wide_button("تحقق وتأكيد الدخول", "verifyOtp()"),
        error_line("{{ errorMessage }}"),
    ],
)

otp_resend = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "backgroundColor": BG,
        "borderRadius": "var(--souq-radius-3xl)",
        "padding": "var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
        "textAlign": "center",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-refresh-cw", MUTED, {"fontSize": "var(--souq-icon-18)"}),
                text("لم تستلم الرمز بعد؟", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": "var(--souq-surface-alt)",
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-2) var(--souq-space-4)",
            },
            children=[
                icon("lucide-clock", BLUE_DARK, {"fontSize": "var(--souq-icon-16)"}),
                text("إعادة إرسال الرمز بعد {{ seconds }} ثانية", "text-xs", MUTED),
            ],
            visibility="{{ seconds > 0 }}",
        ),
        inline_button("إعادة إرسال الرمز الآن", "resendCode()"),
        text("أو الاستلام عبر القنوات البديلة السريعة:", "text-2xs", MUTED),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)", "width": "100%"},
            children=[
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "gap": "var(--souq-space-2)",
                        "flex": "1",
                        "backgroundColor": WHITE,
                        "border": "var(--souq-border-hairline)",
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-3) var(--souq-space-2)",
                    },
                    children=[
                        icon("lucide-message-circle", GREEN, {"fontSize": "var(--souq-icon-16)"}),
                        text("رسالة واتساب", "text-xs", TEXT, "var(--souq-weight-medium)"),
                    ],
                ),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "gap": "var(--souq-space-2)",
                        "flex": "1",
                        "backgroundColor": WHITE,
                        "border": "var(--souq-border-hairline)",
                        "borderRadius": "var(--souq-radius-md)",
                        "padding": "var(--souq-space-3) var(--souq-space-2)",
                    },
                    children=[
                        icon("lucide-phone", BLUE_DARK, {"fontSize": "var(--souq-icon-16)"}),
                        text("مكالمة صوتية", "text-xs", TEXT, "var(--souq-weight-medium)"),
                    ],
                ),
            ],
        ),
    ],
)

otp_support = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-5) var(--souq-space-4) var(--souq-space-0)",
    },
    children=[
        icon("lucide-headset", GREEN, {"fontSize": "var(--souq-icon-17)"}),
        text("خدمة عملاء سوق اليمن متوفرة على مدار الساعة للمساعدة", "text-xs", MUTED),
    ],
)

otp_tips = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-18)"}),
                text("نصائح إتمام التحقق", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
            children=[
                div(
                    styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-2)"},
                    children=[
                        icon(ic, BLUE_DARK, {"fontSize": "var(--souq-icon-17)"}),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                text(title, "text-xs", TEXT, "var(--souq-weight-bold)"),
                                text(detail, "text-2xs", MUTED),
                            ],
                        ),
                    ],
                )
                for ic, title, detail in [
                    (
                        "lucide-message-square",
                        "تحقق من رسائل SMS",
                        "الرمز يصل خلال دقائق من رقم سوق اليمن",
                    ),
                    (
                        "lucide-clipboard-check",
                        "لصق تلقائي للتجربة",
                        "استخدم زر لصق تلقائي لملء الرمز التجريبي",
                    ),
                    (
                        "lucide-lock-keyhole",
                        "لا تشارك الرمز",
                        "لن يطلب سوق اليمن الرمز عبر الهاتف أو الواتساب",
                    ),
                    (
                        "lucide-clock",
                        "الرمز مؤقت",
                        "يمكن إعادة إرسال رمز جديد بعد انتهاء العد التنازلي",
                    ),
                ]
            ],
        ),
    ]
)

otp_main = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "flex": "1",
        "minWidth": "0",
    },
    children=[otp_hero, otp_box, otp_verify],
)

otp_side = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "flex": "1",
        "minWidth": "var(--souq-size-300)",
    },
    children=[otp_tips, otp_resend, otp_support],
)

otp_layout = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container-mid)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-0) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-7)"},
    children=[otp_main, otp_side],
)

otp_tree = phone_shell(
    [mobile_header("تحقق رمز الدخول"), otp_layout],
    active="home",
)

otp_script = """import { ref, computed, onMounted, onUnmounted } from "vue"
import { cartCount } from "@app/store.js"

export default function setup({ router }) {
	const d1 = ref("")
	const d2 = ref("")
	const d3 = ref("")
	const d4 = ref("")
	const d5 = ref("")
	const d6 = ref("")
	const seconds = ref(59)
	const errorMessage = ref("")
	const cells = [d1, d2, d3, d4, d5, d6]

	const code = computed(() => cells.map((cell) => cell.value).join(""))
	const otpHint = computed(() => {
		const remaining = 6 - code.value.length
		return remaining > 0 ? "تبقى " + remaining + " أرقام لاكتمال الرمز" : "اكتمل الرمز بالكامل"
	})

	let timer = null
	onMounted(() => {
		timer = setInterval(() => {
			if (seconds.value > 0) seconds.value -= 1
		}, 1000)
	})
	onUnmounted(() => {
		if (timer) clearInterval(timer)
	})

	function fillDemo() {
		"482915".split("").forEach((digit, index) => {
			cells[index].value = digit
		})
		errorMessage.value = ""
	}

	function resendCode() {
		seconds.value = 59
	}

	function verifyOtp() {
		if (code.value.length < 6) {
			errorMessage.value = "يرجى إدخال الرمز المكون من 6 أرقام أو استخدام اللصق التلقائي"
			return
		}
		errorMessage.value = ""
		router.push("/home")
	}

	return {
		d1, d2, d3, d4, d5, d6, seconds, otpHint, errorMessage,
		fillDemo, resendCode, verifyOtp, cartCount,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/otp_page.json",
    otp_tree,
    otp_script,
    "OTP Verification",
    "/otp",
    "رمز التحقق",
)


# ========================================================= Register
register_banner = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": "var(--souq-surface-alt)",
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-1) var(--souq-space-3)",
            },
            children=[
                icon("lucide-shield-check", BLUE_DARK, {"fontSize": "var(--souq-icon-15)"}),
                text("تسوق آمن وموثوق ١٠٠٪", "text-2xs", TEXT, "var(--souq-weight-medium)"),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-6)",
                        "height": "var(--souq-size-6)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": GREEN,
                    }
                ),
                text("سيرفرات صنعاء وعدن متصلة", "text-2xs", GREEN, "var(--souq-weight-medium)"),
            ],
        ),
    ],
)

register_intro = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-40)",
                        "height": "var(--souq-size-40)",
                        "borderRadius": "var(--souq-radius-xl)",
                        "backgroundColor": "var(--souq-primary-soft)",
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[
                        icon("lucide-user-plus", BLUE_DARK, {"fontSize": "var(--souq-icon-22)"})
                    ],
                ),
                text("إنشاء حساب جديد", "text-xl", TEXT, "var(--souq-weight-bold)", "h2"),
            ],
        ),
        text(
            "انضم إلى مجتمع سوق اليمن للبيع والشراء الآمن في جميع المحافظات والمدن اليمنية.",
            "text-sm",
            MUTED,
            tag="p",
            styles={"lineHeight": "1.7"},
        ),
    ],
)

carrier_chips = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-2)",
        "flexWrap": "wrap",
    },
    children=[
        text("الشبكات المدعومة:", "text-2xs", MUTED),
        text(
            "يمن موبايل (77)",
            "text-2xs",
            MUTED,
            styles={
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-1) var(--souq-space-2)",
            },
        ),
        text(
            "يو YOU (73)",
            "text-2xs",
            MUTED,
            styles={
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-1) var(--souq-space-2)",
            },
        ),
        text(
            "سبأفون (71)",
            "text-2xs",
            MUTED,
            styles={
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-1) var(--souq-space-2)",
            },
        ),
    ],
)

strength = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "backgroundColor": "var(--souq-surface-muted)",
        "borderRadius": "var(--souq-radius-md)",
        "padding": "var(--souq-space-3)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("قوة كلمة المرور:", "text-2xs", MUTED),
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
                    children=[
                        icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-14)"}),
                        text("{{ strengthLabel }}", "text-2xs", GREEN, "var(--souq-weight-bold)"),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(4, minmax(0,1fr))",
                "gap": "var(--souq-space-1)",
            },
            children=[
                div(
                    styles={
                        "height": "var(--souq-size-6)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": "{{ passwordScore >= "
                        + str(i)
                        + " ? 'var(--souq-success-bright)' : 'var(--souq-border-inactive-color)' }}",
                    }
                )
                for i in range(1, 5)
            ],
        ),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-3)"},
            children=[
                text("٨ أحرف على الأقل", "text-2xs", GREEN),
                text("أرقام ورموز خاصة", "text-2xs", GREEN),
            ],
        ),
    ],
)

register_form = card(
    [
        labelled_input(
            "الاسم الكامل", "fullName", "أدخل اسمك الثلاثي أو الرباعي", "lucide-badge"
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                text("رقم الهاتف", "text-sm", TEXT, "var(--souq-weight-bold)"),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "var(--souq-space-2)",
                        "backgroundColor": "var(--souq-surface-muted)",
                        "borderRadius": "var(--souq-radius-xl)",
                        "padding": "var(--souq-space-0) var(--souq-space-3)",
                        "minHeight": "var(--souq-size-48)",
                        "direction": "ltr",
                    },
                    children=[
                        div(
                            styles={
                                "display": "flex",
                                "alignItems": "center",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                text("+967", "text-sm", TEXT, "var(--souq-weight-bold)"),
                                icon(
                                    "lucide-chevron-down", MUTED, {"fontSize": "var(--souq-icon-14)"}
                                ),
                            ],
                        ),
                        block(
                            "TextInput",
                            props={
                                "type": "tel",
                                "placeholder": "77XXXXXXX",
                                "modelValue": {"$type": "variable", "name": "phone"},
                            },
                            styles={"flex": "1", "textAlign": "left"},
                        ),
                    ],
                ),
                carrier_chips,
            ],
        ),
        labelled_input(
            "كلمة المرور", "password", "••••••••", "lucide-lock", "password"
        ),
        strength,
        labelled_input(
            "تأكيد كلمة المرور",
            "confirmPassword",
            "••••••••",
            "lucide-lock-keyhole",
            "password",
            "{{ confirmHint }}",
        ),
        block(
            "Checkbox",
            props={
                "label": "أوافق على شروط الاستخدام وسياسة الخصوصية الضامنة لمنصة سوق اليمن",
                "modelValue": {"$type": "variable", "name": "terms"},
                "size": "sm",
            },
        ),
        error_line("{{ errorMessage }}"),
        wide_button("إنشاء حساب", "submitRegister()"),
        text(
            "بياناتك مشفرة ومحمية وفق معايير التجارة الرقمية",
            "text-2xs",
            MUTED,
            styles={"textAlign": "center"},
        ),
    ],
    margin="var(--souq-space-0) var(--souq-space-4)",
)

register_login_card = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "var(--souq-space-3)",
        "backgroundColor": BG,
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-36)",
                        "height": "var(--souq-size-36)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": WHITE,
                        "display": "flex",
                        "alignItems": "center",
                        "justifyContent": "center",
                    },
                    children=[icon("lucide-log-in", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"})],
                ),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("لديك حساب بالفعل؟", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        text("سجّل دخولك لمتابعة إعلاناتك وطلباتك", "text-2xs", MUTED),
                    ],
                ),
            ],
        ),
        inline_button("تسجيل الدخول", "router.push('/login')"),
    ],
)

register_benefits = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-sparkles", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                text("مزايا حساب سوق اليمن", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
            children=[
                div(
                    styles={"display": "flex", "alignItems": "flex-start", "gap": "var(--souq-space-2)"},
                    children=[
                        icon(ic, GREEN, {"fontSize": "var(--souq-icon-17)"}),
                        div(
                            styles={
                                "display": "flex",
                                "flexDirection": "column",
                                "gap": "var(--souq-space-1)",
                            },
                            children=[
                                text(title, "text-xs", TEXT, "var(--souq-weight-bold)"),
                                text(detail, "text-2xs", MUTED),
                            ],
                        ),
                    ],
                )
                for ic, title, detail in [
                    (
                        "lucide-badge-check",
                        "متاجر موثقة",
                        "تسوّق من بائعين مراجعين في كل محافظة",
                    ),
                    (
                        "lucide-wallet",
                        "حماية المبلغ",
                        "الدفع محجوز حتى استلام الطلب وفحصه",
                    ),
                    (
                        "lucide-truck",
                        "تغطية واسعة",
                        "توصيل بين صنعاء وعدن وتعز وكل المدن",
                    ),
                    (
                        "lucide-headset",
                        "متابعة مستمرة",
                        "دعم الطلبات والنزاعات باللغة العربية",
                    ),
                ]
            ],
        ),
    ]
)

register_steps = card(
    [
        text("بعد إنشاء الحساب", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        div(
                            styles={
                                "width": "var(--souq-size-22)",
                                "height": "var(--souq-size-22)",
                                "borderRadius": "var(--souq-radius-pill)",
                                "backgroundColor": "var(--souq-primary-soft)",
                                "display": "flex",
                                "alignItems": "center",
                                "justifyContent": "center",
                                "flexShrink": "0",
                            },
                            children=[text(str(i), "text-2xs", BLUE_DARK, "var(--souq-weight-bold)")],
                        ),
                        text(label, "text-xs", TEXT, "var(--souq-weight-bold)"),
                    ],
                )
                for i, label in [
                    (1, "تأكيد رقم الهاتف برمز التحقق"),
                    (2, "إكمال بيانات العنوان والمحفظة"),
                    (3, "ابدأ التسوق أو أنشئ متجرك"),
                ]
            ],
        ),
    ]
)

register_main = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "flex": "1",
        "minWidth": "0",
    },
    children=[register_intro, register_form, register_login_card],
)

register_side = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "flex": "1",
        "minWidth": "var(--souq-size-300)",
    },
    children=[register_benefits, register_steps],
)

register_layout = div(
    styles={
        "display": "flex",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container-mid)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-0) var(--souq-space-10) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-7)"},
    children=[register_main, register_side],
)

register_tree = phone_shell(
    [
        mobile_header("إنشاء حساب"),
        register_banner,
        register_layout,
    ],
    active="home",
)

register_script = """import { ref, computed } from "vue"
import { cartCount } from "@app/store.js"

export default function setup({ router }) {
	const fullName = ref("")
	const phone = ref("")
	const password = ref("")
	const confirmPassword = ref("")
	const terms = ref(true)
	const errorMessage = ref("")
	const passwordScore = computed(() => {
		const value = password.value
		let score = 0
		if (value.length >= 8) score += 1
		if (value.length >= 12) score += 1
		if (/[0-9]/.test(value)) score += 1
		if (/[^A-Za-z0-9]/.test(value)) score += 1
		return score
	})
	const strengthLabel = computed(() => [
		"أدخل كلمة المرور", "ضعيفة", "متوسطة", "قوية", "قوية جداً",
	][passwordScore.value])
	const confirmHint = computed(() => {
		if (!confirmPassword.value) return "كلمتا المرور متطابقتان تماماً"
		return password.value === confirmPassword.value
			? "كلمتا المرور متطابقتان"
			: "كلمتا المرور غير متطابقتان"
	})

	function submitRegister() {
		if (!fullName.value.trim()) {
			errorMessage.value = "يرجى إدخال الاسم الكامل"
			return
		}
		if (phone.value.replace(/\\D/g, "").length < 9) {
			errorMessage.value = "يرجى إدخال رقم هاتف يمني صحيح"
			return
		}
		if (password.value.length < 8) {
			errorMessage.value = "يجب أن تتكون كلمة المرور من 8 أحرف على الأقل"
			return
		}
		if (password.value !== confirmPassword.value) {
			errorMessage.value = "كلمتا المرور غير متطابقتان"
			return
		}
		if (!terms.value) {
			errorMessage.value = "يرجى الموافقة على الشروط والسياسة للمتابعة"
			return
		}
		errorMessage.value = ""
		router.push("/otp")
	}

	return {
		fullName, phone, password, confirmPassword, terms, errorMessage,
		passwordScore, strengthLabel, confirmHint,
		submitRegister, cartCount,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/register_page.json",
    register_tree,
    register_script,
    "Register",
    "/register",
    "إنشاء حساب",
)


# ========================================================= Address form
address_type_row = div(
    styles={
        "display": "grid",
        "gridTemplateColumns": "repeat(3, minmax(0,1fr))",
        "gap": "var(--souq-space-2)",
    },
    children=[
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "justifyContent": "center",
                "gap": "var(--souq-space-2)",
                "minHeight": "var(--souq-size-76)",
                "borderRadius": "var(--souq-radius-xl)",
                "backgroundColor": "{{ addressType === '"
                + key
                + "' ? 'var(--souq-border-active-color)' : 'var(--souq-surface)' }}",
                "border": "var(--souq-border-width-1) var(--souq-border-pattern-solid) {{ addressType === '"
                + key
                + "' ? 'var(--souq-border-active-color)' : 'var(--souq-border-inactive-color)' }}",
            },
            children=[
                icon(
                    ic,
                    "{{ addressType === '" + key + "' ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}",
                    {"fontSize": "var(--souq-icon-22)"},
                ),
                text(
                    label,
                    "text-xs",
                    "{{ addressType === '" + key + "' ? 'var(--souq-surface)' : 'var(--souq-ink)' }}",
                    "var(--souq-weight-bold)",
                ),
            ],
            events=run("click", f"addressType.value = '{key}'"),
        )
        for key, label, ic in [
            ("home", "المنزل", "lucide-house"),
            ("work", "العمل", "lucide-briefcase"),
            ("other", "أخرى", "lucide-map-pin"),
        ]
    ],
)

address_type_card = card(
    [
        text("نوع العنوان والتصنيف", "text-sm", TEXT, "var(--souq-weight-bold)"),
        address_type_row,
    ]
)

recipient_card = card(
    [
        text("بيانات المستلم", "text-sm", TEXT, "var(--souq-weight-bold)"),
        labelled_input(
            "اسم المستلم الثلاثي",
            "recipientName",
            "أحمد محمد الكبسي",
            "lucide-user-round",
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
            children=[
                text("رقم هاتف المستلم (واتساب للتوصيل)", "text-sm", TEXT, "var(--souq-weight-bold)"),
                div(
                    styles={
                        "display": "flex",
                        "alignItems": "center",
                        "gap": "var(--souq-space-2)",
                        "backgroundColor": "var(--souq-surface-muted)",
                        "borderRadius": "var(--souq-radius-xl)",
                        "padding": "var(--souq-space-0) var(--souq-space-3)",
                        "minHeight": "var(--souq-size-48)",
                        "direction": "ltr",
                    },
                    children=[
                        text("+967", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        block(
                            "TextInput",
                            props={
                                "type": "tel",
                                "placeholder": "771234567",
                                "modelValue": {
                                    "$type": "variable",
                                    "name": "recipientPhone",
                                },
                            },
                            styles={"flex": "1", "textAlign": "left"},
                        ),
                    ],
                ),
                text(
                    "سنرسل رسالة تأكيد عبر الواتساب فور انطلاق المندوب",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
    ]
)

location_card = card(
    [
        text("الموقع والمديرية", "text-sm", TEXT, "var(--souq-weight-bold)"),
        div(
            styles={
                "display": "grid",
                "gridTemplateColumns": "repeat(2, minmax(0,1fr))",
                "gap": "var(--souq-space-2)",
            },
            children=[
                block(
                    "Select",
                    props={
                        "placeholder": "المحافظة",
                        "modelValue": {"$type": "variable", "name": "city"},
                        "options": [
                            {"label": "صنعاء", "value": "صنعاء"},
                            {"label": "عدن", "value": "عدن"},
                            {"label": "تعز", "value": "تعز"},
                            {"label": "الحديدة", "value": "الحديدة"},
                            {"label": "إب", "value": "إب"},
                        ],
                    },
                ),
                block(
                    "Select",
                    props={
                        "placeholder": "المديرية",
                        "modelValue": {"$type": "variable", "name": "district"},
                        "options": [
                            {"label": "صنعاء القديمة", "value": "صنعاء القديمة"},
                            {"label": "حدة", "value": "حدة"},
                            {"label": "السبعين", "value": "السبعين"},
                            {"label": "التحرير", "value": "التحرير"},
                        ],
                    },
                ),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "gap": "var(--souq-space-2)",
                "backgroundColor": "var(--souq-primary-soft)",
                "borderRadius": "var(--souq-radius-md)",
                "padding": "var(--souq-space-2) var(--souq-space-3)",
            },
            children=[
                icon("lucide-navigation", BLUE_DARK, {"fontSize": "var(--souq-icon-16)"}),
                text(
                    "{{ coverageLabel }}",
                    "text-2xs",
                    BLUE_DARK,
                    "var(--souq-weight-medium)",
                ),
            ],
        ),
    ]
)

details_card = card(
    [
        text("اسم الشارع / الحي", "text-sm", TEXT, "var(--souq-weight-bold)"),
        labelled_input("الشارع أو الحي", "street", "شارع الزبيري", "lucide-signpost"),
        labelled_input(
            "تفاصيل المبنى والشقة",
            "building",
            "مبنى 15 - الطابق الثاني - شقة 4",
            "lucide-building-2",
        ),
        labelled_input(
            "أقرب معلم مميز", "landmark", "بالتقريب من جامع الصالح", "lucide-map-pin"
        ),
    ]
)

address_default = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3) var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        block(
            "Checkbox",
            props={
                "label": "تعيين كعنوان افتراضي لطلبات التوصيل والشحن",
                "modelValue": {"$type": "variable", "name": "isDefault"},
                "size": "sm",
            },
            styles={"flex": "1"},
        ),
    ],
)

address_actions = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    mobile={"display": "none"},
    children=[
        wide_button("حفظ العنوان والمتابعة", "saveDeliveryAddress()"),
        wide_button("إلغاء والعودة", "router.back()", outline=True),
    ],
)

address_save_bar = div(
    styles={
        "display": "none",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "borderTop": "var(--souq-border-hairline)",
        "padding": "var(--souq-space-3)",
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "var(--souq-size-67)",
        "zIndex": "9",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("{{ totalLabel }}", "text-base", TEXT, "var(--souq-weight-bold)"),
                text("{{ cartCount }} منتجات", "text-2xs", MUTED),
            ],
        ),
        block(
            "Button",
            props={"label": "حفظ العنوان", "variant": "solid", "theme": "blue", "size": "md"},
            styles={"flex": "1"},
            events=run("click", "saveDeliveryAddress()"),
        ),
    ],
)

address_preview = card(
    [
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                icon("lucide-map-pin", BLUE_DARK, {"fontSize": "var(--souq-icon-18)"}),
                text("معاينة العنوان", "text-sm", TEXT, "var(--souq-weight-bold)"),
            ],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "backgroundColor": BG,
                "borderRadius": "var(--souq-radius-xl)",
                "padding": "var(--souq-space-3)",
            },
            children=[
                text(
                    "{{ recipientName || 'اسم المستلم' }}",
                    "text-xs",
                    TEXT,
                    "var(--souq-weight-bold)",
                ),
                text(
                    "{{ recipientPhone ? '+967 ' + recipientPhone : 'رقم الهاتف' }}",
                    "text-2xs",
                    MUTED,
                    styles={"direction": "ltr"},
                ),
                text(
                    "{{ street || 'الشارع أو الحي' }} • {{ building || 'تفاصيل المبنى' }}",
                    "text-2xs",
                    MUTED,
                ),
                text(
                    "{{ city }}، {{ district }} • {{ landmark || 'بدون معلم' }}",
                    "text-2xs",
                    MUTED,
                ),
            ],
        ),
        text(
            "تظهر هذه المعاينة للبائع ومندوب التوصيل بعد الحفظ",
            "text-2xs",
            MUTED,
        ),
    ],
    margin="var(--souq-space-0)",
)

address_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-320)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[
        address_preview,
        card(
            [
                text("ملخص الطلب", "text-base", TEXT, "var(--souq-weight-bold)"),
                div(
                    visibility="{{ cartCount > 0 }}",
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
                    children=[
                        div(
                            styles={"display": "flex", "justifyContent": "space-between"},
                            children=[
                                text("المنتجات", "text-sm", MUTED),
                                text("{{ cartCount }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                            ],
                        ),
                        div(
                            styles={"display": "flex", "justifyContent": "space-between"},
                            children=[
                                text("الإجمالي", "text-sm", MUTED),
                                text("{{ totalLabel }}", "text-base", BLUE_DARK, "var(--souq-weight-bold)"),
                            ],
                        ),
                    ],
                ),
                div(
                    visibility="{{ cartCount === 0 }}",
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-2)"},
                    children=[
                        text("سلتك فارغة حالياً", "text-xs", MUTED),
                        inline_button("تصفح المنتجات", "router.push('/explore')"),
                    ],
                ),
                text(
                    "بعد حفظ العنوان ستنتقل إلى خطوة الدفع",
                    "text-2xs",
                    MUTED,
                ),
            ],
            margin="var(--souq-space-0)",
        ),
        card(
            [
                text("نصائح التوصيل", "text-base", TEXT, "var(--souq-weight-bold)"),
                text("• تأكد من اسم المستلم ورقم الواتساب", "text-xs", MUTED),
                text("• أضف أقرب معلم لتسريع وصول المندوب", "text-xs", MUTED),
                text("• يمكنك تعديل العنوان قبل تأكيد الطلب", "text-xs", MUTED),
            ],
            margin="var(--souq-space-0) var(--souq-space-4)",
        ),
    ],
)

address_form = form_body(
    [
        error_line("{{ errorMessage }}"),
        address_type_card,
        recipient_card,
        location_card,
        details_card,
        address_default,
        address_actions,
    ]
)

address_layout = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "gap": "var(--souq-space-0)"},
    children=[address_form, address_sidebar],
)

address_tree = phone_shell(
    [mobile_header("إضافة عنوان توصيل"), page_intro("إضافة عنوان توصيل جديد", "يرجى التأكد من الدقة لضمان وصول سريع", "lucide-map-pin", "var(--souq-success-soft)"), address_layout, address_save_bar],
    active="cart",
)

address_script = """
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

\tconst editingId = route.query?.id || ""
\tconst editing = addresses.find((item) => item.id === editingId)
\tconst existing = editing || address.value
\tif (existing) {
\t\taddressType.value = existing.addressType || "home"
\t\trecipientName.value = existing.recipientName || ""
\t\trecipientPhone.value = existing.recipientPhone || ""
\t\tcity.value = existing.city || "صنعاء"
\t\tdistrict.value = existing.district || "صنعاء القديمة"
\t\tstreet.value = existing.street || ""
\t\tbuilding.value = existing.building || ""
\t\tlandmark.value = existing.landmark || ""
\t\tisDefault.value = existing.isDefault !== false
\t}

	function saveDeliveryAddress() {
		if (!recipientName.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم المستلم"
			return
		}
		if (recipientPhone.value.replace(/\\D/g, "").length < 9) {
			errorMessage.value = "يرجى إدخال رقم هاتف صحيح للمستلم"
			return
		}
		if (!street.value.trim()) {
			errorMessage.value = "يرجى إدخال اسم الشارع أو الحي"
			return
		}
\t\tsaveAddress({
\t\t\tid: editingId || undefined,
\t\t\tlabel: editing?.label || (addressType.value === 'work' ? 'العمل' : 'المنزل'),
\t\t\taddressType: addressType.value,
\t\t\trecipientName: recipientName.value,
\t\t\trecipientPhone: recipientPhone.value,
\t\t\tcity: city.value,
\t\t\tdistrict: district.value,
\t\t\tstreet: street.value,
\t\t\tbuilding: building.value,
\t\t\tlandmark: landmark.value,
\t\t\tisDefault: isDefault.value,
\t\t})
\t\terrorMessage.value = ""
\t\trouter.push(editingId ? "/addresses" : "/checkout")
	}

	return {
		addressType, recipientName, recipientPhone, city, district, street,
		building, landmark, isDefault, errorMessage, totalLabel, coverageLabel,
\t\tsaveDeliveryAddress, cartCount, editingId,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/address_page.json",
    address_tree,
    address_script,
    "Address Form",
    "/address",
    "عنوان التوصيل",
)


# ========================================================= Account profile
account_hero = div(
    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)", "backgroundColor": BLUE_DARK, "borderRadius": "var(--souq-radius-3xl)", "padding": "var(--souq-space-4)", "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[
        div(
            styles={"width": "var(--souq-size-56)", "height": "var(--souq-size-56)", "borderRadius": "var(--souq-radius-pill)", "backgroundColor": "var(--souq-primary-light)", "display": "flex", "alignItems": "center", "justifyContent": "center", "flexShrink": 0},
            children=[text("أ", "text-xl", WHITE, "var(--souq-weight-bold)")],
        ),
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "flex": "1"},
            children=[
                text("أحمد محمد الكبسي", "text-lg", WHITE, "var(--souq-weight-bold)"),
                text("+967 771 234 567", "text-xs", "var(--souq-primary-soft)"),
                text("عضو في سوق اليمن", "text-2xs", "var(--souq-primary-soft)"),
            ],
        ),
        icon("lucide-badge-check", WHITE, {"fontSize": "var(--souq-icon-24)"}),
    ],
)

account_stats = div(
    styles={"display": "grid", "gridTemplateColumns": "repeat(4, minmax(0,1fr))", "gap": "var(--souq-space-2)", "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    mobile={"gridTemplateColumns": "repeat(2, minmax(0,1fr))"},
    children=[
        div(styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "var(--souq-space-1)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"}, children=[text("{{ ordersCount }}", "text-lg", BLUE_DARK, "var(--souq-weight-bold)"), text("طلباتي", "text-2xs", MUTED)]),
        div(styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "var(--souq-space-1)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"}, children=[text("{{ wishlistCount }}", "text-lg", RED, "var(--souq-weight-bold)"), text("المفضلة", "text-2xs", MUTED)]),
        div(styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "var(--souq-space-1)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"}, children=[text("{{ cartCount }}", "text-lg", GREEN, "var(--souq-weight-bold)"), text("السلة", "text-2xs", MUTED)]),
        div(styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "var(--souq-space-1)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"}, children=[text("{{ points }}", "text-lg", ORANGE, "var(--souq-weight-bold)"), text("النقاط", "text-2xs", MUTED)]),
    ],
)

appearance_card = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-3xl)", "padding": "var(--souq-space-4)", "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)"},
    children=[
        div(styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"}, children=[
            text("المظهر", "text-base", TEXT, "var(--souq-weight-bold)"),
            text("اختر نمط العرض المناسب لك", "text-xs", MUTED),
        ]),
        div(styles={"display": "flex", "gap": "var(--souq-space-2)"}, children=[
            div(
                styles={"display": "flex", "alignItems": "center", "justifyContent": "center", "gap": "var(--souq-space-2)", "flex": "1", "minHeight": "var(--souq-size-44)", "borderRadius": "var(--souq-radius-md)", "backgroundColor": "{{ themeMode === 'light' ? 'var(--souq-primary)' : 'var(--souq-surface-muted)' }}", "color": "{{ themeMode === 'light' ? 'var(--souq-surface)' : 'var(--souq-ink)' }}"},
                children=[icon("lucide-sun", "{{ themeMode === 'light' ? 'var(--souq-surface)' : 'var(--souq-ink-muted)' }}", {"fontSize": "var(--souq-icon-18)"}), text("فاتح", "text-sm", "{{ themeMode === 'light' ? 'var(--souq-surface)' : 'var(--souq-ink)' }}", "var(--souq-weight-medium)")],
                events=run("click", "setThemeMode('light')"),
            ),
            div(
                styles={"display": "flex", "alignItems": "center", "justifyContent": "center", "gap": "var(--souq-space-2)", "flex": "1", "minHeight": "var(--souq-size-44)", "borderRadius": "var(--souq-radius-md)", "backgroundColor": "{{ themeMode === 'dark' ? 'var(--souq-primary)' : 'var(--souq-surface-muted)' }}", "color": "{{ themeMode === 'dark' ? 'var(--souq-surface)' : 'var(--souq-ink)' }}"},
                children=[icon("lucide-moon", "{{ themeMode === 'dark' ? 'var(--souq-surface)' : 'var(--souq-ink-muted)' }}", {"fontSize": "var(--souq-icon-18)"}), text("داكن", "text-sm", "{{ themeMode === 'dark' ? 'var(--souq-surface)' : 'var(--souq-ink)' }}", "var(--souq-weight-medium)")],
                events=run("click", "setThemeMode('dark')"),
            ),
        ]),
    ],
)

account_rows = []
for ic, label, detail, color, script in [
    ("lucide-package", "طلباتي", "متابعة الطلبات وتفاصيل التوصيل", BLUE_DARK, "router.push('/orders')"),
    ("lucide-map-pin", "عناويني", "إدارة عناوين التوصيل", GREEN, "router.push('/addresses')"),
    ("lucide-heart", "المفضلة", "المنتجات المحفوظة", RED, "router.push('/wishlist')"),
    ("lucide-bell", "الإشعارات", "آخر التحديثات على طلباتك", ORANGE, "router.push('/notifications')"),
    ("lucide-message-circle", "الرسائل", "محادثاتك مع المتاجر", BLUE_DARK, "router.push('/messages')"),
    ("lucide-undo-2", "المرتجعات", "تتبع الإرجاع واسترداد المبلغ", GREEN, "router.push('/returns')"),
    ("lucide-scale", "نزاعاتي", "حالات التحكيم والشكاوى", ORANGE, "router.push('/disputes')"),
    ("lucide-store", "متجري", "صفحة المتجر العامة", BLUE_DARK, "router.push('/store')"),
]:
    account_rows.append(
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-2xl)", "padding": "var(--souq-space-3)"},
            children=[
                icon(ic, color, {"fontSize": "var(--souq-icon-20)"}),
                div(styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)", "flex": "1"}, children=[text(label, "text-sm", TEXT, "var(--souq-weight-bold)"), text(detail, "text-xs", MUTED)]),
                icon("lucide-chevron-left", MUTED, {"fontSize": "var(--souq-icon-17)"}),
            ],
            events=run("click", script),
        )
    )

account_list = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "margin": "var(--souq-space-4)", "maxWidth": "var(--souq-list-width)", "width": "calc(100% - var(--souq-size-32))"},
    children=[text("خدمات الحساب", "text-lg", TEXT, "var(--souq-weight-bold)")] + account_rows,
)

account_tree = phone_shell(
    [mobile_header("حسابي"), account_hero, account_stats, appearance_card, account_list],
    active="store",
)

account_script = """import { computed } from "vue"
import { cartCount, points, orders, wishlist, themeMode, setThemeMode } from "@app/store.js"

export default function setup() {
	const ordersCount = computed(() => Array.isArray(orders) ? orders.length : 0)
	const wishlistCount = computed(() => Array.isArray(wishlist) ? wishlist.length : 0)
	return { cartCount, points, ordersCount, wishlistCount, themeMode, setThemeMode }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/account_page.json",
    account_tree,
    account_script,
    "Account",
    "/account",
    "حسابي",
)


# ========================================================= Address book
address_book_card = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)", "backgroundColor": WHITE, "border": "var(--souq-border-hairline)", "borderRadius": "var(--souq-radius-3xl)", "padding": "var(--souq-space-4)"},
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"},
            children=[
                div(styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"}, children=[icon("lucide-house", BLUE_DARK, {"fontSize": "var(--souq-icon-20)"}), text("{{ dataItem.label }}", "text-sm", TEXT, "var(--souq-weight-bold)")]),
                div(styles={"backgroundColor": "var(--souq-success-soft)", "borderRadius": "var(--souq-radius-pill)", "padding": "var(--souq-space-1) var(--souq-space-2)"}, classes=["souq-badge", "souq-badge--success"], visibility="{{ dataItem.isDefault }}", children=[text("افتراضي", "text-2xs", GREEN, "var(--souq-weight-bold)")]),
            ],
        ),
        text("{{ dataItem.recipientName }}", "text-base", TEXT, "var(--souq-weight-bold)"),
        text("+967 {{ dataItem.recipientPhone }}", "text-sm", MUTED, styles={"direction": "ltr"}),
        text("{{ dataItem.addressText }}", "text-sm", MUTED, tag="p", styles={"lineHeight": "1.7"}),
        div(
            styles={"display": "flex", "gap": "var(--souq-space-2)", "flexWrap": "wrap"},
            children=[
                block("Button", props={"label": "تعديل", "variant": "outline", "theme": "blue", "size": "sm"}, styles={"flex": "1"}, events=run("click", "openEdit(dataItem.id)")),
                block("Button", props={"label": "افتراضي", "variant": "outline", "theme": "green", "size": "sm"}, styles={"flex": "1"}, visibility="{{ !dataItem.isDefault }}", events=run("click", "setDefaultAddress(dataItem.id)")),
                block("Button", props={"label": "حذف", "variant": "outline", "theme": "red", "size": "sm"}, styles={"flex": "1"}, events=run("click", "removeAddress(dataItem.id)")),
            ],
        ),
    ],
)

address_book_list = block(
    "Repeater",
    props={"data": "{{ items }}", "dataKey": "id", "emptyStateMessage": "لا توجد عناوين محفوظة"},
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-3)"},
    slots={"default": {"slotName": "default", "slotContent": [address_book_card]}},
)

address_book_empty = div(
    styles={"display": "flex", "flexDirection": "column", "alignItems": "center", "gap": "var(--souq-space-3)", "padding": "var(--souq-space-16) var(--souq-space-4)"},
    visibility="{{ !items.length }}",
    children=[
        div(styles={"width": "var(--souq-size-64)", "height": "var(--souq-size-64)", "borderRadius": "var(--souq-radius-pill)", "backgroundColor": BG, "display": "flex", "alignItems": "center", "justifyContent": "center"}, children=[icon("lucide-map-pin", LIGHT, {"fontSize": "var(--souq-icon-28)"})]),
        text("لا توجد عناوين محفوظة", "text-base", TEXT, "var(--souq-weight-bold)"),
        text("أضف عنوان توصيل لتسريع إتمام الطلبات", "text-sm", MUTED),
        block("Button", props={"label": "إضافة عنوان", "variant": "solid", "theme": "blue", "size": "md"}, events=run("click", "router.push('/address')")),
    ],
)

address_book_content = div(
    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-4)", "maxWidth": "var(--souq-reading-width)", "width": "100%", "margin": "var(--souq-space-0) auto", "padding": "var(--souq-space-5) var(--souq-space-4) var(--souq-space-7)"},
    children=[
        div(styles={"display": "flex", "alignItems": "center", "justifyContent": "space-between"}, children=[text("عناويني", "text-xl", TEXT, "var(--souq-weight-bold)"), text("{{ items.length }} عناوين", "text-xs", MUTED)]),
        address_book_list,
        div(
        visibility="{{ true }}",
            children=[block("Button", props={"label": "إضافة عنوان آخر", "variant": "outline", "theme": "blue", "size": "md"}, events=run("click", "router.push('/address')"))],
        ),
    ],
)

address_book_tree = phone_shell(
    [mobile_header("عناويني"), address_book_content], active="store"
)

address_book_script = """import { computed } from "vue"
import { addresses, removeAddress, setDefaultAddress } from "@app/store.js"

export default function setup({ router }) {
\tconst items = computed(() => addresses.map((item) => ({
\t\t...item,
\t\taddressText: [item.city, item.district, item.street, item.building, item.landmark].filter(Boolean).join("، "),
\t})))
\tfunction openEdit(id) {
\t\trouter.push("/address?id=" + id)
\t}
\tfunction remove(id) {
\t\tremoveAddress(id)
\t}
\tfunction makeDefault(id) {
\t\tsetDefaultAddress(id)
\t}
\treturn { addresses, items, openEdit, removeAddress: remove, setDefaultAddress: makeDefault }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/addresses_page.json",
    address_book_tree,
    address_book_script,
    "Address Book",
    "/addresses",
    "عناويني",
)


# ========================================================= Review form
review_banner = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "var(--souq-space-3)",
        "backgroundColor": "var(--souq-primary-soft)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
        "margin": "var(--souq-space-4) var(--souq-space-4) var(--souq-space-0)",
    },
    children=[
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-3)"},
            children=[
                icon("lucide-pen-line", BLUE_DARK, {"fontSize": "var(--souq-icon-22)"}),
                div(
                    styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
                    children=[
                        text("كتابة تقييم ومراجعة المنتج", "text-sm", TEXT, "var(--souq-weight-bold)"),
                        text(
                            "كونك جزءاً من مجتمع تسوق موثوق في اليمن", "text-2xs", MUTED
                        ),
                    ],
                ),
            ],
        ),
        div(
            styles={
                "backgroundColor": "var(--souq-success-soft)",
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-1) var(--souq-space-2)",
                "flexShrink": "0",
            },
            children=[text("مكافأة 50 نقطة", "text-2xs", "var(--souq-success)", "var(--souq-weight-bold)")],
        ),
    ],
)

review_product = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        div(
            styles={
                "width": "var(--souq-size-62)",
                "height": "var(--souq-size-62)",
                "borderRadius": "var(--souq-radius-xl)",
                "backgroundColor": "{{ product.tone }}",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
                "flexShrink": "0",
            },
            children=[icon("{{ product.icon }}", "var(--souq-ink-muted)", {"fontSize": "var(--souq-icon-30)"})],
        ),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                div(
                    styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
                    children=[
                        text("طلب YM-98421#", "text-2xs", MUTED),
                        icon("lucide-badge-check", GREEN, {"fontSize": "var(--souq-icon-13)"}),
                        text("شراء موثق", "text-2xs", GREEN, "var(--souq-weight-bold)"),
                    ],
                ),
                text("{{ product.name }}", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ product.vendor }}", "text-2xs", MUTED),
            ],
        ),
    ],
)

review_rating_card = card(
    [
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "alignItems": "center",
                "gap": "var(--souq-space-1)",
            },
            children=[
                text("التقييم العام", "text-base", TEXT, "var(--souq-weight-bold)"),
                text("اضغط على النجوم للتقييم", "text-2xs", MUTED),
            ],
        ),
        block(
            "Rating",
            props={
                "modelValue": {"$type": "variable", "name": "rating"},
                "max": 5,
                "size": "lg",
            },
            styles={"alignSelf": "center"},
        ),
        div(
            styles={
                "alignSelf": "center",
                "backgroundColor": "var(--souq-warning-soft)",
                "borderRadius": "var(--souq-radius-pill)",
                "padding": "var(--souq-space-1) var(--souq-space-3)",
            },
            children=[text("{{ ratingLabel }}", "text-sm", "var(--souq-warning)", "var(--souq-weight-bold)")],
        ),
    ]
)

review_tags_card = card(
    [
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("نقاط أعجابك", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("اختر ما ينطبق", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={"display": "flex", "flexWrap": "wrap", "gap": "var(--souq-space-2)"},
            children=[
                div(
                    styles={
                        "borderRadius": "var(--souq-radius-pill)",
                        "padding": "var(--souq-space-2) var(--souq-space-3)",
                        "backgroundColor": "{{ tagActive('"
                        + tag
                        + "') ? 'var(--souq-border-active-color)' : 'var(--souq-surface-muted)' }}",
                        "color": "{{ tagActive('"
                        + tag
                        + "') ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}",
                        "fontWeight": "var(--souq-weight-medium)",
                    },
                    children=[
                        text(
                            tag,
                            "text-xs",
                            "{{ tagActive('" + tag + "') ? 'var(--souq-surface)' : 'var(--souq-ink-subtle)' }}",
                            "var(--souq-weight-medium)",
                        )
                    ],
                    events=run("click", f"toggleTag('{tag}')"),
                )
                for tag in [
                    "مطابق للوصف",
                    "تغليف ممتاز",
                    "توصيل سريع",
                    "جودة عالية",
                    "سعر مناسب",
                ]
            ],
        ),
    ]
)

review_text_card = card(
    [
        div(
            styles={
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "space-between",
            },
            children=[
                text("رأيك في المنتج وتجربة الاستخدام", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("{{ reviewText.length }} / 500", "text-2xs", MUTED),
            ],
        ),
        block(
            "Textarea",
            props={
                "placeholder": "مثلاً: منتج ممتاز وأصلي 100%، التغليف كان محكماً ووصل بسرعة...",
                "modelValue": {"$type": "variable", "name": "reviewText"},
                "rows": 5,
            },
            styles={"width": "100%"},
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-1)"},
            children=[
                icon("lucide-shield-check", GREEN, {"fontSize": "var(--souq-icon-14)"}),
                text("مراجعتك ستشهر باسمك لتساعد بقية المتسوقين", "text-2xs", MUTED),
            ],
        ),
    ]
)

photo_tile = div(
    styles={
        "position": "relative",
        "width": "var(--souq-size-78)",
        "height": "var(--souq-size-78)",
        "borderRadius": "var(--souq-radius-xl)",
        "backgroundColor": "var(--souq-surface-alt)",
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "center",
        "flexShrink": "0",
    },
    children=[
        icon("lucide-image", "var(--souq-ink-muted-2)", {"fontSize": "var(--souq-icon-26)"}),
        div(
            styles={
                "position": "absolute",
                "top": "calc(-1 * var(--souq-size-6))",
                "left": "calc(-1 * var(--souq-size-6))",
                "width": "var(--souq-size-22)",
                "height": "var(--souq-size-22)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": "var(--souq-ink)",
                "display": "flex",
                "alignItems": "center",
                "justifyContent": "center",
            },
            children=[icon("lucide-x", WHITE, {"fontSize": "var(--souq-icon-13)"})],
            events=run("click", "removePhoto(dataItem.id)"),
        ),
    ],
)

photo_repeater = block(
    "Repeater",
    props={"data": "{{ photos }}", "dataKey": "id", "emptyStateMessage": ""},
    styles={"display": "flex", "gap": "var(--souq-space-2)"},
    slots={"default": {"slotName": "default", "slotContent": [photo_tile]}},
)

review_photos_card = card(
    [
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("إضافة صور أو فيديو المنتج (اختياري)", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("ساعد الآخرين برؤية تفاصيل الاستخدام الواقعية", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={"display": "flex", "alignItems": "center", "gap": "var(--souq-space-2)"},
            children=[
                photo_repeater,
                div(
                    styles={
                        "display": "flex",
                        "flexDirection": "column",
                        "alignItems": "center",
                        "justifyContent": "center",
                        "gap": "var(--souq-space-1)",
                        "width": "var(--souq-size-78)",
                        "height": "var(--souq-size-78)",
                        "borderRadius": "var(--souq-radius-xl)",
                        "border": "var(--souq-border-dashed)",
                        "backgroundColor": WHITE,
                        "flexShrink": "0",
                    },
                    children=[
                        icon("lucide-camera", BLUE_DARK, {"fontSize": "var(--souq-icon-22)"}),
                        text("الصور والفيديو", "text-2xs", BLUE_DARK, "var(--souq-weight-medium)"),
                        text("حتى 5 صور", "text-2xs", MUTED),
                    ],
                    events=run("click", "addPhoto()"),
                ),
            ],
        ),
    ]
)

recommend_row = div(
    styles={
        "display": "flex",
        "alignItems": "center",
        "justifyContent": "space-between",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "border": "var(--souq-border-hairline)",
        "borderRadius": "var(--souq-radius-2xl)",
        "padding": "var(--souq-space-3) var(--souq-space-4)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    children=[
        icon("lucide-thumbs-up", GREEN, {"fontSize": "var(--souq-icon-22)"}),
        div(
            styles={
                "display": "flex",
                "flexDirection": "column",
                "gap": "var(--souq-space-1)",
                "flex": "1",
            },
            children=[
                text("هل تنصح بهذا المنتج للآخرين؟", "text-sm", TEXT, "var(--souq-weight-bold)"),
                text("توصيتك تظهر ككلمة ثقة في الصفحة الرئيسية", "text-2xs", MUTED),
            ],
        ),
        div(
            styles={
                "width": "var(--souq-size-46)",
                "height": "var(--souq-size-26)",
                "borderRadius": "var(--souq-radius-pill)",
                "backgroundColor": "{{ recommend ? 'var(--souq-success-bright)' : 'var(--souq-border-inactive-color)' }}",
                "display": "flex",
                "alignItems": "center",
                "padding": "var(--souq-space-1)",
                "justifyContent": "{{ recommend ? 'flex-end' : 'flex-start' }}",
            },
            children=[
                div(
                    styles={
                        "width": "var(--souq-size-20)",
                        "height": "var(--souq-size-20)",
                        "borderRadius": "var(--souq-radius-pill)",
                        "backgroundColor": WHITE,
                    }
                )
            ],
            events=run("click", "recommend.value = !recommend.value"),
        ),
    ],
)

review_actions = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-2)",
        "margin": "var(--souq-space-0) var(--souq-space-4)",
    },
    mobile={"display": "none"},
    children=[
        wide_button("إرسال التقييم", "submitReview()", "green"),
        wide_button("إلغاء وتعديل لاحقاً", "router.back()", outline=True),
    ],
)

review_submit_bar = div(
    styles={
        "display": "none",
        "alignItems": "center",
        "gap": "var(--souq-space-3)",
        "backgroundColor": WHITE,
        "borderTop": "var(--souq-border-hairline)",
        "padding": "var(--souq-space-3)",
        "position": "fixed",
        "left": "0",
        "right": "0",
        "bottom": "var(--souq-size-67)",
        "zIndex": "9",
    },
    mobile={"display": "flex"},
    children=[
        div(
            styles={"display": "flex", "flexDirection": "column", "gap": "var(--souq-space-1)"},
            children=[
                text("+50 نقطة", "text-base", GREEN, "var(--souq-weight-bold)"),
                text("مكافأة التقييم", "text-2xs", MUTED),
            ],
        ),
        block(
            "Button",
            props={"label": "إرسال التقييم", "variant": "solid", "theme": "green", "size": "md"},
            styles={"flex": "1"},
            events=run("click", "submitReview()"),
        ),
    ],
)

review_sidebar = div(
    styles={
        "display": "flex",
        "flexDirection": "column",
        "gap": "var(--souq-space-4)",
        "width": "var(--souq-size-320)",
        "flexShrink": 0,
        "position": "sticky",
        "top": "var(--souq-size-16)",
        "alignSelf": "flex-start",
    },
    mobile={"width": "100%", "position": "static"},
    children=[
        card(
            [
                text("مكافأتك", "text-base", TEXT, "var(--souq-weight-bold)"),
                text("{{ points }}", "text-2xl", BLUE_DARK, "var(--souq-weight-bold)"),
                text("نقطة متاحة الآن • ستحصل على 50 نقطة بعد النشر", "text-2xs", MUTED),
            ],
            margin="var(--souq-space-0)",
        ),
        card(
            [
                text("كيف تكتب تقييماً مفيداً؟", "text-base", TEXT, "var(--souq-weight-bold)"),
                text("• اذكر مطابقة المنتج للوصف", "text-xs", MUTED),
                text("• اشرح جودة التغليف وسرعة التوصيل", "text-xs", MUTED),
                text("• أضف صوراً واقعية إن أمكن", "text-xs", MUTED),
                text("• كن صادقاً ومختصراً", "text-xs", MUTED),
            ],
            margin="var(--souq-space-0) var(--souq-space-4)",
        ),
    ],
)

review_form = form_body(
    [
        error_line("{{ errorMessage }}"),
        review_product,
        review_rating_card,
        review_tags_card,
        review_text_card,
        review_photos_card,
        recommend_row,
        review_actions,
    ]
)

review_layout = div(
    styles={
        "display": "flex",
        "flexDirection": "row",
        "alignItems": "flex-start",
        "gap": "var(--souq-space-6)",
        "width": "100%",
        "maxWidth": "var(--souq-container)",
        "margin": "var(--souq-space-0) auto",
        "padding": "var(--souq-space-0) var(--souq-space-0) var(--souq-space-7)",
    },
    mobile={"flexDirection": "column", "gap": "var(--souq-space-0)"},
    children=[review_form, review_sidebar],
)

review_tree = phone_shell(
    [mobile_header("تقييم المنتج"), review_banner, review_layout, review_submit_bar],
    active="home",
)

review_script = """import { ref, computed } from "vue"
import { products, formatPrice } from "@app/data.js"
import { cartCount, points, awardPoints, addReview } from "@app/store.js"

export default function setup({ route, router }) {
	const id = route.params?.id || "s24-ultra"
	const product = products.find((item) => item.id === id) || products[0]

	const rating = ref(5)
	const reviewText = ref("")
	const tags = ref([])
	const photos = ref([
		{ id: 1, label: "صورة 1" },
		{ id: 2, label: "صورة 2" },
	])
	const recommend = ref(true)
	const errorMessage = ref("")

	const ratingLabel = computed(() => {
		const labels = ["ضعيف", "مقبول", "جيد", "جيد جداً", "ممتاز جداً"]
		return labels[Math.max(0, Math.min(4, rating.value - 1))] + " (" + rating.value + "/5)"
	})

	function tagActive(label) {
		return tags.value.includes(label)
	}

	function toggleTag(label) {
		const index = tags.value.indexOf(label)
		if (index >= 0) tags.value.splice(index, 1)
		else tags.value.push(label)
	}

	function addPhoto() {
		if (photos.value.length >= 5) return
		photos.value.push({ id: Date.now(), label: "صورة جديدة" })
	}

	function removePhoto(id) {
		const index = photos.value.findIndex((photo) => photo.id === id)
		if (index >= 0) photos.value.splice(index, 1)
	}

	function submitReview() {
		if (!reviewText.value.trim()) {
			errorMessage.value = "يرجى كتابة رأيك قبل إرسال التقييم"
			return
		}
		const saved = addReview({
			productId: product.id,
			rating: rating.value,
			text: reviewText.value,
			tags: tags.value,
			recommend: recommend.value,
			photos: photos.value.map((photo) => photo.label),
		})
		if (!saved) {
			errorMessage.value = "تعذر حفظ التقييم لهذا المنتج"
			return
		}
		awardPoints(50)
		errorMessage.value = ""
		router.push("/product?id=" + product.id)
	}

	return {
		product, formatPrice, rating, ratingLabel, reviewText, tags, photos,
		recommend, errorMessage, tagActive, toggleTag, addPhoto, removePhoto,
		submitReview, cartCount, points,
	}
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/review_page.json",
    review_tree,
    review_script,
    "Review Form",
    "/review/:id",
    "تقييم المنتج",
)


# ========================================================= Forgot / reset password
forgot_tree = phone_shell(
    [
        mobile_header("استعادة كلمة المرور"),
        page_intro("استعادة كلمة المرور", "سنرسل رمزاً مكوناً من 6 أرقام إلى رقمك المسجل", "lucide-key-round", "var(--souq-primary-soft)"),
        form_body([
            labelled_input("رقم الهاتف", "phone", "771234567", "lucide-smartphone", "tel", "استخدم الرقم الذي سجلت به حسابك"),
            error_line("errorMessage"),
            div(styles={"backgroundColor": "var(--souq-success-soft)", "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2) var(--souq-space-3)"}, classes=["souq-alert", "souq-alert--success"], visibility="{{ !!message }}", children=[text("{{ message }}", "text-xs", GREEN, "var(--souq-weight-medium)")]),
            div(styles={"backgroundColor": BG, "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2) var(--souq-space-3)"}, classes=["souq-alert", "souq-alert--info"], visibility="{{ !!demoCode }}", children=[text("{{ demoCode }}", "text-sm", BLUE_DARK, "var(--souq-weight-bold)", styles={"direction": "ltr"})]),
            wide_button("إرسال رمز الاستعادة", "requestCode()"),
            div(visibility="{{ codeSent }}", styles={"padding": "var(--souq-space-1) var(--souq-space-0)"}, children=[wide_button("متابعة إعادة التعيين", "goReset()", outline=True)]),
        ]),
    ],
    active="home",
)

forgot_script = """import { ref } from "vue"
import { requestPasswordReset } from "@app/store.js"

export default function setup({ router }) {
\tconst phone = ref("")
\tconst message = ref("")
\tconst demoCode = ref("")
\tconst errorMessage = ref("")
\tconst codeSent = ref(false)

\tfunction requestCode() {
\t\terrorMessage.value = ""
\t\tconst result = requestPasswordReset(phone.value)
\t\tif (!result.ok) {
\t\t\terrorMessage.value = result.message
\t\t\tcodeSent.value = false
\t\t\treturn
\t\t}
\t\tmessage.value = result.message
\t\tdemoCode.value = "الرمز التجريبي: " + result.code
\t\tcodeSent.value = true
\t}

\tfunction goReset() {
\t\trouter.push("/reset-password?phone=" + encodeURIComponent(phone.value))
\t}

\treturn { phone, message, demoCode, errorMessage, codeSent, requestCode, goReset }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/forgot_password_page.json",
    forgot_tree,
    forgot_script,
    "Forgot Password",
    "/forgot-password",
    "استعادة كلمة المرور",
)

reset_tree = phone_shell(
    [
        mobile_header("إعادة تعيين كلمة المرور"),
        page_intro("كلمة مرور جديدة", "أدخل الرمز الذي وصلك وكلمة المرور الجديدة", "lucide-lock-keyhole", "var(--souq-success-soft)"),
        form_body([
            text("{{ phoneLabel }}", "text-xs", MUTED, styles={"direction": "ltr"}),
            labelled_input("رمز الاستعادة", "code", "482915", "lucide-shield-check", "text", "الرمز المكون من 6 أرقام", "left"),
            labelled_input("كلمة المرور الجديدة", "password", "6 أحرف على الأقل", "lucide-lock", "password"),
            error_line("errorMessage"),
            div(styles={"backgroundColor": "var(--souq-success-soft)", "borderRadius": "var(--souq-radius-md)", "padding": "var(--souq-space-2) var(--souq-space-3)"}, classes=["souq-alert", "souq-alert--success"], visibility="{{ !!message }}", children=[text("{{ message }}", "text-xs", GREEN, "var(--souq-weight-medium)")]),
            wide_button("تحديث كلمة المرور", "submitReset()"),
            inline_button("العودة لتسجيل الدخول", "router.push('/login')"),
        ]),
    ],
    active="home",
)

reset_script = """import { ref, computed } from "vue"
import { resetPassword } from "@app/store.js"

export default function setup({ route, router }) {
\tconst code = ref("")
\tconst password = ref("")
\tconst errorMessage = ref("")
\tconst message = ref("")
\tconst phoneLabel = computed(() => route.query?.phone ? "رقم الهاتف: " + route.query.phone : "إعادة تعيين كلمة المرور")

\tfunction submitReset() {
\t\terrorMessage.value = ""
\t\tmessage.value = ""
\t\tconst result = resetPassword(code.value, password.value)
\t\tif (!result.ok) {
\t\t\terrorMessage.value = result.message
\t\t\treturn
\t\t}
\t\tmessage.value = result.message
\t\tsetTimeout(() => router.push("/login"), 900)
\t}

\treturn { code, password, errorMessage, message, phoneLabel, submitReset }
}
"""
write_page(
    r"/home/ahmed/marketplace-studio/reset_password_page.json",
    reset_tree,
    reset_script,
    "Reset Password",
    "/reset-password",
    "إعادة تعيين كلمة المرور",
)
print("account pages json written")
