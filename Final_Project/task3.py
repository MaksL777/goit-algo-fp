import heapq
from typing import Dict, Tuple, List

# Алгоритм Дейкстри
def dejkstra(graf: Dict[int, List[Tuple[int,int]]], start: int) -> Tuple[Dict[int,int], Dict[int,int]]:
    # Відстані від стартового вузла
    vidstani = {v: float('inf') for v in graf}
    # Попередній вузол на шляху
    poperedni = {v: None for v in graf}
    vidstani[start] = 0

    cherg = [(0, start)]
    while cherg:
        d, u = heapq.heappop(cherg)
        if d > vidstani[u]:
            continue
        for v, w in graf[u]:
            nd = d + w
            if nd < vidstani[v]:
                vidstani[v] = nd
                poperedni[v] = u
                heapq.heappush(cherg, (nd, v))
    return vidstani, poperedni

# Приклад графа
def stvoriti_pryklad_grafu():
    return {
        0: [(1,4),(2,1)],
        1: [(0,4),(2,2),(3,5)],
        2: [(0,1),(1,2),(3,8),(4,10)],
        3: [(1,5),(2,8),(4,2),(5,6)],
        4: [(2,10),(3,2),(5,3)],
        5: [(3,6),(4,3)]
    }

# Відновлення шляху
def vidnovyty_shlyah(poperedni, target):
    shlyah = []
    cur = target
    while cur is not None:
        shlyah.append(cur)
        cur = poperedni[cur]
    return shlyah[::-1]

# Демонстрація
if __name__ == "__main__":
    graf = stvoriti_pryklad_grafu()
    vidstani, poperedni = dejkstra(graf, 0)
    print("Відстані від вузла 0:", vidstani)
    for v in graf:
        print(f"Шлях до {v}:", vidnovyty_shlyah(poperedni, v))
