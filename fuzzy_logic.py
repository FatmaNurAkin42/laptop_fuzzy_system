import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


# -------------------------
# Bulanik degiskenler
# -------------------------
cpu_temp = ctrl.Antecedent(np.arange(30, 101, 1), "cpu_temp")
ram_usage = ctrl.Antecedent(np.arange(0, 101, 1), "ram_usage")
battery = ctrl.Antecedent(np.arange(0, 101, 1), "battery")
workload = ctrl.Antecedent(np.arange(0, 101, 1), "workload")

performance = ctrl.Consequent(np.arange(0, 101, 1), "performance")


# -------------------------
# Uyelik fonksiyonlari
# -------------------------
cpu_temp["low"] = fuzz.trapmf(cpu_temp.universe, [30, 30, 45, 60])
cpu_temp["medium"] = fuzz.trimf(cpu_temp.universe, [50, 65, 80])
cpu_temp["high"] = fuzz.trapmf(cpu_temp.universe, [70, 85, 100, 100])

ram_usage["low"] = fuzz.trapmf(ram_usage.universe, [0, 0, 20, 40])
ram_usage["medium"] = fuzz.trimf(ram_usage.universe, [30, 50, 70])
ram_usage["high"] = fuzz.trapmf(ram_usage.universe, [60, 80, 100, 100])

battery["critical"] = fuzz.trapmf(battery.universe, [0, 0, 15, 35])
battery["normal"] = fuzz.trimf(battery.universe, [25, 50, 75])
battery["high"] = fuzz.trapmf(battery.universe, [65, 85, 100, 100])

workload["light"] = fuzz.trapmf(workload.universe, [0, 0, 20, 40])
workload["normal"] = fuzz.trimf(workload.universe, [30, 50, 70])
workload["heavy"] = fuzz.trapmf(workload.universe, [60, 80, 100, 100])

performance["power_save"] = fuzz.trapmf(performance.universe, [0, 0, 15, 35])
performance["balanced"] = fuzz.trimf(performance.universe, [25, 45, 65])
performance["performance"] = fuzz.trimf(performance.universe, [55, 70, 85])
performance["max_performance"] = fuzz.trapmf(performance.universe, [75, 90, 100, 100])
performance.defuzzify_method = "centroid"


# -------------------------
# Kural tabani
# -------------------------
RULE_DESCRIPTIONS = [
    ("R1", "Batarya kritik", "Güç tasarrufu"),
    ("R2", "CPU sıcaklığı yüksek", "Dengeli mod"),
    ("R3", "CPU yüksek ve RAM yüksek", "Dengeli mod"),
    ("R4", "CPU düşük, batarya yüksek ve iş yuku ağır", "Maksimum performans"),
    ("R5", "CPU düşük, RAM yüksek, batarya yüksek", "Maksimum performans"),
    ("R6", "CPU orta ve RAM orta", "Dengeli mod"),
    ("R7", "CPU orta, batarya yüksek ve iş yükü ağır", "Performans modu"),
    ("R8", "RAM yüksek, batarya normal ve iş yuku ağır", "Performans modu"),
    ("R9", "İş yuku hafif ve batarya normal/yüksek", "Dengeli mod"),
    ("R10", "CPU düşük ve batarya kritik", "Güç tasarrufu"),
    ("R11", "CPU orta ve batarya kritik", "Güç tasarrufu"),
    ("R12", "CPU yüksek ve batarya kritik", "Güç tasarrufu"),
    ("R13", "CPU düşük ve iş yuku normal", "Performans modu"),
    ("R14", "CPU orta, RAM yüksek ve iş yükü ağır", "Performans modu"),
    ("R15", "CPU düşük, RAM düşük ve iş yükü hafif", "Dengeli mod"),
    ("R16", "CPU yüksek, RAM düşük ve iş yükü hafif", "Dengeli mod"),
    ("R17", "Batarya yüksek, CPU düşük ve RAM düşük", "Dengeli mod"),
    ("R18", "Batarya yüksek, CPU düşük ve iş yükü ağır", "Maksimum performans"),
    ("R19", "Batarya normal ve iş yükü normal", "Dengeli mod"),
    ("R20", "Batarya yüksek ve iş yükü normal", "Performans modu"),
]

