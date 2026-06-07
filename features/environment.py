"""
Настройка окружения для behave.
Добавляет корень проекта в sys.path, чтобы импорты pages и factories работали.
"""

import sys
import os

# Добавляем корень проекта в путь импорта
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
