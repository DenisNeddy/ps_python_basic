list_expenses = [13,46,56,43,34,58,99]

total_sum = sum(list_expenses)
max_expence = max(list_expenses)
min_expence = min(list_expenses)
average = round(total_sum / len(list_expenses), 2)

result = min_expence, max_expence, total_sum

print(result)
print(average)