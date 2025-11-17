#!/usr/bin/env python3
"""
Исправленный скрипт сборки KaleidoID в EXE с учетом проблем совместимости
"""

import os
import sys
import shutil
import subprocess
import platform
import json
import time
from pathlib import Path

def print_color(text, color_code="36"):
    """Цветной вывод для Windows и Unix"""
    if platform.system() == "Windows":
        try:
            from colorama import init, Fore, Style
            init()
            colors = {
                "32": Fore.GREEN,
                "31": Fore.RED,
                "33": Fore.YELLOW,
                "36": Fore.CYAN,
                "35": Fore.MAGENTA
            }
            color = colors.get(str(color_code), "")
            print(f"{color}{text}{Style.RESET_ALL}")
        except ImportError:
            print(text)
    else:
        print(f"\033[{color_code}m{text}\033[0m")

def cleanup_build_dirs():
    """Очистка временных директорий сборки"""
    print_color("🧹 Очистка временных директорий...", "36")
    
    dirs_to_clean = ['build', 'dist', '__pycache__', '.spec', 'kaleido_id.spec']
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            try:
                if os.path.isfile(dir_name):
                    os.remove(dir_name)
                    print_color(f"✅ Удален файл: {dir_name}", "32")
                else:
                    shutil.rmtree(dir_name)
                    print_color(f"✅ Очищена директория: {dir_name}", "32")
            except Exception as e:
                print_color(f"⚠️ Не удалось очистить {dir_name}: {e}", "33")
    
    # Очищаем pycache в поддиректориях
    for root, dirs, files in os.walk('.'):
        for dir_name in dirs:
            if dir_name == '__pycache__':
                pycache_path = os.path.join(root, dir_name)
                try:
                    shutil.rmtree(pycache_path)
                    print_color(f"✅ Очищен: {pycache_path}", "32")
                except Exception as e:
                    print_color(f"⚠️ Не удалось очистить {pycache_path}: {e}", "33")

