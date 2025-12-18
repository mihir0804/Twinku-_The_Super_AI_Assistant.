from modules.analyst import TwinkuAnalyst
import os

def test_analyst():
    print("Testing Analyst Module...")
    analyst = TwinkuAnalyst()
    
    # Test Excel
    print("Creating Excel...")
    csv_data = """Product,Price,Rating
iPhone 15,70000,4.5
Samsung S24,80000,4.7"""
    result = analyst.create_excel(csv_data, "Test_Report")
    print(result)
    
    # Test Chart
    print("Creating Chart...")
    chart_data = """Language,Users
Python,100
Java,80
C++,60"""
    result = analyst.create_chart(chart_data)
    print(result)
    
    print("Check if Test_Report.xlsx and chart.png opened.")

if __name__ == "__main__":
    test_analyst()
