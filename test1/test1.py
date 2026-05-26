import subprocess
import re
import statistics
import matplotlib.pyplot as plt

# Генерация карты
subprocess.run('netgenerate --grid --grid.number=5 --output-file=map.net.xml', shell=True)

p_option = [2, 1, 0.75, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.075]
trials = 5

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


results_data = {}

for p in p_option:
    print(f"Тестируем p={p}...", end=" ", flush=True)

    # Генерация файлов (делаем один раз для каждого p)
    subprocess.run(f"/Users/varvara/sumo/tools/randomTrips.py -n map.net.xml -o trips.trips.xml -e 1000 -p {p}",
                   shell=True)
    subprocess.run("duarouter -n map.net.xml --route-files trips.trips.xml -o routes.rou.xml", shell=True)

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
    results_data[total_cars] = avg_time
    print(f"Машин: Inserted {inserted_cars}, Running {running_cars} Waiting {waiting_cars}, Всего {total_cars}, Среднее время: {avg_time:.3f}s")


plt.plot(list(results_data.keys()),
         [round(t, 3) for t in results_data.values()],
         marker='o',
         linestyle='-',
         color='blue',
         label='Время симуляции')
plt.xlabel('Количество машин')
plt.ylabel('Время (с)')
plt.title('Смешанный сценарий')
plt.grid(True)
plt.legend()
plt.show()