def create_spec_file():
    """Создание spec файла для PyInstaller с исправленными путями и импортами"""
    print_color("📝 Создание spec файла...", "36")
    
    # [предыдущий код функции остается без изменений до этого места]

    # Проверяем, найдены ли основные модули
    print("🔍 Проверка импортов...")
    # ИСПРАВЛЕНИЕ: добавляем инициализацию переменной
    missing_imports = []  # ЭТА СТРОКА БЫЛА ПРОПУЩЕНА
    required_modules = ['cv2', 'numpy', 'Pillow', 'mediapipe', 'tkinter']
    for module in required_modules:
        if module not in a.pure:
            missing_imports.append(module)

    if missing_imports:
        print(f"⚠️ Некоторые модули не найдены: {', '.join(missing_imports)}")
        print("💡 Убедитесь, что все зависимости установлены в виртуальном окружении")

    spec_content = f'''
# -*- mode: python ; coding: utf-8 -*-
import sys
import os
from pathlib import Path

# Увеличиваем лимит рекурсии для больших приложений
sys.setrecursionlimit(10000)

# Добавляем текущую директорию в путь поиска
sys.path.insert(0, str(Path.cwd()))

block_cipher = None

a = Analysis(
    ['{main_script}'],
    pathex=[str(Path.cwd())],
    binaries=[],
    datas=[
        ('src/**/*', 'src'),
        ('data/**/*', 'data'),
        ('logs/**/*', 'logs'),
        ('*.ico', '.'),  # Иконки
        ('*.json', '.'),  # Конфигурационные файлы
        ('*.txt', '.'),   # Текстовые файлы
    ],
    hiddenimports=[
        # Базовые модули
        'tkinter',
        'tkinter.ttk',
        'tkinter.filedialog',
        'tkinter.messagebox',
        'tkinter.font',
        
        # Обработка изображений
        'PIL',
        'PIL._tkinter_finder',
        'PIL.Image',
        'PIL.ImageTk',
        'PIL.ImageDraw',
        'PIL.ImageFont',
        
        # Компьютерное зрение
        'cv2',
        'cv2.data',
        
        # Распознавание лиц
        'mediapipe',
        'mediapipe.python',
        'mediapipe.tasks',
        'mediapipe.tasks.python',
        'mediapipe.tasks.python.vision',
        'mediapipe.tasks.python.components',
        'mediapipe.tasks.python.components.containers',
        'mediapipe.framework',
        'mediapipe.framework.formats',
        'mediapipe.util',
        
        # Машинное обучение и математика
        'numpy',
        'numpy.core._multiarray_umath',
        'numpy.lib.format',
        
        # Базы данных
        'sqlite3',
        'sqlite3.dump',
        
        # Стандартная библиотека
        'json',
        'os',
        'sys',
        'logging',
        'datetime',
        'time',
        'pathlib',
        'io',
        're',
        'math',
        'random',
        'collections',
        'itertools',
        'functools',
        'hashlib',
        'threading',
        'queue',
        'typing',
        'contextlib',
        'shutil',
        'subprocess',
        'platform',
        'inspect',
        'warnings',
        
        # Дополнительные зависимости
        'matplotlib',  # Может понадобиться для визуализации
        'matplotlib.pyplot',
        'matplotlib.backends.backend_tkagg',
    ],
    hookspath=[],
    hooksconfig=[],
    runtime_hooks=[],
    excludes=[
        # Исключаем ненужные большие библиотеки
        'scipy',
        'pandas',
        'sklearn',
        'torch',
        'tensorflow',
        'keras',
        'pytorch',
        'nltk',
        'spacy',
        'jupyter',
        'ipython',
        'notebook',
        'pyzmq',
        'tornado',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

# Проверяем, найдены ли основные модули
print("🔍 Проверка импортов...")
missing_imports = []
required_modules = ['cv2', 'numpy', 'PIL', 'mediapipe', 'tkinter']
for module in required_modules:
    if module not in a.pure:
        missing_imports.append(module)

if missing_imports:
    print(f"⚠️ Некоторые модули не найдены: {', '.join(missing_imports)}")
    print("💡 Убедитесь, что все зависимости установлены в виртуальном окружении")

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='KaleidoID',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # False для GUI приложения, True для отладки
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codepage='utf-8',
    icon='kaleido_icon.ico' if Path('kaleido_icon.ico').exists() else None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='KaleidoID'
)
'''
    
    try:
        with open('kaleido_id.spec', 'w', encoding='utf-8') as f:
            f.write(spec_content)
        print_color("✅ Spec файл успешно создан", "32")
        return True
    except Exception as e:
        print_color(f"❌ Ошибка создания spec файла: {e}", "31")
        return False

def check_dependencies():
    """Проверка установленных зависимостей"""
    print_color("🔍 Проверка зависимостей...", "36")
    
    required_packages = {
        'opencv-python': '4.9.0.80',  # Более стабильная версия
        'mediapipe': '0.10.10',       # Последняя доступная версия
        'numpy': '1.26.4',            # Совместимая версия
        'Pillow': '10.2.0',
        'pyinstaller': '6.16.0'
    }
    
    missing_packages = []
    wrong_versions = []
    
    for package, version in required_packages.items():
        try:
            import importlib
            module = importlib.import_module(package.split('-')[0])
            current_version = getattr(module, '__version__', 'unknown')
            
            if current_version != version:
                wrong_versions.append(f"{package} ({current_version} вместо {version})")
            
            print_color(f"✅ {package}: {current_version}", "32")
        except ImportError:
            missing_packages.append(package)
            print_color(f"❌ {package} не установлен", "31")
    
    if missing_packages:
        print_color("\n❌ Отсутствующие пакеты:", "31")
        for pkg in missing_packages:
            print_color(f"   - {pkg}", "31")
    
    if wrong_versions:
        print_color("\n⚠️ Несовместимые версии:", "33")
        for msg in wrong_versions:
            print_color(f"   - {msg}", "33")
    
    return len(missing_packages) == 0 and len(wrong_versions) == 0

