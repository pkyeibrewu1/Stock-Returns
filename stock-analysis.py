def analyze_stock(prices):
    count = len(prices)
    returns = []
    for i in range(1, count):
        daily_returns = (prices[i]-prices[i-1]) / prices[i-1]
        if daily_returns > 0:
            print(f"UP {daily_returns:.2%}")
        elif daily_returns < 0:
            print(f"DOWN {daily_returns:.2%}")
        else:
            print("UNCHANGED 0.00%")
        returns.append(daily_returns)

    return returns

if __name__ == "__main__":
    prices = [100, 105, 102, 110, 110, 106, 115, 115]
    print(analyze_stock(prices))