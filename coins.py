from collections import defaultdict


def find_coins_greedy(amount: int, denominations: list[int]) -> dict[int, int]:
    """
    Greedy algorithm for making change.
    At each step, use as many of the largest available coin as possible.
    Returns a dictionary {denomination: count}.
    """
    if amount < 0:
        raise ValueError("Amount must be non-negative")

    change = {}
    remaining_amount = amount

    for coin in denominations:
        if remaining_amount == 0:
            break
        coin_count, remaining_amount = divmod(remaining_amount, coin)
        if coin_count:
            change[coin] = coin_count

    return change


def find_min_coins(amount: int, denominations: list[int]) -> dict[int, int]:
    """
    Dynamic Programming algorithm to find the minimum number of coins.
    min_coins_needed[value] = minimum number of coins to make 'value'
    last_coin_used[value]   = coin denomination used last in the optimal solution
    """
    if amount < 0:
        raise ValueError("Amount must be non-negative")
    if amount == 0:
        return {}

    impossible_value = amount + 1

    min_coins_needed = [0] + [impossible_value] * amount
    last_coin_used = [-1] * (amount + 1)

    for value in range(1, amount + 1):
        best_count = impossible_value
        chosen_coin = -1
        for coin in denominations:
            if coin <= value and min_coins_needed[value - coin] + 1 < best_count:
                best_count = min_coins_needed[value - coin] + 1
                chosen_coin = coin
        min_coins_needed[value] = best_count
        last_coin_used[value] = chosen_coin

    if min_coins_needed[amount] == impossible_value:
        return {}

    change = defaultdict(int)
    current_value = amount
    while current_value > 0:
        coin = last_coin_used[current_value]
        change[coin] += 1
        current_value -= coin

    return dict(change)


if __name__ == "__main__":
    denominations_ = [50, 25, 10, 5, 2, 1]
    print("Greedy 113:", find_coins_greedy(113, denominations_))
    print("DP 113:    ", find_min_coins(113, denominations_))