rules = [
    ctrl.Rule(battery["critical"], performance["power_save"]),
    ctrl.Rule(cpu_temp["high"], performance["balanced"]),
    ctrl.Rule(cpu_temp["high"] & ram_usage["high"], performance["balanced"]),
    ctrl.Rule(cpu_temp["low"] & battery["high"] & workload["heavy"], performance["max_performance"]),
    ctrl.Rule(cpu_temp["low"] & ram_usage["high"] & battery["high"], performance["max_performance"]),
    ctrl.Rule(cpu_temp["medium"] & ram_usage["medium"], performance["balanced"]),
    ctrl.Rule(cpu_temp["medium"] & battery["high"] & workload["heavy"], performance["performance"]),
    ctrl.Rule(ram_usage["high"] & battery["normal"] & workload["heavy"], performance["performance"]),
    ctrl.Rule(workload["light"] & (battery["normal"] | battery["high"]), performance["balanced"]),
    ctrl.Rule(cpu_temp["low"] & battery["critical"], performance["power_save"]),
    ctrl.Rule(cpu_temp["medium"] & battery["critical"], performance["power_save"]),
    ctrl.Rule(cpu_temp["high"] & battery["critical"], performance["power_save"]),
    ctrl.Rule(cpu_temp["low"] & workload["normal"], performance["performance"]),
    ctrl.Rule(cpu_temp["medium"] & ram_usage["high"] & workload["heavy"], performance["performance"]),
    ctrl.Rule(cpu_temp["low"] & ram_usage["low"] & workload["light"], performance["balanced"]),
    ctrl.Rule(cpu_temp["high"] & ram_usage["low"] & workload["light"], performance["balanced"]),
    ctrl.Rule(battery["high"] & cpu_temp["low"] & ram_usage["low"], performance["balanced"]),
    ctrl.Rule(battery["high"] & cpu_temp["low"] & workload["heavy"], performance["max_performance"]),
    ctrl.Rule(battery["normal"] & workload["normal"], performance["balanced"]),
    ctrl.Rule(battery["high"] & workload["normal"], performance["performance"]),
]

performance_ctrl = ctrl.ControlSystem(rules)


SCENARIOS = {
    "Ders / Ofis": {"cpu_temp": 50, "ram_usage": 45, "battery": 70, "workload": 35},
    "Yazilim Gelistirme": {"cpu_temp": 68, "ram_usage": 75, "battery": 60, "workload": 70},
    "Oyun / Render": {"cpu_temp": 78, "ram_usage": 85, "battery": 85, "workload": 90},
    "Dusuk Batarya": {"cpu_temp": 55, "ram_usage": 50, "battery": 18, "workload": 45},
    "Asiri Isinma": {"cpu_temp": 92, "ram_usage": 70, "battery": 65, "workload": 75},
    "Video Izleme": {"cpu_temp": 48, "ram_usage": 35, "battery": 55, "workload": 30},
}


def get_mode(score):
    if score <= 25:
        return "Güç Tasarrufu"
    if score <= 50:
        return "Dengeli"
    if score <= 75:
        return "Performans"
    return "Maksimum Performans"


def get_fan_level(cpu_value, score):
    if cpu_value >= 85:
        return "Yüksek fan"
    if cpu_value >= 70 or score >= 70:
        return "Orta fan"
    return "Düşük fan"


def estimate_battery_usage(score, workload_value):
    estimate = 4 + (score * 0.08) + (workload_value * 0.04)
    return round(min(max(estimate, 5), 16), 1)


def get_active_explanations(cpu_value, ram_value, battery_value, workload_value, score):
    explanations = []

    if battery_value < 30:
        explanations.append("Batarya kritik olduğu için güç tasarrufu önceliklendirildi.")
    if cpu_value > 80:
        explanations.append("CPU sıcaklığı yüksek olduğu için sistem performansı kontrollü tutuyor.")
    if ram_value > 70 and workload_value > 60:
        explanations.append("RAM kullanımı ve iş yükü yüksek olduğu için daha güçlü çalışma modu gerekli.")
    if battery_value > 70 and cpu_value < 60 and workload_value > 60:
        explanations.append("Batarya yeterli ve sıcaklık düşük olduğu için maksimum performans güvenli görünüyor.")
    if 45 <= score <= 65:
        explanations.append("Girdiler dengeli olduğu için sistem orta seviye performans öneriyor.")
    if not explanations:
        explanations.append("Standart bulanık karar kuralları sonucunda bu mod seçildi.")

    return explanations


def get_recommendations(cpu_value, ram_value, battery_value, workload_value, score):
    recommendations = []

    if battery_value < 25:
        recommendations.append("Prize takılana kadar arka plan uygulamalarını azalt.")
    if cpu_value > 85:
        recommendations.append("Soğutma için fan çıkışlarını kontrol et ve sistemi yüksek performansta zorlamaktan kaçın.")
    if ram_value > 80:
        recommendations.append("Gereksiz sekmeleri ve arka plan uygulamalarını kapat.")
    if workload_value > 75 and battery_value > 60 and cpu_value < 75:
        recommendations.append("Ağır iş yükü için performans modu uygun.")
    if score > 75:
        recommendations.append("Maksimum performans yüksek enerji tüketimi oluşturabilir.")
    if not recommendations:
        recommendations.append("Mevcut değerler normal aralıkta; sistem dengeli şekilde kullanılabilir.")

    return recommendations


