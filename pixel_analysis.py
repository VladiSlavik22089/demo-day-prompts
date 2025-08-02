from itertools import product

print("=== Анализ задачи о пиксельной сетке ===")

def analyze_2x2_case():
    """Анализ случая 2×2"""
    print("\nАнализ случая 2×2:")
    
    # Все возможные конфигурации 2×2
    all_configs = list(product([0, 1], repeat=4))
    
    print("Все возможные конфигурации 2×2:")
    for i, config in enumerate(all_configs):
        matrix = [config[0:2], config[2:4]]
        black_count = sum(config)
        print(f"{i+1:2d}. {matrix} (черных пикселей: {black_count})")
    
    print("\nПроверка гипотезы о четности:")
    print("Конфигурации с четным количеством черных пикселей:")
    even_configs = [config for config in all_configs if sum(config) % 2 == 0]
    for config in even_configs:
        matrix = [config[0:2], config[2:4]]
        black_count = sum(config)
        print(f"  {matrix} (черных: {black_count})")
    
    print(f"\nВсего конфигураций с четным количеством черных: {len(even_configs)}")
    print(f"Всего возможных конфигураций: {len(all_configs)}")

def check_examples():
    """Проверка примеров из задачи"""
    print("\n=== Проверка примеров из задачи ===")
    
    # Пример 1: реализуемая конфигурация
    config1 = [0, 1, 1, 0]  # W B / B W
    black_count1 = sum(config1)
    print(f"Пример 1 (реализуемая): {[config1[0:2], config1[2:4]]}")
    print(f"  Черных пикселей: {black_count1} (четное: {black_count1 % 2 == 0})")
    
    # Пример 2: нереализуемая конфигурация
    config2 = [0, 0, 1, 0]  # W W / B W
    black_count2 = sum(config2)
    print(f"Пример 2 (нереализуемая): {[config2[0:2], config2[2:4]]}")
    print(f"  Черных пикселей: {black_count2} (четное: {black_count2 % 2 == 0})")

def mathematical_analysis():
    """Математический анализ"""
    print("\n=== Математический анализ ===")
    
    print("1. Операции инверсии:")
    print("   - Инверсия строки: XOR с вектором [1,1,...,1] в строке")
    print("   - Инверсия столбца: XOR с вектором [1,1,...,1] в столбце")
    
    print("\n2. Инварианты:")
    print("   - При инверсии строки/столбца количество черных пикселей изменяется на четное число")
    print("   - Следовательно, четность общего количества черных пикселей сохраняется")
    
    print("\n3. Гипотеза:")
    print("   Конфигурация реализуема тогда и только тогда, когда")
    print("   количество черных пикселей четно.")

if __name__ == "__main__":
    analyze_2x2_case()
    check_examples()
    mathematical_analysis() 