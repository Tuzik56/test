import matplotlib.pyplot as plt

x1 = [139, 1389, 2778, 4167, 5556, 6945, 8334, 9728]
y1 = [0.01, 0.07, 0.15, 0.42, 0.93, 1.62, 2.45, 3.55]

x2 = [56, 556, 1112, 1667]
y2 = [0.25, 2.66, 5.45, 8.22]

x3 = [139, 1389, 2778, 4167, 5556, 6945, 8334, 9728]
y3 = [0.13, 1.11, 2.23, 3.36, 4.4, 5.55, 6.81, 8.25]

plt.plot(x1, y1, marker='o', color='blue', label='свободное движение')
plt.plot(x2, y2, marker='o', color='red', label='затор')
plt.plot(x3, y3, marker='o', color='green', label='полная блокировка')

plt.title("Сопоставление режимов транспортной сети")
plt.xlabel('Количество машин')
plt.ylabel('Время (с)')
plt.grid(True)
plt.legend()

plt.show()