def build_with_pyinstaller():
    """Сборка с помощью PyInstaller с улучшенной обработкой ошибок"""
    print_color("🔨 Запуск PyInstaller...", "36")
    
    # Создаем spec файл если его нет
    if not os.path.exists('kaleido_id.spec'):
        if not create_spec_file():
            return False
    
    try:
        # Запускаем сборку
        cmd = [
            sys.executable,  # Используем текущий интерпретатор
            '-m', 'PyInstaller',
            'kaleido_id.spec',
            '--noconfirm',
            '--clean',
            '--log-level=DEBUG'
        ]
        
        print_color(f"Выполнение: {' '.join(cmd)}", "36")
        
        # Запускаем с выводом в реальном времени
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        # Выводим логи в реальном времени
        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                print(output.strip())
        
        # Получаем код возврата
        return_code = process.poll()
        
        if return_code == 0:
            print_color("✅ Сборка завершена успешно!", "32")
            return True
        else:
            stderr_output = process.stderr.read()
            print_color(f"❌ Ошибка сборки. Код возврата: {return_code}", "31")
            if stderr_output:
                print_color("STDERR:", "31")
                print(stderr_output)
            return False
            
    except FileNotFoundError:
        print_color("❌ PyInstaller не найден. Установите: pip install pyinstaller", "31")
        return False
    except Exception as e:
        print_color(f"❌ Неожиданная ошибка при сборке: {e}", "31")
        import traceback
        print_color(traceback.format_exc(), "31")
        return False

def create_required_folders():
    """Создание необходимых папок для дистрибутива"""
    print_color("📁 Создание структуры папок...", "36")
    
    exe_dir = "dist/KaleidoID"
    folders = [
        'data',
        'data/exports', 
        'data/backups',
        'logs',
        'temp',
        'models',
        'config'
    ]
    
    for folder in folders:
        folder_path = os.path.join(exe_dir, folder)
        os.makedirs(folder_path, exist_ok=True)
        print_color(f"✅ Создана папка: {folder_path}", "32")
    
    # Создаем базовый файл конфигурации
    config_path = os.path.join(exe_dir, 'config', 'settings.json')
    default_config = {
        "camera_index": 0,
        "recognition_threshold": 0.7,
        "face_detection_model": "mediapipe",
        "database_file": "data/face_database.db",
        "log_level": "INFO",
        "auto_backup": True,
        "backup_interval_hours": 24,
        "max_log_size_mb": 10
    }
    
    try:
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(default_config, f, indent=2, ensure_ascii=False)
        print_color(f"✅ Создан файл конфигурации: {config_path}", "32")
    except Exception as e:
        print_color(f"⚠️ Не удалось создать файл конфигурации: {e}", "33")

