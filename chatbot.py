import pandas as pd

df = pd.read_csv('financials.csv')
df = df.sort_values(by=['Company', 'Fiscal Year'])

def netIncomeChange(company):
    company_data = df[df['Company'] == company]
    if len(company_data) < 2:
        return "Not enough data to calcualte net Income Change"
    lastTwoYears = company_data.tail(2)
    net_income_change = lastTwoYears['Net Income ($M)'].iloc[1] - lastTwoYears['Net Income ($M)'].iloc[0]
    if net_income_change > 0:
        return f"Net Income increased by ${net_income_change} from {lastTwoYears['Fiscal Year'].iloc[0]} to {lastTwoYears['Fiscal Year'].iloc[1]}"
    else:
        return f"Net Income decreased by ${-net_income_change} from {lastTwoYears['Fiscal Year'].iloc[0]} to {lastTwoYears['Fiscal Year'].iloc[1]}"
    
def total_revenue(company):
    company_data = df[df['Company'] == company]
    latestYear = company_data.iloc[-1]
    revenue = latestYear['Total Revenue ($M)']
    year = latestYear['Fiscal Year']
    return f"Total Revenue for {company} in {year} was ${revenue}"

def simple_chatbot(user_query):
    if user_query == "What is the total revenue for Microsoft?":
        return total_revenue("Microsoft")
    elif user_query == "What is the total revenue for Apple?":
        return total_revenue("Apple")
    elif user_query == "What is the total revenue for Tesla?":
        return total_revenue("Tesla")
    elif user_query == "How has net income changed for Microsoft?":
        return netIncomeChange("Microsoft")
    elif user_query == "How has net income changed for Apple?":
        return netIncomeChange("Apple")
    else:
        return "Sorry, I can only respond to predefined financial queries."

print("Financial Chatbot")
print("Type a predefined question or type 'exit' to quit.")

while True:
    user_input = input("\nYour question: ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    response = simple_chatbot(user_input)
    print(response)