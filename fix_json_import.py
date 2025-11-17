#!/usr/bin/env python3
"""
Скрипт автоматического исправления ошибки с отсутствующим импортом json
"""
import os

def fix_script():
    script_path = "reinstall_dependencies.py"
    
    if not os.path.exists(script_path):
        print(f"❌ Файл {script_path} не найден")
        return False
    
    # Читаем содержимое файла
    with open(script_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Проверяем, есть ли уже импорт json
    if "import json" in content:
        print("✅ Импорт json уже присутствует в файле")
        return True
    
    # Добавляем импорт json после других импортов
    lines = content.split('\n')
    import_lines = []
    other_lines = []
    found_imports = False
    
    for line in lines:
        if line.startswith(('import ', 'from ')):
            import_lines.append(line)
            found_imports = True
        else:
            if found_imports and not line.strip().startswith('#') and line.strip() != '':
                # Нашли конец блока импортов
                other_lines = [line] + lines[lines.index(line)+1:]
                break
    
    if not found_imports:
        # Если нет импортов вообще, добавляем в начало
        new_content = "import json\n" + content
    else:
        # Добавляем импорт json после других импортов
        new_content = '\n'.join(import_lines + ["import json"] + other_lines)
    
    # Записываем исправленный файл
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print("✅ Импорт json успешно добавлен в файл")
    return True

if __name__ == "__main__":
    print("🔧 Исправление ошибки с отсутствующим импортом json...")
    fix_script()
    print("💡 Теперь можно запустить сборку EXE: python build_exe.py")