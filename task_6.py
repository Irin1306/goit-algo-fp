items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}
 

# Жадібний алгоритм 
def greedy_algorithm(items, budget):
    sorted_items = sorted(items.items(), 
                          key=lambda x: x[1]["calories"] / x[1]["cost"], 
                          reverse=True)  

    total_cost = 0
    total_cal = 0
    chosen_items = []

    for name, data in sorted_items:
        if total_cost + data["cost"] <= budget:
            chosen_items.append(name)
            total_cost += data["cost"]
            total_cal += data["calories"]

    return chosen_items, total_cal, total_cost


# Алгоритм динамічного програмування 
def dynamic_programming(items, budget):
    item_names = list(items.keys())
    n = len(item_names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    # Заповнення таблиці
    for i in range(1, n + 1):
        name = item_names[i - 1]
        cost = items[name]["cost"]
        calories = items[name]["calories"]

        for b in range(budget + 1):
            if cost <= b:
                dp[i][b] = max(
                    dp[i - 1][b],
                    dp[i - 1][b - cost] + calories
                )
            else:
                dp[i][b] = dp[i - 1][b]

    # Відновлення вибраних елементів
    chosen_items = []
    temp_budget = budget 

    for i in range(n, 0, -1):
        if dp[i][temp_budget] != dp[i - 1][temp_budget]:
            item_name = item_names[i - 1]
            chosen_items.append(item_name)
            temp_budget -= items[item_name]["cost"]

    chosen_items.reverse()

    total_cost = budget - temp_budget
    total_calories = dp[n][budget]

    return chosen_items, total_calories, total_cost    


if __name__ == "__main__":   
    # Тестування  
    budget = 100

    chosen_items, total_calories, total_cost = greedy_algorithm(items, budget)
    print("Жадібний алгоритм:")
    print(f"Вибрані страви: {chosen_items}")
    print(f"Загальна калорійність: {total_calories}") 
    print(f"Загальна вартість: {total_cost}\n")
 
    chosen_items_dp, total_calories_dp, total_cost_dp = dynamic_programming(items, budget) 
    print(f"Динамічне програмування:") 
    print(f"Вибрані страви: {chosen_items_dp}")
    print(f"Загальна калорійність: {total_calories_dp}")
    print(f"Загальна вартість: {total_cost_dp}\n")
 