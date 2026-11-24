def performance_report(prices):
    returns = []
    total = 0
    
    # Calculate average return
    for i in range(1, len(prices)):
        daily_returns = (prices[i] - prices[i-1])/prices[i-1]
        total = total + daily_returns
        returns.append(daily_returns)
    average = total/len(returns)
   

    # Find best return
    highest = returns[0]
    for i in range(1, len(returns)):
        if returns[i] > highest:
            highest = returns[i]
        
    # Find worst return
    smallest = returns[0]
    for i in range(1, len(returns)):
        if returns[i] < smallest:
            smallest = returns[i]

    # Print the results
    print(f"The average daily_return is: {average:.2%}")
    print() 
    print(f"The best daily_return is: {highest:.2%}") 
    print()
    print(f"The worst daily_return is: {smallest:.2%}")


if __name__ == "__main__":
    prices = [100, 105, 102, 110, 110, 106, 115, 115]
    performance_report(prices)