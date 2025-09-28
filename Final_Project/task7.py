import random
import matplotlib.pyplot as plt
from collections import Counter


def simulyuvaty(n_sprob: int = 100000):
    schetchyk = Counter()
    for _ in range(n_sprob):
        s = random.randint(1,6) + random.randint(1,6)
        schetchyk[s] += 1
    pravdopodobnist = {s: schetchyk[s]/n_sprob for s in range(2,13)}
    return pravdopodobnist

def teoretichni():
    k = {2:1,3:2,4:3,5:4,6:5,7:6,8:5,9:4,10:3,11:2,12:1}
    tot = 36
    return {s: k[s]/tot for s in range(2,13)}

if __name__ == "__main__":
    n_sprob = 100000
    sim = simulyuvaty(n_sprob)
    theo = teoretichni()

    print(f"Імітовані ймовірності (спроб={n_sprob}):")
    for s in range(2,13):
        print(f"{s}: сим={sim[s]*100:.2f}%   теорія={theo[s]*100:.2f}%")


    sums = list(range(2,13))
    sim_vals = [sim[s] for s in sums]
    theo_vals = [theo[s] for s in sums]

    plt.figure(figsize=(8,5))
    plt.plot(sums, sim_vals, marker='o', label='Монтекарло')
    plt.plot(sums, theo_vals, marker='x', label='Теоретично')
    plt.xlabel("Сума кубиків")
    plt.ylabel("Ймовірність")
    plt.title("Ймовірності сум двох кубиків")
    plt.legend()
    plt.grid(True)
    plt.show()