def create_readme():
    """Создание README файла для дистрибутива"""
    print_color("📖 Создание README файла...", "36")
    
    readme_content = """
# 🔮 KaleidoID - Advanced Face Recognition System

## 🚀 Запуск приложения

**Для Windows:**
1. Запустите файл `KaleidoID.exe` из папки `dist/KaleidoID`
2. При первом запуске будут созданы необходимые файлы и папки

## 🖥️ Требования к системе

- **Операционная система:** Windows 10/11 (64-bit)
- **Процессор:** Intel Core i3 или лучше
- **Оперативная память:** 4GB+
- **Свободное место на диске:** 500MB+
- **Устройство:** Web-камера (встроенная или внешняя)

## 📂 Структура папки дистрибутива

## 🛠️ Устранение неполадок

### Если приложение не запускается:

1. **Проверьте камеру:**
   - Убедитесь, что камера подключена и работает
   - Закройте другие приложения, использующие камеру

2. **Права доступа:**
   - Запустите приложение от имени администратора
   - Разрешите доступ к камере в настройках безопасности Windows

3. **Антивирус:**
   - Добавьте папку `KaleidoID` в исключения антивируса
   - Временно отключите антивирус для проверки

4. **Зависимости Windows:**
   - Установите [Microsoft Visual C++ Redistributable](https://aka.ms/vs/16/release/vc_redist.x64.exe)
   - Убедитесь, что установлены все обновления Windows

### Если возникают ошибки во время работы:

1. **Проверьте логи:**
   - Файлы логов находятся в папке `logs/`
   - Последний лог: `logs/application.log`

2. **Перезапустите приложение:**
   - Иногда помогает простой перезапуск

3. **Восстановите базу данных:**
   - Используйте резервные копии из папки `data/backups/`

## 📞 Поддержка

Если у вас возникли проблемы, обратитесь к разработчику с:
- Версией операционной системы
- Содержимым файла лога
- Описанием шагов, приведших к ошибке

---

**Создано с ❤️ для проекта KaleidoID**
Версия: 1.0.0
Дата сборки: """ + time.strftime("%Y-%m-%d %H:%M:%S")
    
    try:
        readme_path = "dist/KaleidoID/README.txt"
        os.makedirs(os.path.dirname(readme_path), exist_ok=True)
        
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(readme_content)
        
        print_color(f"✅ README файл создан: {readme_path}", "32")
        return True
    except Exception as e:
        print_color(f"❌ Ошибка создания README файла: {e}", "31")
        return False

def copy_resources():
    """Копирование необходимых ресурсов в дистрибутив"""
    print_color("📄 Копирование ресурсов...", "36")
    
    resources = [
        'kaleido_icon.ico',
        'kaleido_icon.png',
        'config/settings.json',
        'models/face_detection_model.task'
    ]
    
    for resource in resources:
        if os.path.exists(resource):
            dest_path = os.path.join('dist', 'KaleidoID', resource)
            os.makedirs(os.path.dirname(dest_path), exist_ok=True)
            
            try:
                shutil.copy2(resource, dest_path)
                print_color(f"✅ Скопирован ресурс: {resource} -> {dest_path}", "32")
            except Exception as e:
                print_color(f"⚠️ Не удалось скопировать {resource}: {e}", "33")

def test_executable():
    """Тестирование исполняемого файла"""
    print_color("🧪 Тестирование исполняемого файла...", "36")
    
    exe_path = "dist/KaleidoID/KaleidoID.exe"
    
    if os.path.exists(exe_path):
        file_size = os.path.getsize(exe_path) / (1024 * 1024)  # в MB
        print_color(f"📊 Размер исполняемого файла: {file_size:.1f} MB", "36")
        
        # Опциональное тестирование запуска (закомментировано для безопасности)
        # try:
        #     print("Запуск для тестирования...")
        #     subprocess.run([exe_path], timeout=10)
        #     print("✅ Тестовый запуск успешен")
        # except subprocess.TimeoutExpired:
        #     print("✅ Приложение запустилось и работает")
        # except Exception as e:
        #     print(f"⚠️ Ошибка при тестовом запуске: {e}")
    else:
        print_color("❌ Исполняемый файл не найден", "31")

