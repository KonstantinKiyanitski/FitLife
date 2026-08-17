# Знакомство с пользователем
print("Привет! Я FitLife бот. Давай я помогу рассчитать твой индекс массы тела и норму воды.")

user_name = input("Как тебя зовут? ")
user_age = int(input("Сколько тебе лет? "))

# Сбор параметров и расчёты
print("Теперь давай узнаем твои параметры.")
user_weight = float(input("Введи свой вес (в кг, например, 78.3): "))
user_height = float(input("Введи свой рост (в метрах, например, 1.91): "))

# Расчёт индекса массы тела
bmi = user_weight / (user_height ** 2)
bmi_rounded = round(bmi, 1)

# Расчёт нормы воды
water_ml = user_weight * 30
water_l = round(water_ml / 1000, 1)

# Вывод результата 
print("\n" + "="*30)
print(f"Отчет для пользователя: {user_name} ({user_age} г.)")
print(f"Твой Индекс Массы Тела: {bmi_rounded}")
print(f"Рекомендуемая норма воды: {water_l} л. в день")
print("="*30)
print("\nРасчет окончен. Будьте здоровы!")