import pandas as pd
import os
from datetime import datetime

# Путь к шаблону
template_path = 'Пример.xlsx'
template_df = pd.read_excel(template_path)

# Получаем список колонок из шаблона
template_columns = template_df.columns.tolist()

# Получаем сегодняшнюю дату в формате ГГГГММДД
today_date = datetime.now().strftime('%Y%m%d')

# Папка с исходными файлами
input_folder = 'output'

# Создаём папку для новых файлов, если её нет
output_folder = 'output_with_date'
os.makedirs(output_folder, exist_ok=True)

# Обрабатываем каждый файл в папке output
for filename in os.listdir(input_folder):
    if filename.endswith('.xlsx'):
        file_path = os.path.join(input_folder, filename)

        # Читаем исходный файл
        df = pd.read_excel(file_path)

        # Оставляем только нужные колонки
        selected_columns = [
            'Название',
            'Номенклатура.Файл картинки',
            'Номенклатура.Текстовое описание',
            'Номенклатура.Код',
            'Номенклатура.ISBN',
            'Номенклатура.Авторы'
        ]

        # Выбираем только пересечение между выбранными колонками и колонками в файле
        columns_to_use = [col for col in selected_columns if col in df.columns]

        # Новые данные — только нужные колонки
        new_data = df[columns_to_use]

        # Переименовываем колонки в соответствии с шаблоном (если нужно)
        # Например: new_data.rename(columns={'Старое_название': 'Новое_название'}, inplace=True)

        # Создаём новый DataFrame с колонками из шаблона
        new_df = pd.DataFrame(columns=template_columns)

        # Заполняем только те колонки, которые есть в new_data
        for col in new_df.columns:
            if col in new_data.columns:
                new_df[col] = new_data[col]
            else:
                new_df[col] = ''  # или ''

        # Новое имя файла
        new_filename = f"{os.path.splitext(filename)[0]}_{today_date}.xlsx"
        new_file_path = os.path.join(output_folder, new_filename)

        # Сохраняем новый файл
        new_df.to_excel(new_file_path, index=False)
        print(f"Создан файл: {new_file_path}")
