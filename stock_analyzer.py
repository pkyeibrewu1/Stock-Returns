from math import sqrt

class StockAnalyzer:
    def __init__(self, prices):
        self.prices = prices
        self.returns = []

    #Calculating daily returns
    def calculate(self):
        self.returns = []
        for i in range(1, len(self.prices)):
            daily_returns = (
                self.prices[i] - self.prices[i-1]
            ) / self.prices[i-1]
            self.returns.append(daily_returns)
        return self.returns
    
    #Calculating average of the returns
    def average(self):
        if len(self.returns) == 0:
            return 0
        return sum(self.returns) / len(self.returns)
    
    #calculating the best returns
    def best_return(self):
        if len(self.returns) == 0:
            return None
        return max(self.returns)

    #calculating the worst returns 
    def worst_return(self):
        if len(self.returns) == 0:
            return None
        return min(self.returns)

    #calculating the cummulative return 
    def cumulative_return(self):
        first =  self.prices[0]
        last = self.prices[-1]
        return (last - first)/first

    #Calculating volatility using standard dev.
    def volatility(self):   
        average = self.average()
        returns_stored = self.returns
        self.squared_differences = []
        for i in returns_stored:
            total = (i - average) ** 2
            self.squared_differences.append(total)
        averages = sum(self.squared_differences)
        counts = len(self.squared_differences)
        return sqrt(averages/counts)    

class PortFolio_Analyzer:
    def __init__(self,stocks):
        self.stocks = stocks

portfolio = PortFolio_Analyzer([stock_A, stock_B])

stock = StockAnalyzer([100, 105, 102, 110])
stock_B = StockAnalyzer([100, 105, 103, 110])
stock.calculate()
print(f"Average: {stock.average():.2%}")
print(f"Best: {stock.best_return():.2%}")
print(f"Worst: {stock.worst_return():.2%}")
print(f"Cummulative stock return is: {stock.cumulative_return():.2%}")
print(f"Volatility is: {stock.volatility():.2%}")


