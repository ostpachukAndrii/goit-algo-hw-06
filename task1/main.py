import networkx as nx
import matplotlib.pyplot as plt

# Створення неорієнтованого графа для метро
G = nx.Graph()

print("=" * 60)
print("АНАЛІЗ ТРАНСПОРТНОЇ МЕРЕЖІ КИЇВСЬКОГО МЕТРОПОЛІТЕНУ")
print("=" * 60)

# Додавання станцій червоної лінії (М1)
red_line = [
    "Академмістечко",
    "Житомирська",
    "Святошин",
    "Нивки",
    "Берестейська",
    "Шулявська",
    "Політехнічний інститут",
    "Вокзальна",
    "Університет",
    "Театральна",
    "Хрещатик",
    "Арсенальна",
    "Дніпро",
    "Гідропарк",
    "Лівобережна",
    "Дарниця",
    "Чернігівська",
    "Лісова",
]

# Додавання ребер для червоної лінії
for i in range(len(red_line) - 1):
    G.add_edge(red_line[i], red_line[i + 1], line="red", weight=2)

# Додавання станцій синьої лінії (М2)
blue_line = [
    "Героїв Дніпра",
    "Мінська",
    "Оболонь",
    "Петрівка",
    "Тараса Шевченка",
    "Контрактова площа",
    "Поштова площа",
    "Майдан Незалежності",
    "Площа Льва Толстого",
    "Олімпійська",
    'Палац "Україна"',
    "Либідська",
    "Деміївська",
    "Голосіївська",
    "Васильківська",
    "Виставковий центр",
    "Іподром",
    "Теремки",
]

for i in range(len(blue_line) - 1):
    G.add_edge(blue_line[i], blue_line[i + 1], line="blue", weight=2)

# Додавання станцій зеленої лінії (М3)
green_line = [
    "Сирець",
    "Дорогожичі",
    "Лук'янівська",
    "Золоті ворота",
    "Палац спорту",
    "Кловська",
    "Печерська",
    "Дружби народів",
    "Видубичі",
    "Славутич",
    "Осокорки",
    "Позняки",
    "Харківська",
    "Вирлиця",
    "Бориспільська",
    "Червоний хутір",
]

for i in range(len(green_line) - 1):
    G.add_edge(green_line[i], green_line[i + 1], line="green", weight=2)

# Додавання пересадочних станцій
G.add_edge("Театральна", "Золоті ворота", line="transfer", weight=1)
G.add_edge("Хрещатик", "Майдан Незалежності", line="transfer", weight=1)
G.add_edge("Площа Льва Толстого", "Палац спорту", line="transfer", weight=1)

# ===============================================
# АНАЛІЗ ОСНОВНИХ ХАРАКТЕРИСТИК ГРАФА
# ===============================================

print("\nОСНОВНІ ХАРАКТЕРИСТИКИ ГРАФА:")
print("-" * 60)
print(f"Кількість вершин (станцій): {G.number_of_nodes()}")
print(f"Кількість ребер (з'єднань): {G.number_of_edges()}")
print(f"Граф є зв'язним: {nx.is_connected(G)}")

# Аналіз ступенів вершин
degrees = dict(G.degree())
degrees_values = list(degrees.values())

print(f"\nСТАТИСТИКА СТУПЕНІВ ВЕРШИН:")
print("-" * 60)
print(f"Середній ступінь: {sum(degrees_values) / len(degrees_values):.2f}")
print(f"Максимальний ступінь: {max(degrees_values)}")
print(f"Мінімальний ступінь: {min(degrees_values)}")

# Розподіл ступенів
degree_distribution = {}
for degree in degrees_values:
    degree_distribution[degree] = degree_distribution.get(degree, 0) + 1

print(f"\nРОЗПОДІЛ СТУПЕНІВ:")
print("-" * 60)
for degree in sorted(degree_distribution.keys()):
    count = degree_distribution[degree]
    print(f"Ступінь {degree}: {count:2d} станцій")

# Знаходження пересадочних вузлів (станції з найбільшим ступенем)
transfer_stations = sorted(degrees.items(), key=lambda x: x[1], reverse=True)[:10]
print(f"\nТОП-10 СТАНЦІЙ ЗА СТУПЕНЕМ (найважливіші вузли):")
print("-" * 60)
for i, (station, degree) in enumerate(transfer_stations, 1):
    print(f"{i:2d}. {station:30s} | Ступінь: {degree}")

# Кінцеві станції (ступінь = 1)
end_stations = [station for station, degree in degrees.items() if degree == 1]
print(f"\nКІНЦЕВІ СТАНЦІЇ (ступінь = 1): {len(end_stations)}")
print("-" * 60)
for station in sorted(end_stations):
    print(f"  • {station}")

# Пересадочні станції (ступінь > 2)
transfer_nodes = [station for station, degree in degrees.items() if degree > 2]
print(f"\nПЕРЕСАДОЧНІ СТАНЦІЇ (ступінь > 2): {len(transfer_nodes)}")
print("-" * 60)
for station in sorted(transfer_nodes):
    print(f"  • {station} (ступінь: {degrees[station]})")

# Статистика по лініях
print(f"\nСТАТИСТИКА ПО ЛІНІЯХ:")
print("-" * 60)
print(f"Червона лінія (М1):  {len(red_line)} станцій")
print(f"Синя лінія (М2):     {len(blue_line)} станцій")
print(f"Зелена лінія (М3):   {len(green_line)} станцій")
print(f"Пересадочних вузлів: {len(transfer_nodes)}")

