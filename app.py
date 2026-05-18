import matplotlib.pyplot as plt
import streamlit as st

from fuzzy_logic import (
    RULE_DESCRIPTIONS,
    SCENARIOS,
    battery,
    cpu_temp,
    evaluate_performance,
    performance,
    ram_usage,
    workload,
)


st.set_page_config(
    page_title="Laptop Performans Yonetim Sistemi",
    layout="wide",
)


def draw_gauge(score, mode):
    fig, ax = plt.subplots(figsize=(7, 3.8), subplot_kw={"projection": "polar"})
    ax.set_theta_offset(3.14159)
    ax.set_theta_direction(-1)
    ax.set_ylim(0, 1)
    ax.set_axis_off()

    ranges = [
        (0, 25, "#2fb344"),
        (25, 50, "#339af0"),
        (50, 75, "#f59f00"),
        (75, 100, "#e03131"),
    ]

    for start, end, color in ranges:
        theta_start = (start / 100) * 3.14159
        theta_width = ((end - start) / 100) * 3.14159
        ax.bar(
            theta_start,
            0.22,
            width=theta_width,
            bottom=0.62,
            align="edge",
            color=color,
            alpha=0.9,
        )

    needle_angle = (score / 100) * 3.14159
    ax.plot([needle_angle, needle_angle], [0.0, 0.85], color="#111827", linewidth=4)
    ax.scatter([needle_angle], [0.0], s=90, color="#111827")
    ax.text(3.14159 / 2, 0.25, f"{score:.1f}", ha="center", va="center", fontsize=30, fontweight="bold")
    ax.text(3.14159 / 2, 0.08, mode, ha="center", va="center", fontsize=12)

    return fig


def draw_membership_plots(cpu_value, ram_value, battery_value, workload_value, score):
    fig, axs = plt.subplots(2, 3, figsize=(17, 8))

    plots = [
        (axs[0, 0], cpu_temp, cpu_value, "CPU Sıcaklığı", "C"),
        (axs[0, 1], ram_usage, ram_value, "RAM Kullanımı", "%"),
        (axs[0, 2], battery, battery_value, "Batarya Seviyesi", "%"),
        (axs[1, 0], workload, workload_value, "İş Yükü / Senaryo", "%"),
        (axs[1, 1], performance, score, "Performans Çıkışı", "skor"),
    ]

    for ax, variable, current_value, title, unit in plots:
        for label in variable.terms:
            ax.plot(variable.universe, variable[label].mf, label=label)
        ax.axvline(current_value, color="#e03131", linestyle="--", linewidth=2)
        ax.set_title(f"{title}: {current_value:.1f} {unit}")
        ax.set_ylim(-0.05, 1.05)
        ax.grid(alpha=0.2)
        ax.legend()

    axs[1, 2].axis("off")
    axs[1, 2].text(
        0.02,
        0.75,
        "Model Ozeti\n\n"
        "4 girdi degiskeni\n"
        "20 bulanık karar kurali\n"
        "Mamdani cikarim yapisi\n"
        "0-100 performans skoru",
        fontsize=14,
        va="top",
    )

    plt.tight_layout()
    return fig


def draw_rule_activation_plot(rule_activations):
    active_rules = [rule for rule in rule_activations if rule["Aktivasyon"] > 0]
    top_rules = active_rules[:8]

    fig, ax = plt.subplots(figsize=(10, 4.5))

    if not top_rules:
        ax.text(0.5, 0.5, "Aktif kural bulunamadı", ha="center", va="center", fontsize=14)
        ax.set_axis_off()
        return fig

    labels = [rule["Kural"] for rule in top_rules]
    values = [rule["Aktivasyon"] for rule in top_rules]
    colors = ["#e03131" if value >= 0.6 else "#f59f00" if value >= 0.3 else "#339af0" for value in values]

    ax.barh(labels, values, color=colors)
    ax.set_xlim(0, 1)
    ax.invert_yaxis()
    ax.set_xlabel("Aktivasyon derecesi")
    ax.set_title("En Aktif Bulanık Kurallar")
    ax.grid(axis="x", alpha=0.2)

    for index, value in enumerate(values):
        ax.text(value + 0.02, index, f"{value:.2f}", va="center")

    plt.tight_layout()
    return fig


def mode_badge(mode):
    colors = {
        "Güç Tasarrufu": "#2fb344",
        "Dengeli": "#339af0",
        "Performans": "#f59f00",
        "Maksimum Performans": "#e03131",
    }
    return colors.get(mode, "#339af0")


st.title("Bulanık Mantık Tabanlı Akıllı Laptop Performans Yönetim Sistemi")
st.caption("CPU, RAM, batarya ve kullanım senaryosunu birlikte değerlendiren karar destek paneli.")

