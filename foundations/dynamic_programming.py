# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Dynamic programming — coin change and maximum subarray sum.

Classical DP problems demonstrating optimal substructure and overlapping
subproblems.
"""


# --------------------------------------------------------------------------- #
#  Minimum Coin Change (bottom-up DP)
# --------------------------------------------------------------------------- #

def min_coin_change(coins, amount):
    """Find the fewest coins that sum to *amount*.

    Time  : O(amount * len(coins))
    Space : O(amount)

    Parameters
    ----------
    coins : list[int]
        Available coin denominations.
    amount : int
        Target sum.

    Returns
    -------
    tuple[int, list[int]]
        ``(min_coins, coin_list)`` — minimum number of coins and
        which coins were used.  Returns ``(-1, [])`` if impossible.
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and 1 + dp[i - coin] < dp[i]:
                dp[i] = 1 + dp[i - coin]
                coin_used[i] = coin

    if dp[amount] == float("inf"):
        return -1, []

    # Reconstruct the solution
    change = []
    remaining = amount
    while remaining > 0:
        change.append(coin_used[remaining])
        remaining -= coin_used[remaining]

    return dp[amount], change


# --------------------------------------------------------------------------- #
#  Maximum Subarray Sum (divide-and-conquer)
# --------------------------------------------------------------------------- #

def max_subarray_sum(arr):
    """Find the contiguous subarray with the largest sum.

    Uses the divide-and-conquer approach (Kadane-style recursive split).

    Time  : O(n log n)
    Space : O(log n) — recursion stack

    Parameters
    ----------
    arr : list[int | float]
        Input array.

    Returns
    -------
    tuple[float, list]
        ``(max_sum, subarray)`` — the maximum sum and the corresponding
        contiguous subsequence.
    """
    if not arr:
        return 0, []
    return _max_subarray(arr, 0, len(arr) - 1)


def _max_subarray(arr, lo, hi):
    if lo == hi:
        return arr[lo], [arr[lo]]

    mid = (lo + hi) // 2
    left_sum, left_seq = _max_subarray(arr, lo, mid)
    right_sum, right_seq = _max_subarray(arr, mid + 1, hi)
    cross_sum, cross_seq = _max_crossing(arr, lo, mid, hi)

    if left_sum >= right_sum and left_sum >= cross_sum:
        return left_sum, left_seq
    if right_sum >= left_sum and right_sum >= cross_sum:
        return right_sum, right_seq
    return cross_sum, cross_seq


def _max_crossing(arr, lo, mid, hi):
    # Expand left from mid
    best_left = float("-inf")
    total = 0
    left_seq = []
    for i in range(mid, lo - 1, -1):
        total += arr[i]
        if total > best_left:
            best_left = total
            left_seq = arr[i : mid + 1]

    # Expand right from mid+1
    best_right = float("-inf")
    total = 0
    right_seq = []
    for i in range(mid + 1, hi + 1):
        total += arr[i]
        if total > best_right:
            best_right = total
            right_seq = arr[mid + 1 : i + 1]

    return best_left + best_right, left_seq + right_seq


# --------------------------------------------------------------------------- #
#  Demo
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    # Coin change
    coins = [1, 5, 8, 11]
    amount = 13
    count, change = min_coin_change(coins, amount)
    print(f"Coins: {coins}, Amount: {amount}")
    print(f"Minimum coins: {count}, Used: {change}\n")

    # Maximum subarray
    data = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    best, seq = max_subarray_sum(data)
    print(f"Array: {data}")
    print(f"Max subarray sum: {best}, Subarray: {seq}")