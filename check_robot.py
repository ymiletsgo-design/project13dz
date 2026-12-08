from robot_logic import can_start_mission

assert can_start_mission(80, 30) is True
print("Проверка пройдена: при 80 и 30 робот летит")

assert can_start_mission(21, 20) is True
print("Проверка пройдена: на границе 21 и 20 всё ок")

assert can_start_mission(20, 10) is False
print("Проверка пройдена: при 20% заряд слишком мелкий")

assert can_start_mission(50, 70) is False
print("Проверка пройдена: 50 на задание 70 не хватает")

assert can_start_mission(0, 1) is False
print("Проверка пройдена: с нулём далеко не уедешь")

try:
    can_start_mission(-1, 10)
    assert False
except ValueError:
    print("Проверка пройдена: отрицательный заряд кидает ValueError")

try:
    can_start_mission(101, 10)
    assert False
except ValueError:
    print("Проверка пройдена: заряд больше 100 кидает ValueError")

try:
    can_start_mission(50, 0)
    assert False
except ValueError:
    print("Проверка пройдена: нулевая энергия миссии кидает ValueError")
