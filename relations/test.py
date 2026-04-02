with open('articles/models.py', 'rb') as f:
    raw_content = f.read()

# Декодируем с заменой невалидных символов
clean_content = raw_content.decode('utf-8', errors='replace')

# Сохраняем заново
with open('articles/models.py', 'w', encoding='utf-8') as f:
    f.write(clean_content)

print("Файл очищен и сохранён в UTF‑8!")