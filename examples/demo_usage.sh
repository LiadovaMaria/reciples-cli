#!/bin/bash

echo "Обработка ингредиентов"
python main.py --mode process --verbose

echo "Анализ ингредиентов"
python main.py --mode analyze

echo "Статистика"
python main.py --mode stats

echo "Фильтрация ингредиентов"
python main.py --mode process --filter курица

echo "Демонстрация завершена"