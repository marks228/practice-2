import math

def main():
    print("Физический калькулятор")

    while True:
        print("\nВыберите задачу:")
        print("0 - Выход из программы")
        print("1 - Рассчет скорости")
        print("2 - Рассчет массы")
        print("3 - Перевод температуры в Цельсии")
        print("4 - Рассчет работы")
        print("5 - Рассчет кинетической энергии")
        print("6 - Рассчет потенциальной энергии")
        print("7 - Рассчет давления")
        print("8 - Рассчет теплоты")
        print("9 - Рассчет частоты")
        print("10 - Рассчет объема цилиндра")

        choice = input("\nВведите номер задачи (или 'q' для выхода): ")

        if choice.lower() == 'q' or choice == '0':
            print("Выход из программы...")
            break
        elif choice == '1':
            calculate_velocity()
        elif choice == '2':
            calculate_mass()
        elif choice == '3':
            convert_temperature()
        elif choice == '4':
            calculate_work()
        elif choice == '5':
            calculate_kinetic_energy()
        elif choice == '6':
            calculate_potential_energy()
        elif choice == '7':
            calculate_pressure()
        elif choice == '8':
            calculate_heat()
        elif choice == '9':
            calculate_frequency()
        elif choice == '10':
            calculate_volume()

def calculate_velocity():
    print("\n Рассчет скорости ")

    distance = float(input("Введите расстояние (км): "))
    time = float(input("Введите время (часы): "))
    velocity = distance / time
    print(f"Скорость: {velocity:.2f} км/ч")

def calculate_mass():
    print("\n Рассчет массы ")

    force = float(input("Введите силу (Н): "))
    acceleration = float(input("Введите ускорение (м/с²): "))
    mass = force / acceleration
    print(f"Масса: {mass:.2f} кг")

def convert_temperature():
    print("\n Перевод температуры в Цельсии ")

    fahrenheit = float(input("Введите температуру в градусах Фаренгейта: "))
    celsius = (fahrenheit - 32) * 5 / 9
    print(f"Температура в Цельсиях: {celsius:.2f}°C")

def calculate_work():
    print("\n Рассчет работы ")

    force = float(input("Введите силу (Н): "))
    distance = float(input("Введите расстояние (м): "))
    work = force * distance
    print(f"Работа: {work:.2f} Дж")

def calculate_kinetic_energy():
    print("\n Рассчет кинетической энергии ")

    mass = float(input("Введите массу (кг): "))
    velocity = float(input("Введите скорость (м/с): "))
    kinetic_energy = 0.5 * mass * velocity ** 2
    print(f"Кинетическая энергия: {kinetic_energy:.2f} Дж")

def calculate_potential_energy():
    print("\n Рассчет потенциальной энергии ")

    mass = float(input("Введите массу (кг): "))
    height = float(input("Введите высоту (м): "))
    gravity = float(input("Введите ускорение свободного падения (м/с²) : ") or "9.81")
    potential_energy = mass * gravity * height
    print(f"Потенциальная энергия: {potential_energy:.2f} Дж")

def calculate_pressure():
    print("\n Рассчет давления ")

    force = float(input("Введите силу (Н): "))
    area = float(input("Введите площадь (м²): "))
    pressure = force / area
    print(f"Давление: {pressure:.2f} Па")

def calculate_heat():
    print("\n Рассчет теплоты ")

    mass = float(input("Введите массу (кг): "))
    specific_heat = float(input("Введите удельную теплоёмкость (Дж/(кг·°C)): "))
    delta_temp = float(input("Введите изменение температуры (°C): "))
    heat = mass * specific_heat * delta_temp
    print(f"Количество теплоты: {heat:.2f} Дж")

def calculate_frequency():
    print("\n Рассчет частоты ")

    period = float(input("Введите период колебаний (секунды): "))
    frequency = 1 / period
    print(f"Частота: {frequency:.2f} Гц")

def calculate_volume():
    print("\n Рассчет объема цилиндра ")
    radius = float(input("Введите радиус основания (м): "))
    height = float(input("Введите высоту цилиндра (м): "))
    volume = math.pi * radius ** 2 * height
    print(f"Объем цилиндра: {volume:.2f} м³")

if __name__ == "__main__":
    main()