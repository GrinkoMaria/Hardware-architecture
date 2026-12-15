import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Алексей\OneDrive\Рабочий стол\Архитектура аппаратных средств\Practice\Practice_03\telemetry.csv", encoding="utf-8")
print("Всего строк:", len(df))

good = df[df["sensor_ok"] == 1].copy()
bad  = df[df["sensor_ok"] == 0]
print("Достоверных:", len(good), "| Недостоверных:", len(bad))

print("\nСтатистики:")
print(good[["raw", "voltage"]].describe())

print("\nСрабатываний alarm:", int(good["alarm"].sum()))
print("Доля alarm: {:.1%}".format(good["alarm"].mean()))

first = good.head(20)
print("\nРазброс raw (первые 20): min={}, max={}, std={:.2f}".format(
    first["raw"].min(), first["raw"].max(), first["raw"].std()))

t = good["time_ms"] / 1000.0
plt.figure(figsize=(10, 4))
plt.plot(t, good["voltage"], label="voltage")
plt.axhline(3.0, color="red", linestyle="--", label="порог 3.0 В")
plt.xlabel("Время, с")
plt.ylabel("Напряжение, В")
plt.title("Телеметрия с аналогового входа A0")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("telemetry_plot.png", dpi=150)
plt.show()