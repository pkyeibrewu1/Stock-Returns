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
        return sqrt(averages/(counts - 1))    

    #Sharpe Ratio
    def sharpe_ratio(self,risk_rate):
        if self.volatility() == 0:
            return None
        else:
            results = (self.average() - risk_rate) / self.volatility()
            return results
        
    #Annuals
    def annual_average(self):
        return self.average() * 252
    def annual_volatility(self):
        return self.volatility() * sqrt(252)
    
    def covariance(self,other_stock):
        if ((len(self.returns) != len(other_stock.returns)) or (len(self.returns)<=1)):
            return None
        else:
            totals = 0
            avg_x = self.average()
            avg_y = other_stock.average()
            for i in range(len(self.returns)):
                dif_i = self.returns[i] - avg_x
                dif_j = other_stock.returns[i] - avg_y
                sum_dif = dif_i * dif_j
                totals = totals + sum_dif

        totals = totals / (len(self.returns)-1)
        return totals * 252


class PortFolio_Analyzer:
    def __init__(self,stocks):
        self.stocks = stocks

    def analyze_stocks(self):
        for index, stock in enumerate(self.stocks, start=1):
            stock.calculate()

            print(f"Stock {index}")
            print(f"Average: {stock.average():.2%}")
            print(f"Best: {stock.best_return():.2%}")
            print(f"Worst: {stock.worst_return():.2%}")
            print(f"Cumulative: {stock.cumulative_return():.2%}")
            print(f"Volatility: {stock.volatility():.2%}")
            print(f"Sharpe Ratio: {stock.sharpe_ratio(0.0002)}")
            print(f"Annual Average: {stock.annual_average()}")
            print(f"Annual Volatility: {stock.annual_volatility()}")
            print(f"Stock_A annual velocity: {stock_A.annual_volatility() ** 2}")
            print(f"1st Covariance : {stock_A.covariance(stock_A)}\n")



stock_A = StockAnalyzer([100, 105, 102, 110])
stock_B = StockAnalyzer([100, 105, 103, 110])
stock_C = StockAnalyzer([100, 100, 100, 100])

stock_A.calculate()
stock_B.calculate()
stock_C.calculate()
portfolio = PortFolio_Analyzer([stock_A, stock_B, stock_C])
portfolio.analyze_stocks()