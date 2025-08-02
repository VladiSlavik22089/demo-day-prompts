from itertools import product

print("Скрипт запущен!")

class PixelGrid:
    def __init__(self, m, n):
        """Инициализация сетки m×n белых пикселей"""
        self.grid = [[0 for _ in range(n)] for _ in range(m)]
        self.m, self.n = m, n
    
    def invert_row(self, row_idx):
        """Инверсия строки row_idx (0-индексированная)"""
        for j in range(self.n):
            self.grid[row_idx][j] = 1 - self.grid[row_idx][j]
    
    def invert_column(self, col_idx):
        """Инверсия столбца col_idx (0-индексированная)"""
        for i in range(self.m):
            self.grid[i][col_idx] = 1 - self.grid[i][col_idx]
    
    def get_state(self):
        """Возвращает текущее состояние сетки как кортеж"""
        return tuple(sum(self.grid, []))
    
    def set_state(self, state):
        """Устанавливает состояние сетки"""
        for i in range(self.m):
            for j in range(self.n):
                self.grid[i][j] = state[i * self.n + j]
    
    def __str__(self):
        """Строковое представление сетки"""
        result = []
        for row in self.grid:
            row_str = ' '.join(['B' if pixel else 'W' for pixel in row])
            result.append(row_str)
        return '\n'.join(result)

def generate_all_possible_states(m, n, max_operations=4):
    """Генерирует все возможные состояния для сетки m×n"""
    grid = PixelGrid(m, n)
    states = set()
    
    # Начинаем с исходного состояния
    states.add(grid.get_state())
    
    # Перебираем все возможные комбинации операций
    for num_ops in range(1, max_operations + 1):
        print(f"Проверяем {num_ops} операций...")
        for ops in product(['row', 'col'], repeat=num_ops):
            grid.set_state([0] * (m * n))
            
            for op in ops:
                if op == 'row':
                    for row in range(m):
                        grid.invert_row(row)
                else:  # op == 'col'
                    for col in range(n):
                        grid.invert_column(col)
            
            states.add(grid.get_state())
    
    return states

def check_configuration(config, m, n):
    """Проверяет, реализуема ли конфигурация"""
    if len(config) != m * n:
        return False
    
    # Проверяем простые случаи
    if m == 1 or n == 1:
        return True  # Все конфигурации реализуемы
    
    # Для 2×2 проверяем специальные случаи
    if m == 2 and n == 2:
        # Подсчитываем количество черных пикселей
        black_count = sum(config)
        
        # Проверяем, что количество черных пикселей четное
        # (это инвариант для операций инверсии строк/столбцов)
        return black_count % 2 == 0
    
    return True  # Пока не знаем для больших размеров

def analyze_2x2_case():
    """Детальный анализ случая 2×2"""
    print("=== Анализ случая 2×2 ===")
    
    # Генерируем все возможные состояния
    print("Генерируем все возможные состояния...")
    states = generate_all_possible_states(2, 2, 3)
    print(f"Найдено {len(states)} состояний")
    
    print("\nВсе реализуемые конфигурации:")
    for state in sorted(states):
        matrix = [state[i:i+2] for i in range(0, 4, 2)]
        black_count = sum(state)
        print(f"Конфигурация: {matrix}")
        print(f"Количество черных пикселей: {black_count}")
        print()
    
    # Проверяем все возможные конфигурации
    print("Проверка всех возможных конфигураций 2×2:")
    for config in product([0, 1], repeat=4):
        is_realizable = check_configuration(config, 2, 2)
        matrix = [list(config[i:i+2]) for i in range(0, 4, 2)]
        black_count = sum(config)
        status = "✓" if is_realizable else "✗"
        print(f"{status} {matrix} (черных: {black_count})")

def simple_test():
    """Простой тест для проверки логики"""
    print("=== Простой тест ===")
    grid = PixelGrid(2, 2)
    print("Исходное состояние:")
    print(grid)
    print()
    
    print("После инверсии первой строки:")
    grid.invert_row(0)
    print(grid)
    print()
    
    print("После инверсии первого столбца:")
    grid.invert_column(0)
    print(grid)
    print()
    
    print("Состояние как кортеж:", grid.get_state())

if __name__ == "__main__":
    simple_test()
    print("\n" + "="*50 + "\n")
    analyze_2x2_case() 