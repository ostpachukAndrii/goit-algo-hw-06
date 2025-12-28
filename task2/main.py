import networkx as nx
from collections import deque

G = nx.Graph()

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

# Представлення графа у вигляді словника суміжності для алгоритмів з конспекту
graph = {}
for node in G.nodes():
    graph[node] = list(G.neighbors(node))

print("=" * 80)
print("ПОРІВНЯННЯ АЛГОРИТМІВ DFS ТА BFS НА ГРАФІ КИЇВСЬКОГО МЕТРО")
print("=" * 80)


# ===================================================================
# РЕАЛІЗАЦІЯ АЛГОРИТМУ DFS З КОНСПЕКТУ
# ===================================================================


def dfs_recursive(graph, vertex, visited=None):
    """
    Рекурсивна реалізація DFS з конспекту
    """
    if visited is None:
        visited = set()
    visited.add(vertex)
    print(vertex, end=" ")
    for neighbor in graph[vertex]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)
    return visited


def dfs_iterative(graph, start_vertex):
    """
    Ітеративна реалізація DFS з конспекту
    """
    visited = set()
    stack = [start_vertex]

    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            print(vertex, end=" ")
            visited.add(vertex)
            stack.extend(reversed(graph[vertex]))

    return visited


# Модифікована версія DFS для пошуку шляху
def dfs_path_recursive(graph, start, goal, visited=None, path=None):
    """
    Модифікація рекурсивного DFS для знаходження шляху
    """
    if visited is None:
        visited = set()
    if path is None:
        path = []

    visited.add(start)
    path = path + [start]

    if start == goal:
        return path

    for neighbor in graph[start]:
        if neighbor not in visited:
            new_path = dfs_path_recursive(graph, neighbor, goal, visited, path)
            if new_path:
                return new_path

    return None


# ===================================================================
# РЕАЛІЗАЦІЯ АЛГОРИТМУ BFS З КОНСПЕКТУ
# ===================================================================


def bfs_iterative(graph, start):
    """
    Ітеративна реалізація BFS з конспекту
    """
    visited = set()
    queue = deque([start])

    while queue:
        vertex = queue.popleft()
        if vertex not in visited:
            print(vertex, end=" ")
            visited.add(vertex)
            queue.extend(set(graph[vertex]) - visited)

    return visited


def bfs_recursive(graph, queue, visited=None):
    """
    Рекурсивна реалізація BFS з конспекту
    """
    if visited is None:
        visited = set()
    if not queue:
        return visited

    vertex = queue.popleft()
    if vertex not in visited:
        print(vertex, end=" ")
        visited.add(vertex)
        queue.extend(set(graph[vertex]) - visited)

    bfs_recursive(graph, queue, visited)
    return visited


# Модифікована версія BFS для пошуку шляху
def bfs_path(graph, start, goal):
    """
    Модифікація ітеративного BFS для знаходження шляху
    """
    visited = set()
    queue = deque([[start]])

    if start == goal:
        return [start]

    while queue:
        path = queue.popleft()
        vertex = path[-1]

        if vertex not in visited:
            neighbors = graph[vertex]

            for neighbor in neighbors:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

                if neighbor == goal:
                    return new_path

            visited.add(vertex)

    return None


# ===================================================================
# ТЕСТУВАННЯ АЛГОРИТМІВ
# ===================================================================

print("\n1. ДЕМОНСТРАЦІЯ РОБОТИ DFS (обхід графа):")
print("-" * 80)
print("DFS рекурсивний (починаючи з 'Академмістечко'):")
dfs_recursive(graph, "Академмістечко")

print("\n\nDFS ітеративний (починаючи з 'Академмістечко'):")
dfs_iterative(graph, "Академмістечко")

print("\n\n2. ДЕМОНСТРАЦІЯ РОБОТИ BFS (обхід графа):")
print("-" * 80)
print("BFS ітеративний (починаючи з 'Академмістечко'):")
bfs_iterative(graph, "Академмістечко")

print("\n\nBFS рекурсивний (починаючи з 'Академмістечко'):")
bfs_recursive(graph, deque(["Академмістечко"]))

print("\n\n" + "=" * 80)
print("ПОРІВНЯННЯ ШЛЯХІВ МІЖ СТАНЦІЯМИ")
print("=" * 80)

# Тестові маршрути
test_routes = [
    ("Академмістечко", "Теремки"),
    ("Сирець", "Лісова"),
    ("Героїв Дніпра", "Червоний хутір"),
    ("Житомирська", "Палац спорту"),
]

for start, goal in test_routes:
    print(f"\n{'=' * 80}")
    print(f"МАРШРУТ: {start} → {goal}")
    print(f"{'=' * 80}")

    # DFS шлях
    dfs_result = dfs_path_recursive(graph, start, goal)
    print("\nDFS (Пошук у глибину):")
    if dfs_result:
        print(f"Довжина шляху: {len(dfs_result) - 1} станцій")
        print(f"Шлях: {' → '.join(dfs_result)}")
    else:
        print("Шлях не знайдено")

    # BFS шлях
    bfs_result = bfs_path(graph, start, goal)
    print("\nBFS (Пошук у ширину):")
    if bfs_result:
        print(f"Довжина шляху: {len(bfs_result) - 1} станцій")
        print(f"Шлях: {' → '.join(bfs_result)}")
    else:
        print("Шлях не знайдено")

    # Порівняння з NetworkX
    nx_shortest = nx.shortest_path(G, start, goal)
    print("\nNetworkX shortest_path (для перевірки):")
    print(f"Довжина шляху: {len(nx_shortest) - 1} станцій")
    print(f"Шлях: {' → '.join(nx_shortest)}")

    # Аналіз
    print("\nПОРІВНЯННЯ:")
    if dfs_result and bfs_result:
        print(f"  DFS знайшов шлях довжиною: {len(dfs_result) - 1} станцій")
        print(f"  BFS знайшов шлях довжиною: {len(bfs_result) - 1} станцій")
        print(f"  Оптимальна довжина (NetworkX): {len(nx_shortest) - 1} станцій")
