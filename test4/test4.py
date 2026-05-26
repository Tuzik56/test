import subprocess
import re
import statistics
import matplotlib.pyplot as plt


# Шаблон routes файла
ROUTES_TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>

<routes>

    <vType
        id="car"
        accel="2.6"
        decel="4.5"
        sigma="0.5"
        length="5"
        minGap="2.5"
        maxSpeed="0.000001"/>

    <route
        id="r0"
        edges="E0"/>

    <flow
        id="traffic"
        type="car"
        route="r0"
        begin="0"
        end="5000"
        vehsPerHour="{vph}"/>

</routes>
"""


def run_simulation():
    command = 'sumo -c simulation.sumocfg --duration-log.statistics'
    result = subprocess.run(command, shell=True, capture_output=True, text=True)

    return result.stdout


def extract_data(output):
    # Достаем Duration (чистое время работы симулятора)
    duration_match = re.search(r"Duration:\s+(\d+\.\d+)s", output)
    duration = float(duration_match.group(1)) if duration_match else 0.0

    # Достаем Inserted
    inserted_match = re.search(r"Inserted:\s+(\d+)", output)
    inserted = int(inserted_match.group(1)) if inserted_match else 0

    # Достаем Running
    running_match = re.search(r"Running:\s+(\d+)", output)
    running = int(running_match.group(1)) if running_match else 0

    # Достаем Waiting
    waiting_match = re.search(r"Waiting:\s+(\d+)", output)
    waiting = int(waiting_match.group(1)) if waiting_match else 0

    return inserted, running, waiting, duration


def test (flows, trials):
    results = {}

    for vph in flows:
        print(f"\n=== Тестируем vehsPerHour {vph} ===", end=" ", flush=True)

        # Генерируем routes файл
        with open("routes.rou.xml", "w") as f:
            f.write(ROUTES_TEMPLATE.format(vph=vph))

        times = []
        inserted_cars = 0
        running_cars = 0
        waiting_cars = 0

        for _ in range(trials):
            output = run_simulation()
            inserted_cars, running_cars, waiting_cars, duration = extract_data(output)
            times.append(duration)

        total_cars = inserted_cars + waiting_cars

        avg_time = statistics.mean(times)
        results[total_cars] = avg_time
        print(
            f"\nГотово. Машин: Inserted {inserted_cars}, Running {running_cars} Waiting {waiting_cars}, Всего {total_cars}, Среднее время: {avg_time:.3f}s")

    return results


flows2 = [100, 1000, 2000, 3000, 4000, 5000, 6000, 7000]
results2 = test(flows2, 1)
x2, y2 = list(results2.keys()), [round(t, 3) for t in results2.values()]

plt.plot(x2, y2, marker='o', color='green', label='Время симуляции')
plt.title("Полная блокировка транспортной сети")
plt.xlabel('Количество машин'); plt.ylabel('Время (с)'); plt.grid(True); plt.legend()

plt.grid(True)
plt.show()
