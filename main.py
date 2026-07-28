import pandas as pd
import matplotlib.pyplot as plt

# Assigning x and y coordinates
Expense_Categories = ['Groceries', 'Utilities', 'Transportation', 'Dining Out', 'Entertainment']
Spendings = [500, 300, 200, 400, 250]

# Color Code
colors = ['yellow', 'brown', 'purple', 'green', 'orange']

# Create Horizontal Bar Chart
plt.barh(Expense_Categories, Spendings,  color=colors,height = 0.44)
plt.xlabel('Amount $')
plt.ylabel('Expense Categories')

# Displaying the title
plt.title('Monthly Expenses Distributions')

plt.show()