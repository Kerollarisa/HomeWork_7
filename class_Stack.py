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

# Пример использования:
if __name__ == "__main__":
    stack = Stack()
    print(stack.is_empty())  # True
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(stack.size())      # 3
    print(stack.peek())      # 3
    print(stack.pop())       # 3
    print(stack.pop())       # 2
    print(stack.size())      # 1
    print(stack.is_empty())  # False