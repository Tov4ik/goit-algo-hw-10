import time

def time_test(func, amount, iterations=100):
    start = time.time()
    result = None
    for _ in range(iterations):
        result = func(amount)
    end = time.time()
    avg_time = (end - start) / iterations
    return avg_time, result

amount = 15327

# Жадібний алгоритм
def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]  # Номінали
    result = {}
    remaining = amount
    for coin in coins:
        count = remaining // coin
        if count > 0:
            result[coin] = count
            remaining -= coin * count
    return result

# Динамічне програмування
def find_min_coins(amount):
    coins = [1, 2, 5, 10, 25, 50]  # Номінали
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0  # Для 0 - 0 монет
    for coin in coins:
        for j in range(coin, amount + 1):
            dp[j] = min(dp[j], dp[j - coin] + 1)
    
    result = {}
    current = amount
    while current > 0:
        for coin in coins:
            if current >= coin and dp[current] == dp[current - coin] + 1:
                if coin in result:
                    result[coin] += 1
                else:
                    result[coin] = 1
                current -= coin
                break
    return result  # словник

# Тестування
greedy_time, greedy_result = time_test(find_coins_greedy, amount)
dp_time, dp_result = time_test(find_min_coins, amount)

print(f"Жадібний алгоритм: {greedy_time:.8f} сек/виклик")
print(f"Кількість монет по номіналах (жадібний): {greedy_result}")

print("===================================================================")

print(f"Динамічне програмування: {dp_time:.8f} сек/виклик")
print(f"Кількість монет по номіналах (динамічне програмування): {dp_result}")
