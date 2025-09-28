items = {
    "вареники": {"cost": 50, "calories": 300},
    "борщ": {"cost": 40, "calories": 250},
    "сало": {"cost": 20, "calories": 450},      
    "кaмпот": {"cost": 10, "calories": 10},
    "хліб": {"cost": 50, "calories": 70}, 
    "телятина орлофф із трюфельними вершками": {"cost": 10, "calories": 250}
}


def greedy_algorithm(items, budget):
    # сортуємо за калорії/ціна у спадаючому порядку
    sorted_items = sorted(items.items(), key=lambda kv: kv[1]['calories']/kv[1]['cost'], reverse=True)
    chosen = []
    remaining = budget
    for name, info in sorted_items:
        if info['cost'] <= remaining:
            chosen.append(name)     
            remaining -= info['cost']
    return chosen


def dynamic_programming(items, budget):          
    names = list(items.keys()) 
    n = len(names)
    dp = [[0]*(budget+1) for _ in range(n+1)]

    for i in range(1, n+1):         
        name = names[i-1]
        cost = items[name]['cost']
        cal = items[name]['calories']
        for b in range(budget+1): 
            dp[i][b] = dp[i-1][b]  
            if cost <= b:
                dp[i][b] = max(dp[i][b], dp[i-1][b-cost] + cal)  


    chosen = []
    b = budget
    for i in range(n, 0, -1):                 
            chosen.append(names[i-1])
            b -= items[names[i-1]]['cost']

    return dp[n][budget], chosen[::-1]  

if __name__ == "__main__":
    budget = 100
    print("Жадібний вибір (калорії/ціна) для бюджету", budget, ":", greedy_algorithm(items, budget))
    val, picks = dynamic_programming(items, budget)
    print("Оптимальні калорії:", val, "з предметами:", picks)