# Діаметр графа (найбільша найкоротша відстань між двома вершинами)
diameter = nx.diameter(G)
print(f"\nДІАМЕТР ГРАФА: {diameter}")
print("   (максимальна найкоротша відстань між двома станціями)")

# Середня довжина шляху
avg_path_length = nx.average_shortest_path_length(G)
print(f"\nСЕРЕДНЯ ДОВЖИНА ШЛЯХУ: {avg_path_length:.2f}")
print("   (середня кількість станцій між двома випадковими станціями)")

# Приклад найкоротшого шляху
print(f"\nПРИКЛАД: Найкоротший шлях від 'Академмістечко' до 'Теремки':")
print("-" * 60)
path = nx.shortest_path(G, "Академмістечко", "Теремки")
print(f"Довжина шляху: {len(path) - 1} станцій")
print("Маршрут:")
for i, station in enumerate(path, 1):
    arrow = " → " if i < len(path) else ""
    print(f"  {i}. {station}{arrow}", end="")
print("\n")

# ===============================================
# ВІЗУАЛІЗАЦІЯ ГРАФА
# ===============================================

print("=" * 60)
print("СТВОРЕННЯ ВІЗУАЛІЗАЦІЇ...")
print("=" * 60)

# Створення фігури з двома графіками (перший займає 80%, другий 20%)
fig = plt.figure(figsize=(40, 20))
gs = fig.add_gridspec(1, 2, width_ratios=[4, 1])
ax1 = fig.add_subplot(gs[0])
ax2 = fig.add_subplot(gs[1])

# Перший графік - повна мережа
ax1.set_title(
    "Транспортна мережа Київського метрополітену",
    fontsize=14,
    fontweight="bold",
)

# Варіант 1: Spring layout з оптимальними параметрами
pos = nx.spring_layout(G, k=1.5, iterations=200, seed=42)

# Розділення ребер по кольорам ліній
red_edges = [(u, v) for u, v, d in G.edges(data=True) if d["line"] == "red"]
blue_edges = [(u, v) for u, v, d in G.edges(data=True) if d["line"] == "blue"]
green_edges = [(u, v) for u, v, d in G.edges(data=True) if d["line"] == "green"]
transfer_edges = [(u, v) for u, v, d in G.edges(data=True) if d["line"] == "transfer"]

# Малювання ребер різними кольорами
nx.draw_networkx_edges(
    G, pos, red_edges, edge_color="#EF4444", width=3, ax=ax1, alpha=0.8
)
nx.draw_networkx_edges(
    G, pos, blue_edges, edge_color="#3B82F6", width=3, ax=ax1, alpha=0.8
)
nx.draw_networkx_edges(
    G, pos, green_edges, edge_color="#10B981", width=3, ax=ax1, alpha=0.8
)
nx.draw_networkx_edges(
    G,
    pos,
    transfer_edges,
    edge_color="#F59E0B",
    width=4,
    style="dashed",
    ax=ax1,
    alpha=0.9,
)

# Розфарбування вершин залежно від ступеня
node_colors = []
for node in G.nodes():
    degree = degrees[node]
    if degree == 1:
        node_colors.append("#9CA3AF")  # Сірий для кінцевих
    elif degree == 2:
        node_colors.append("#60A5FA")  # Блакитний для звичайних
    else:
        node_colors.append("#F59E0B")  # Помаранчевий для пересадочних

# Малювання вершин
nx.draw_networkx_nodes(
    G,
    pos,
    node_size=400,
    node_color=node_colors,
    edgecolors="black",
    linewidths=2,
    ax=ax1,
)
nx.draw_networkx_labels(G, pos, font_size=7, font_weight="bold", ax=ax1)

# Легенда
from matplotlib.lines import Line2D

legend_elements = [
    Line2D([0], [0], color="#EF4444", lw=3, label="Червона лінія (М1)"),
    Line2D([0], [0], color="#3B82F6", lw=3, label="Синя лінія (М2)"),
    Line2D([0], [0], color="#10B981", lw=3, label="Зелена лінія (М3)"),
    Line2D([0], [0], color="#F59E0B", lw=3, linestyle="--", label="Пересадки"),
    Line2D(
        [0],
        [0],
        marker="o",
        color="w",
        markerfacecolor="#F59E0B",
        markersize=10,
        label="Пересадочна станція",
    ),
    Line2D(
        [0],
        [0],
        marker="o",
        color="w",
        markerfacecolor="#9CA3AF",
        markersize=10,
        label="Кінцева станція",
    ),
]
ax1.legend(handles=legend_elements, loc="upper left", fontsize=10)
ax1.axis("off")

# Другий графік - розподіл ступенів
ax2.set_title("Розподіл ступенів вершин", fontsize=14, fontweight="bold")
degrees_list = sorted(degree_distribution.items())
x_values = [d[0] for d in degrees_list]
y_values = [d[1] for d in degrees_list]

bars = ax2.bar(x_values, y_values, color="#3B82F6", edgecolor="black", linewidth=1.5)
ax2.set_xlabel("Ступінь вершини", fontsize=12)
ax2.set_ylabel("Кількість станцій", fontsize=12)
ax2.set_xticks(x_values)
ax2.grid(axis="y", alpha=0.3)

# Додавання значень на стовпчики
for bar in bars:
    height = bar.get_height()
    ax2.text(
        bar.get_x() + bar.get_width() / 2.0,
        height,
        f"{int(height)}",
        ha="center",
        va="bottom",
        fontweight="bold",
    )

plt.tight_layout()
plt.show()

print("\n" + "=" * 60)
print("АНАЛІЗ ЗАВЕРШЕНО!")
print("=" * 60)
