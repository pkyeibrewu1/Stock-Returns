##Testing out python for stock returns


def correct_prices(prices):
    count = len(prices)
    returns =[]
    for i in range(1,count):
        daily_return = (prices[i] - prices[i - 1]) / prices[i - 1]
        returns.append(daily_return)

    return returns

if __name__ == "__main__":
    prices = [200,204, 201, 210, 207, 215]
    print(correct_prices(prices))
