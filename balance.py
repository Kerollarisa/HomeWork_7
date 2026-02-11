class Stack:
    """Класс, реализующий стек на основе списка с принципом LIFO."""

    def __init__(self):
        """Инициализирует пустой стек."""
        self._items = []

    def is_empty(self):
        """Проверяет, пуст ли стек.
        
        Returns:
            bool: True если стек не содержит элементов, иначе False.
        """
        return len(self._items) == 0

    def push(self, item):
        """Добавляет элемент на вершину стека.
        
        Args:
            item: Элемент для добавления.
        """
        self._items.append(item)

    def pop(self):
        """Удаляет и возвращает верхний элемент стека.
        
        Returns:
            Верхний элемент стека.
        
        Raises:
            IndexError: Если стек пуст.
        """
        if self.is_empty():
            raise IndexError("Попытка извлечь элемент из пустого стека")
        return self._items.pop()

    def peek(self):
        """Возвращает верхний элемент стека без его удаления.
        
        Returns:
            Верхний элемент стека.
        
        Raises:
            IndexError: Если стек пуст.
        """
        if self.is_empty():
            raise IndexError("Попытка получить верхний элемент пустого стека")
        return self._items[-1]

    def size(self):
        """Возвращает количество элементов в стеке.
        
        Returns:
            int: Число элементов.
        """
        return len(self._items)


def is_balanced(sequence):
    """
    Проверяет сбалансированность скобок в строке.
    
    Аргументы:
        sequence (str): Строка, содержащая скобки.
    
    Возвращает:
        bool: True, если скобки сбалансированы, иначе False.
    """
    stack = Stack()
    # Соответствие закрывающей скобки открывающей
    matching = {')': '(', ']': '[', '}': '{'}
    
    for char in sequence:
        # Если символ - открывающая скобка
        if char in '([{':
            stack.push(char)
        # Если символ - закрывающая скобка
        elif char in ')]}':
            # Если стек пуст, закрывающей не соответствует ни одна открывающая
            if stack.is_empty():
                return False
            top = stack.pop()
            # Проверяем соответствие типов
            if matching[char] != top:
                return False
        # Другие символы игнорируем (можно оставить только скобки)
    
    # После обработки всех символов стек должен быть пуст
    return stack.is_empty()


if __name__ == "__main__":
    # Считываем строку со скобками
    brackets_string = input("Введите последовательность скобок: ")
    
    if is_balanced(brackets_string):
        print("Сбалансированно")
    else:
        print("Несбалансированно")