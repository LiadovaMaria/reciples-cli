#!/bin/bash

echo “Обработка ингредиентов”
python main.py -i data/input.txt –mode process –verbose

echo “Анализ ингредиентов”
python main.py -i data/input.txt –mode analyze

echo “Статистика”
python main.py -i data/input.txt –mode stats

echo “Фильтрация ингредиентов”
python main.py -i data/input.txt –mode process –filter курица

echo “Демонстрация завершена”