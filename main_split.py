import pandas as pd
import os
import time

def split_excel_by_first_column(input_file):
    # 1. Загружаем данные из Excel
    df = pd.read_excel(input_file)

    # 2. Получаем название первой колонки
    first_column = df.columns[0]

    # 3. Находим все уникальные значения в этой колонке
    unique_values = df[first_column].unique()

    # Создаем папку для результатов, чтобы не захламлять текущую директорию
    date = time.strftime('%Y%m%d', time.localtime(time.time()))
    output_dir = f'result_files_{date}'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print(f"Начинаю разбивку. Найдено уникальных значений: {len(unique_values)}")


    # 4. Проходим циклом по каждому уникальному значению
    for value in unique_values:
        # Фильтруем данные: оставляем только строки с текущим значением
        filtered_df = df[df[first_column] == value]
        
        # Формируем имя файла (удаляем недопустимые символы, если они есть)
        safe_value = str(value).replace('/', '_').replace("\\", "_").replace('«', '').replace('»', '').replace('“', '').replace('”', '').strip()

        file_name = f"{output_dir}/{safe_value}_{date}.xlsx"

        # Сохраняем в новый файл
        filtered_df.to_excel(file_name, index=False)
        print(f"Файл сохранен: {file_name}")

    print("Готово!")

# Запуск программы
if __name__ == "__main__":
    # Укажи здесь имя своего файла
    split_excel_by_first_column('Поставщики 01.04.2026.xlsx')
