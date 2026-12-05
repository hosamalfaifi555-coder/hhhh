import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("🛡️ محاكاة منظومة الدفاع الذكي (SDS)")
st.write("هذه المحاكاة توضح فرز الأهداف الحقيقية عن البالونات الخداعية وتحييدها بالليزر.")

# زر الإطلاق
if st.button("🚀 بدء المحاكاة الميدانية"):
    st.success("تم إطلاق الصاروخ ونشر الأهداف بنجاح!")
    
    # رسم بياني توضيحي للمحاكاة
    fig, ax = plt.subplots(figsize=(8, 4))
    
    # إحداثيات الأهداف في الغلاف الجوي
    x_decoy = np.array([1, 2, 3, 4])
    y_decoy = np.array([5, 4.2, 3.1, 1.5])  # البالونات تتباطأ وتنحرف
    
    x_warhead = np.array([1, 2, 3, 4, 5])
    y_warhead = np.array([5, 4.8, 4.6, 4.4, 6.5])  # الرأس الحقيقي يحافظ على زخمه ثم ينحرف بالأعلى بفعل الليزر
    
    ax.scatter(x_decoy, y_decoy, color='cyan', s=100, label='أهداف خداعية (تبلغت)')
    ax.scatter(x_warhead[:4], y_warhead[:4], color='orange', s=150, marker='^', label='رأس حقيقي')
    ax.scatter(x_warhead[4], y_warhead[4], color='red', s=200, marker='*', label='التحييد بالليزر 🎯')
    
    ax.plot(x_warhead, y_warhead, color='red', linestyle='--', alpha=0.6)
    
    ax.set_facecolor('#0b0f19')
    fig.patch.set_facecolor('#0b0f19')
    ax.legend(loc='upper left')
    ax.set_title("مخطط مسار الأجسام والتحييد بالليزر", color='white')
    
    st.pyplot(fig)
