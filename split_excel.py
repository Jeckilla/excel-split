import time

import pandas as pd
import os

df = pd.read_excel('28.03.2026.xlsx')

symbols = ['"', ';', '(', ')', '[', ']', '{', '}', '\\', '/', '?', '*', ':', '<', '>', '|', '=', '«', '»']

column_name = 'Характеристика'

# Функция для очистки текста от лишних символов
def clean_text(text):
    # Удаляем "Поставщик:" только один раз
    text = text.replace('Поставщик:', '', 1)

    # Ищем индекс подстроки "артикул поставщика:"
    index = text.find(' артикул поставщика:')

    # Если найдена — обрезаем строку до неё
    if index != -1:
        text = text[:index]

    # Удаляем все указанные символы
    for symbol in symbols:
        text = text.replace(symbol, '')

    # Убираем лишние пробелы и делаем первую букву заглавной
    return text.strip()

df[column_name] = df[column_name].apply(clean_text)

# Получаем уникальные значения в столбце
unique_values = df[column_name].dropna().unique()

# Создаем папку для выходных файлов
os.makedirs('output', exist_ok=True)
date = time.strftime('%Y%m%d', time.localtime(time.time()))

# Создаем файлы для каждого уникального значения
for unique_value in unique_values:
    df_output = df[df[column_name] == unique_value]
    output_path = os.path.join('output', f'{unique_value}_{date}.xlsx')
    df_output.to_excel(output_path, sheet_name=unique_value, index=False)