def main():
    """Основная функция сборки"""
    print("\n" + "="*70)
    print_color("🔮 СБОРКА KALEIDOID - ИСПРАВЛЕННАЯ ВЕРСИЯ", "35")
    print("="*70)
    print(f"🐍 Python версия: {platform.python_version()}")
    print(f"💻 Операционная система: {platform.platform()}")
    print(f"📁 Текущая директория: {Path.cwd()}")
    print("="*70)
    
    # Проверяем зависимости
    if not check_dependencies():
        print_color("\n❌ Некоторые зависимости отсутствуют или имеют несовместимые версии", "31")
        response = input("🔄 Попробовать продолжить сборку? (y/N): ")
        if response.lower() != 'y':
            return
    
    # Очистка
    cleanup_build_dirs()
    
    # Сборка
    if build_with_pyinstaller():
        print("\n" + "="*70)
        print_color("🎉 СБОРКА УСПЕШНО ЗАВЕРШЕНА!", "32")
        print("="*70)
        
        # Создаем структуру папок
        create_required_folders()
        
        # Копируем ресурсы
        copy_resources()
        
        # Создаем README
        create_readme()
        
        # Тестируем исполняемый файл
        test_executable()
        
        print("\n📁 Структура собранного приложения:")
        print("   dist/KaleidoID/KaleidoID.exe      - Главный исполняемый файл")
        print("   dist/KaleidoID/data/               - Папка с данными")
        print("   dist/KaleidoID/logs/               - Логи приложения")
        print("   dist/KaleidoID/config/             - Конфигурация")
        print("   dist/KaleidoID/README.txt          - Инструкция по использованию")
        
        print("\n💡 Инструкции по развертыванию:")
        print("   1. Скопируйте ВСЮ папку 'dist/KaleidoID' на целевое устройство")
        print("   2. Убедитесь, что на целевом устройстве:")
        print("      - Windows 10/11 (64-bit)")
        print("      - Установлен Microsoft Visual C++ Redistributable")
        print("      - Доступна web-камера")
        print("   3. Запустите KaleidoID.exe")
        
        print("\n⚡ Если возникнут проблемы:")
        print("   - Проверьте файл logs/application.log для диагностики")
        print("   - Запустите от имени администратора")
        print("   - Убедитесь, что антивирус не блокирует приложение")
        
    else:
        print("\n" + "="*70)
        print_color("❌ СБОРКА НЕ УДАЛАСЬ", "31")
        print("="*70)
        
        print("\n🔧 Рекомендации по устранению:")
        print("   1. Активируйте виртуальное окружение:")
        print("      .\\app_env_new\\Scripts\\Activate.ps1")
        print("   2. Переустановите зависимости с правильными версиями:")
        print("      pip install --upgrade --force-reinstall")
        print("      pip install numpy==1.26.4 --only-binary=:all:")
        print("      pip install opencv-python==4.9.0.80 --only-binary=:all:")
        print("      pip install mediapipe==0.10.10 --only-binary=:all:")
        print("      pip install Pillow==10.2.0 --only-binary=:all:")
        print("      pip install pyinstaller==6.16.0")
        print("   3. Запустите скрипт сборки снова")
        print("   4. Если проблемы сохраняются, запустите с консольным выводом:")
        print("      Измените console=False на console=True в kaleido_id.spec")
        
        # Предлагаем создать отладочную версию
        response = input("\n🐞 Создать версию с консольным выводом для отладки? (y/N): ")
        if response.lower() == 'y':
            try:
                # Читаем текущий spec файл
                if os.path.exists('kaleido_id.spec'):
                    with open('kaleido_id.spec', 'r', encoding='utf-8') as f:
                        spec_content = f.read()
                    
                    # Заменяем console=False на console=True
                    spec_content = spec_content.replace('console=False', 'console=True')
                    
                    # Сохраняем измененный spec файл
                    with open('kaleido_id_debug.spec', 'w', encoding='utf-8') as f:
                        f.write(spec_content)
                    
                    print_color("✅ Создан отладочный spec файл: kaleido_id_debug.spec", "32")
                    print_color("🔧 Запустите: pyinstaller kaleido_id_debug.spec", "36")
            except Exception as e:
                print_color(f"❌ Ошибка создания отладочного файла: {e}", "31")

if __name__ == "__main__":
    # Устанавливаем кодировку UTF-8 для Windows
    if platform.system() == "Windows":
        os.environ["PYTHONIOENCODING"] = "utf-8"
    
    main()