st.sidebar.header("Sistem Parametreleri")
with st.sidebar.form("calculation_form"):
    scenario_name = st.selectbox("Hazır senaryo", list(SCENARIOS.keys()), index=1)
    scenario = SCENARIOS[scenario_name]

    st.caption("Senaryoyu seç, sonra degerleri istersen elle ayarla.")
    cpu_value = st.slider("CPU sıcaklığı (C)", 30, 100, scenario["cpu_temp"])
    ram_value = st.slider("RAM kullanımı (%)", 0, 100, scenario["ram_usage"])
    battery_value = st.slider("Batarya seviyesi (%)", 0, 100, scenario["battery"])
    workload_value = st.slider("İş yükü / kullanım senaryosu (%)", 0, 100, scenario["workload"])
    calculate = st.form_submit_button("Performansi Hesapla", use_container_width=True)

if calculate:
    st.sidebar.success("Yeni degerlerle hesaplama yapildi.")

result = evaluate_performance(cpu_value, ram_value, battery_value, workload_value)
score = result["score"]
mode = result["mode"]
badge_color = mode_badge(mode)

metric_cols = st.columns(5)
metric_cols[0].metric("CPU", f"{cpu_value} C")
metric_cols[1].metric("RAM", f"%{ram_value}")
metric_cols[2].metric("Batarya", f"%{battery_value}")
metric_cols[3].metric("Is Yuku", f"%{workload_value}")
metric_cols[4].metric("Skor", f"{score:.2f}")

left, right = st.columns([1.15, 1])

with left:
    st.subheader("Performans Gösterge Paneli")
    st.pyplot(draw_gauge(score, mode), use_container_width=True)

with right:
    st.subheader("Önerilen Sistem Modu")
    st.markdown(
        f"""
        <div style="border-left: 8px solid {badge_color}; padding: 16px 18px; background: #f8fafc;">
            <div style="font-size: 30px; font-weight: 700; color: #111827;">{mode}</div>
            <div style="font-size: 16px; color: #334155; margin-top: 8px;">
                Fan önerisi: <b>{result["fan_level"]}</b><br>
                Tahmini enerji tüketimi: <b>{result["battery_usage"]}% / saat</b>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.progress(int(score))

    st.write("Karar aciklamalari:")
    for explanation in result["explanations"]:
        st.info(explanation)

tab_analysis, tab_active_rules, tab_rules, tab_graphs, tab_scenarios = st.tabs(
    ["Öneriler", "Aktif Kurallar", "Kural Tabanı", "Üyelik Grafikleri", "Senaryo Karşılaştırma"]
)

with tab_analysis:
    st.subheader("Kullanıcıya Öneriler")
    for recommendation in result["recommendations"]:
        st.write(f"- {recommendation}")

    st.subheader("Sunumda Vurgulanabilecek Nokta")
    st.write(
        "Bu sistem klasik eşik değerlerle karar vermek yerine birden fazla belirsiz girdiyi "
        "aynı anda değerlendirmektedir. Bu nedenle aynı CPU veya RAM değeri, batarya ve iş yükü "
        "durumuna göre farklı performans kararları alınabilir."
    )

with tab_active_rules:
    st.subheader("Aktif Kural Aktivasyonlari")
    active_rules = [rule for rule in result["rule_activations"] if rule["Aktivasyon"] > 0]

    st.pyplot(draw_rule_activation_plot(result["rule_activations"]), use_container_width=True)

    if active_rules:
        st.dataframe(active_rules, use_container_width=True, hide_index=True)
    else:
        st.info("Bu giriş kombinasyonunda belirgin aktivasyon oluşan kural bulunamadı.")

with tab_rules:
    st.subheader("Bulanık Kural Tabanı")
    st.dataframe(
        [{"Kural": code, "Kosul": condition, "Sonuc": output} for code, condition, output in RULE_DESCRIPTIONS],
        use_container_width=True,
        hide_index=True,
    )

with tab_graphs:
    st.subheader("Üyelik Fonksiyonları")
    st.pyplot(
        draw_membership_plots(cpu_value, ram_value, battery_value, workload_value, score),
        use_container_width=True,
    )

with tab_scenarios:
    st.subheader("Hazır Senaryoların Karşılaştırması")
    rows = []
    for name, values in SCENARIOS.items():
        scenario_result = evaluate_performance(
            values["cpu_temp"],
            values["ram_usage"],
            values["battery"],
            values["workload"],
        )
        rows.append(
            {
                "Senaryo": name,
                "CPU": values["cpu_temp"],
                "RAM": values["ram_usage"],
                "Batarya": values["battery"],
                "Is Yuku": values["workload"],
                "Skor": round(scenario_result["score"], 2),
                "Mod": scenario_result["mode"],
            }
        )

    st.dataframe(rows, use_container_width=True, hide_index=True)
