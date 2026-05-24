import random
from collections import Counter
import matplotlib.pyplot as plt

# Кількість симуляцій
nums = 100_000

# Список для збереження сум
sums = []

# Симуляція кидків
for _ in range(nums):
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    sums.append(total)

# Підрахунок кількості кожної суми
sum_counts = Counter(sums)

# Обчислення ймовірностей
probabilities = {}

print("Сума |  Ймовірність")
print("-------------------")

for total in range(2, 13):
    count = sum_counts[total]
    probability = count / nums
    probabilities[total] = probability

    print(f"{total:<2}   |  {probability:<2.2f}")


if __name__ == "__main__":      
    # Побудова графіка
    plt.figure(figsize=(10, 6))
    plt.bar(probabilities.keys(), probabilities.values(), 
            color='skyblue', edgecolor='black')

    plt.title("Ймовірності сум при киданні двох кубиків")
    plt.xlabel("Сума")
    plt.ylabel("Ймовірність")
    plt.xticks(range(2, 13))
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    plt.show()