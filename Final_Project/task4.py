import uuid
import networkx as nx
import matplotlib.pyplot as plt
from typing import List

class Vuzol:
    def __init__(self, znach, kolir="skyblue"):
        self.liviy = None
        self.praviy = None
        self.znach = znach
        self.kolir = kolir
        self.id = str(uuid.uuid4())

def masaiv_u_kuchu(masaiv: List[int]) -> Vuzol:
    vuzly = [Vuzol(v) for v in masaiv]
    n = len(vuzly)
    for i in range(n):
        if 2*i+1 < n: vuzly[i].liviy = vuzly[2*i+1]
        if 2*i+2 < n: vuzly[i].praviy = vuzly[2*i+2]
    return vuzly[0] if vuzly else None

def dodaty_rebra(graf, vuzol, pos, x=0, y=0, rivniv=1):
    if not vuzol: return graf
    graf.add_node(vuzol.id, label=vuzol.znach, color=vuzol.kolir)
    if vuzol.liviy:
        graf.add_edge(vuzol.id, vuzol.liviy.id)
        l = x - 1 / 2 ** rivniv
        pos[vuzol.liviy.id] = (l, y-1)
        dodaty_rebra(graf, vuzol.liviy, pos, x=l, y=y-1, rivniv=rivniv+1)
    if vuzol.praviy:
        graf.add_edge(vuzol.id, vuzol.praviy.id)
        r = x + 1 / 2 ** rivniv
        pos[vuzol.praviy.id] = (r, y-1)
        dodaty_rebra(graf, vuzol.praviy, pos, x=r, y=y-1, rivniv=rivniv+1)
    return graf

def vizualizuvaty_kuchu(masaiv: List[int]):
    korin = masaiv_u_kuchu(masaiv)
    if not korin:
        print("Порожня куча")
        return
    graf = nx.DiGraph()
    pos = {korin.id:(0,0)}
    graf = dodaty_rebra(graf, korin, pos)
    koliry = [n[1]['color'] for n in graf.nodes(data=True)]
    znachky = {n[0]: n[1]['label'] for n in graf.nodes(data=True)}
    plt.figure(figsize=(10,6))
    nx.draw(graf, pos=pos, labels=znachky, node_size=1200, node_color=koliry, arrows=False)
    plt.show()

if __name__ == "__main__":
    masaiv = [1,3,6,5,9,8,15,12,20]
    vizualizuvaty_kuchu(masaiv)


