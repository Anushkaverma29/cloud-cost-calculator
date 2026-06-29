class CloudCostCalculator:
    def __init__(self, hourly_rate: float):
        """Initializes the calculator with a specific hourly rate."""
        self.hourly_rate = hourly_rate
        self.hours_per_day = 24
        self.days_per_week = 7
        self.days_per_month = 30  # Standard financial/operational average

    def calculate_daily_cost(self) -> float:
        return self.hourly_rate * self.hours_per_day

    def calculate_weekly_cost(self) -> float:
        return self.calculate_daily_cost() * self.days_per_week

    def calculate_monthly_cost(self) -> float:
        return self.calculate_daily_cost() * self.days_per_month

    def calculate_affordable_days(self, budget: float) -> float:
        daily_cost = self.calculate_daily_cost()
        if daily_cost == 0:
            return 0
        return budget / daily_cost

    def display_report(self, budget: float):
        """Prints a beautifully formatted cost analysis report."""
        print("=" * 50)
        print("        CLOUD SERVER COST ANALYSIS REPORT        ")
        print("=" * 50)
        print(f"Base Server Cost : ${self.hourly_rate:<6} per hour")
        print(f"Allocated Budget : ${budget:<6}")
        print("-" * 50)
        
        print(f"1. Cost per Day     : ${self.calculate_daily_cost():.2f}")
        print(f"2. Cost per Week    : ${self.calculate_weekly_cost():.2f}")
        print(f"3. Cost per Month   : ${self.calculate_monthly_cost():.2f}")
        print("-" * 50)
        
        days = self.calculate_affordable_days(budget)
        print(f"👉 With a budget of ${budget}, you can operate\n"
              f"   this server for exactly: {days:.2f} days.")
        print("=" * 50)


if __name__ == "__main__":
    # Constants based on the project requirements
    HOURLY_COST = 0.51
    TOTAL_BUDGET = 918.00

    # Instantiate the calculator object
    calculator = CloudCostCalculator(hourly_rate=HOURLY_COST)
    
    # Generate and display the final report
    calculator.display_report(budget=TOTAL_BUDGET)