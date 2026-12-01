data = input()
data = [a for a in data.strip().lower().split() if a.isdigit()]

if not data or len(data) > 1 and int(data[1]) > 100:
    raise ValueError("Некорректный формат суммы")
if len(data) > 1:
    result = ".".join(data) + " ₽"
else:
    result = data[0] + " ₽"