def get_membership_degrees(cpu_value, ram_value, battery_value, workload_value):
    return {
        "cpu_low": fuzz.interp_membership(cpu_temp.universe, cpu_temp["low"].mf, cpu_value),
        "cpu_medium": fuzz.interp_membership(cpu_temp.universe, cpu_temp["medium"].mf, cpu_value),
        "cpu_high": fuzz.interp_membership(cpu_temp.universe, cpu_temp["high"].mf, cpu_value),
        "ram_low": fuzz.interp_membership(ram_usage.universe, ram_usage["low"].mf, ram_value),
        "ram_medium": fuzz.interp_membership(ram_usage.universe, ram_usage["medium"].mf, ram_value),
        "ram_high": fuzz.interp_membership(ram_usage.universe, ram_usage["high"].mf, ram_value),
        "battery_critical": fuzz.interp_membership(battery.universe, battery["critical"].mf, battery_value),
        "battery_normal": fuzz.interp_membership(battery.universe, battery["normal"].mf, battery_value),
        "battery_high": fuzz.interp_membership(battery.universe, battery["high"].mf, battery_value),
        "workload_light": fuzz.interp_membership(workload.universe, workload["light"].mf, workload_value),
        "workload_normal": fuzz.interp_membership(workload.universe, workload["normal"].mf, workload_value),
        "workload_heavy": fuzz.interp_membership(workload.universe, workload["heavy"].mf, workload_value),
    }


def get_rule_activations(cpu_value, ram_value, battery_value, workload_value):
    d = get_membership_degrees(cpu_value, ram_value, battery_value, workload_value)

    activation_values = [
        d["battery_critical"],
        d["cpu_high"],
        min(d["cpu_high"], d["ram_high"]),
        min(d["cpu_low"], d["battery_high"], d["workload_heavy"]),
        min(d["cpu_low"], d["ram_high"], d["battery_high"]),
        min(d["cpu_medium"], d["ram_medium"]),
        min(d["cpu_medium"], d["battery_high"], d["workload_heavy"]),
        min(d["ram_high"], d["battery_normal"], d["workload_heavy"]),
        min(d["workload_light"], max(d["battery_normal"], d["battery_high"])),
        min(d["cpu_low"], d["battery_critical"]),
        min(d["cpu_medium"], d["battery_critical"]),
        min(d["cpu_high"], d["battery_critical"]),
        min(d["cpu_low"], d["workload_normal"]),
        min(d["cpu_medium"], d["ram_high"], d["workload_heavy"]),
        min(d["cpu_low"], d["ram_low"], d["workload_light"]),
        min(d["cpu_high"], d["ram_low"], d["workload_light"]),
        min(d["battery_high"], d["cpu_low"], d["ram_low"]),
        min(d["battery_high"], d["cpu_low"], d["workload_heavy"]),
        min(d["battery_normal"], d["workload_normal"]),
        min(d["battery_high"], d["workload_normal"]),
    ]

    activations = []
    for description, activation in zip(RULE_DESCRIPTIONS, activation_values):
        code, condition, output = description
        activations.append(
            {
                "Kural": code,
                "Kosul": condition,
                "Sonuc": output,
                "Aktivasyon": round(float(activation), 3),
            }
        )

    return sorted(activations, key=lambda item: item["Aktivasyon"], reverse=True)


def evaluate_performance(cpu_value, ram_value, battery_value, workload_value):
    sim = ctrl.ControlSystemSimulation(performance_ctrl)
    sim.input["cpu_temp"] = cpu_value
    sim.input["ram_usage"] = ram_value
    sim.input["battery"] = battery_value
    sim.input["workload"] = workload_value
    sim.compute()

    score = float(sim.output["performance"])
    return {
        "score": score,
        "mode": get_mode(score),
        "fan_level": get_fan_level(cpu_value, score),
        "battery_usage": estimate_battery_usage(score, workload_value),
        "explanations": get_active_explanations(
            cpu_value, ram_value, battery_value, workload_value, score
        ),
        "recommendations": get_recommendations(
            cpu_value, ram_value, battery_value, workload_value, score
        ),
        "rule_activations": get_rule_activations(cpu_value, ram_value, battery_value, workload_value),
    }


if __name__ == "__main__":
    result = evaluate_performance(65, 70, 55, 65)
    print("Performans Skoru:", round(result["score"], 2))
    print("Onerilen Mod:", result["mode"])
