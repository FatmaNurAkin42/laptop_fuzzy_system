from fuzzy_logic import SCENARIOS, evaluate_performance


def check_case(name, cpu, ram, battery, workload, expected_modes):
    result = evaluate_performance(cpu, ram, battery, workload)
    mode = result["mode"]
    score = result["score"]

    print(f"{name}: skor={score:.2f}, mod={mode}")
    assert mode in expected_modes, f"{name} için beklenen {expected_modes}, gelen {mode}"


def run_tests():
    check_case(
        "Kritik batarya güç tasarrufuna yönelmeli",
        cpu=55,
        ram=45,
        battery=15,
        workload=45,
        expected_modes=["Guc Tasarrufu"],
    )

    check_case(
        "Ağır iş yuku ve iyi batarya yüksek performans uretmeli",
        cpu=48,
        ram=82,
        battery=90,
        workload=92,
        expected_modes=["Performans", "Maksimum Performans"],
    )

    check_case(
        "Aşırı ısınma maksimum performansı sınırlanmalı",
        cpu=92,
        ram=70,
        battery=75,
        workload=85,
        expected_modes=["Dengeli", "Performans"],
    )

    check_case(
        "Hafif kullanım dengeli modda kalmalı",
        cpu=45,
        ram=30,
        battery=70,
        workload=25,
        expected_modes=["Dengeli"],
    )

    for scenario_name, values in SCENARIOS.items():
        result = evaluate_performance(
            values["cpu_temp"],
            values["ram_usage"],
            values["battery"],
            values["workload"],
        )
        assert 0 <= result["score"] <= 100, f"{scenario_name} skoru aralik dışında"
        assert result["rule_activations"], f"{scenario_name} için kural aktivasyonu üretilemedi"
        assert any(
            rule["Aktivasyon"] > 0 for rule in result["rule_activations"]
        ), f"{scenario_name} için aktif kural bulunamadi"

    print("Tüm test senaryoları başarıyla tamamlandı.")


if __name__ == "__main__":
    run_tests()
