depths = []
f = open("depth.txt")
for line in f:
    parts = line.split()
    if len(parts) == 3:
        depths.append(int(parts[2]))
f.close()

n = len(depths)
mean = sum(depths) / n
std = (sum((d - mean) ** 2 for d in depths) / n) ** 0.5
cv = std / mean

print(f"Средняя глубина: {mean:.2f}")
print(f"Стандартное отклонение: {std:.2f}")
print(f"Коэффициент вариации: {cv:.2f}")

