import networkx as nx

# Створення графа з вагами
G = nx.Graph()

print("=" * 80)
print("АЛГОРИТМ ДЕЙКСТРИ ДЛЯ КИЇВСЬКОГО МЕТРО")
print("=" * 80)

# Додавання станцій червоної лінії (М1) з вагами (час у хвилинах)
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

for i in range(len(red_line) - 1):
    G.add_edge(red_line[i], red_line[i + 1], weight=2)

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
    G.add_edge(blue_line[i], blue_line[i + 1], weight=2)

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
    G.add_edge(green_line[i], green_line[i + 1], weight=2)

# Додавання пересадочних станцій (більша вага - час на пересадку)
G.add_edge("Театральна", "Золоті ворота", weight=5)
G.add_edge("Хрещатик", "Майдан Незалежності", weight=5)
G.add_edge("Площа Льва Толстого", "Палац спорту", weight=5)

print(f"\nКількість станцій: {G.number_of_nodes()}")
print(f"Кількість з'єднань: {G.number_of_edges()}")
print("\nВаги ребер:")
print("  - Між станціями на одній лінії: 2 хвилини")
print("  - Пересадка між лініями: 5 хвилин")

# Конвертація графа NetworkX у словник
graph = {}
for node in G.nodes():
    graph[node] = {}
    for neighbor in G.neighbors(node):
        graph[node][neighbor] = G[node][neighbor]["weight"]


# ===================================================================
# РЕАЛІЗАЦІЯ АЛГОРИТМУ ДЕЙКСТРИ З КОНСПЕКТУ
# ===================================================================


def dijkstra(graph, start):
    """
    Алгоритм Дейкстри з конспекту
    """
    # Ініціалізація відстаней та множини невідвіданих вершин
    distances = {vertex: float("infinity") for vertex in graph}
    distances[start] = 0
    unvisited = list(graph.keys())

    while unvisited:
        # Знаходження вершини з найменшою відстанню серед невідвіданих
        current_vertex = min(unvisited, key=lambda vertex: distances[vertex])

        # Якщо поточна відстань є нескінченністю, то ми завершили роботу
        if distances[current_vertex] == float("infinity"):
            break

        for neighbor, weight in graph[current_vertex].items():
            distance = distances[current_vertex] + weight

            # Якщо нова відстань коротша, то оновлюємо найкоротший шлях
            if distance < distances[neighbor]:
                distances[neighbor] = distance

        # Видаляємо поточну вершину з множини невідвіданих
        unvisited.remove(current_vertex)

    return distances


# ===================================================================
# ТЕСТУВАННЯ АЛГОРИТМУ
# ===================================================================

print("\n" + "=" * 80)
print("ТЕСТУВАННЯ АЛГОРИТМУ ДЕЙКСТРИ")
print("=" * 80)

# Знаходження найкоротших відстаней від Академмістечка
start_station = "Академмістечко"
distances = dijkstra(graph, start_station)

print(f"\nНайкоротші відстані від '{start_station}':\n")

# Сортування за відстанню
sorted_distances = sorted(distances.items(), key=lambda x: x[1])

print("Найближчі 10 станцій:")
print("-" * 80)
for i, (station, distance) in enumerate(sorted_distances[:10], 1):
    if distance == 0:
        print(f"{i:2d}. {station:35s} - початкова станція")
    else:
        print(f"{i:2d}. {station:35s} - {distance:3.0f} хвилин")

print("\nНайвіддаленіші 10 станцій:")
print("-" * 80)
for i, (station, distance) in enumerate(sorted_distances[-10:], 1):
    print(f"{i:2d}. {station:35s} - {distance:3.0f} хвилин")

# Перевірка з NetworkX
print("\n" + "=" * 80)
print("ПЕРЕВІРКА КОРЕКТНОСТІ")
print("=" * 80)

nx_distances = nx.single_source_dijkstra_path_length(G, start_station)

print(f"\nПорівняння з NetworkX для '{start_station}':")
matches = 0
for station in distances:
    if abs(distances[station] - nx_distances[station]) < 0.01:
        matches += 1

print(f"Співпадінь: {matches}/{len(distances)}")
if matches == len(distances):
    print("Алгоритм працює КОРЕКТНО!")

print("\n" + "=" * 80)
