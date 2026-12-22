import streamlit as st
import math

st.set_page_config(page_title="Superelevation AI", page_icon="🛣️", layout="centered")

st.title("🛣️ Superelevation AI")
st.caption("Highway geometric design calculator | حاسبة التعلّق العرضي للطريق")

lang = st.radio("Language / اللغة", ["العربية", "English"], horizontal=True)
ar = lang == "العربية"

st.info(
    "أداة تعليمية أولية للحسابات الأساسية. تحقّق من معايير الجهة المحلية ومخططات المشروع قبل اعتماد أي تصميم."
    if ar else
    "An educational starter calculator. Verify the governing local design standards and project plans before adopting any design."
)

st.subheader("مدخلات التصميم" if ar else "Design inputs")
v = st.number_input("سرعة التصميم (كم/ساعة)" if ar else "Design speed (km/h)", min_value=10.0, max_value=200.0, value=80.0, step=5.0)
r = st.number_input("نصف قطر المنحنى (م)" if ar else "Curve radius (m)", min_value=10.0, max_value=10000.0, value=250.0, step=10.0)
f = st.number_input("معامل الاحتكاك الجانبي التصميمي f" if ar else "Design side-friction factor f", min_value=0.0, max_value=0.5, value=0.12, step=0.01, format="%.2f")
emax_pct = st.number_input("أقصى ميل عرضي مسموح (%)" if ar else "Maximum superelevation (%)", min_value=2.0, max_value=12.0, value=8.0, step=0.5)
emax = emax_pct / 100.0

if st.button("احسب" if ar else "Calculate", type="primary", use_container_width=True):
    e_req = (v ** 2) / (127.0 * r) - f
    e_percent = e_req * 100.0

    st.subheader("النتيجة" if ar else "Result")
    c1, c2 = st.columns(2)
    c1.metric("الميل المطلوب e" if ar else "Required e", f"{e_percent:.2f}%")
    c2.metric("الحد الأقصى" if ar else "Maximum e", f"{emax_pct:.2f}%")

    if e_req < 0:
        st.warning("الناتج سالب؛ راجعي قيمة الاحتكاك ونصف القطر ومعيار التصميم." if ar else "The result is negative; review friction, radius, and the applicable design method.")
    elif e_req <= emax:
        st.success("الميل المحسوب لا يتجاوز الحد الأقصى المدخل." if ar else "The calculated superelevation does not exceed the entered maximum.")
    else:
        st.error("الميل المحسوب يتجاوز الحد الأقصى المدخل؛ يلزم تعديل التصميم أو اتباع طريقة توزيع e و f المعتمدة." if ar else "The calculated superelevation exceeds the entered maximum; revise the design or use the governing e/f distribution method.")

    st.markdown("**خطوات الحل**" if ar else "**Calculation steps**")
    st.write("المعادلة المستخدمة:  e + f = V² / (127R)")
    st.write(f"e = ({v:.2f}² / (127 × {r:.2f})) − {f:.2f}")
    st.write(f"e = {e_req:.5f} = {e_percent:.2f}%")

    st.caption(
        "ملاحظة: هذه المعادلة تحسب e من قيم V وR وf المدخلة. لا تشمل هذه النسخة تصميم طول الانتقال أو توزيع الميل أو فحوصات جميع معايير AASHTO."
        if ar else
        "Note: This computes e from the entered V, R, and f. This version does not design transition length, superelevation runoff distribution, or perform all AASHTO checks."
    )

with st.expander("تعريف الرموز" if ar else "Variable definitions"):
    st.write("V: سرعة التصميم (كم/ساعة) | R: نصف قطر المنحنى (م) | e: الميل العرضي كقيمة عشرية | f: معامل الاحتكاك الجانبي.")
    st.write("V: design speed (km/h) | R: curve radius (m) | e: superelevation as a decimal | f: side-friction factor.")
