import os
import shutil
import ctypes
import sys
import time
import msvcrt
import traceback
import platform # Нужно для информации о системе
import subprocess # Нужно для запуска команд Windows

class WindowsTweaker:
    def __init__(self):
        # Настройка внешнего вида
        os.system('color 0a') 
        os.system('title Windows Tweaker by BlueCatG')
        
        self.version = "2.0.0 Ultimate"
        self.hidden_points = 0
        self.folders_to_clean = [
            os.environ.get('TEMP'), 
            os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Temp'),
            os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Prefetch'),
        ]

    def is_admin(self):
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False

    def clean_recycle_bin(self):
        """Очистка корзины через Windows API"""
        print("\n--- Очистка Корзины ---")
        try:
            # SHEmptyRecycleBinW(hwnd, root_path, flags)
            # Flags: 1 = No confirmation, 2 = No progress, 4 = No sound
            result = ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, 1 | 2 | 4)
            if result == 0 or result == -2147418113: # 0 = успех, второе = корзина уже пуста
                print("[OK] Корзина очищена.")
            else:
                print(f"[INFO] Код результата: {result} (возможно корзина пуста)")
        except Exception as e:
            print(f"[ERROR] Ошибка очистки корзины: {e}")

    def clean_folder(self, folder_path):
        if not os.path.exists(folder_path):
            print(f"[SKIP] Папка не найдена: {folder_path}")
            return

        print(f"\n--- Очистка: {folder_path} ---")
        try:
            files = os.listdir(folder_path)
            for item in files:
                item_path = os.path.join(folder_path, item)
                try:
                    if os.path.isfile(item_path) or os.path.islink(item_path):
                        os.unlink(item_path)
                        print(f"[OK] Удален файл: {item}")
                    elif os.path.isdir(item_path):
                        shutil.rmtree(item_path)
                        print(f"[OK] Удалена папка: {item}")
                except Exception as e:
                    print(f"[ERROR] Занят/Недоступен: {item}")
        except Exception as e:
            print(f"[CRITICAL] Не удалось прочитать папку: {e}")

    def optimize_system(self):
        print(f"Windows Tweaker v{self.version} запущен...")
        print("Начинаю оптимизацию...\n")
        time.sleep(1)

        print("--- Сброс кэша DNS ---")
        try:
            os.system("ipconfig /flushdns")
        except:
            pass
        
        # Чистим папки
        for folder in self.folders_to_clean:
            if folder:
                self.clean_folder(folder)

        print("\n=== Оптимизация завершена! ===")
        print("Нажмите [TAB], чтобы войти в консоль.")
        print("Нажмите [ESC], чтобы выйти.")

    def console_mode(self):
        print("\n\n>>> КОНСОЛЬ TWEAKER АКТИВИРОВАНА")
        print("Введите 'help' для списка команд.")
        
        while True:
            try:
                command = input(f"WT_Admin@{os.environ.get('USERNAME')}> ").strip().lower()

                if command == "help":
                    print("\n--- SYSTEM COMMANDS ---")
                    print("status   - информация о системе")
                    print("cleanbin - очистить корзину")
                    print("ip       - показать IP адрес")
                    print("ping     - проверка интернета")
                    print("sysinfo  - версия Windows")
                    print("tasklist - список процессов")
                    print("date     - текущее время")
                    print("shutdown - выключить ПК (таймер 60 сек)")
                    print("cancel   - отменить выключение")
                    print("\n--- FUN & TOOLS ---")
                    print("calc     - калькулятор")
                    print("matrix   - эффект матрицы")
                    print("komaru   - ???")
                    print("exit     - выход из консоли\n")
                
                elif command == "status":
                    print("\n--- СТАТУС СИСТЕМЫ ---")
                    print(f"Пользователь: {os.environ.get('USERNAME')}")
                    print(f"Система:      {platform.system()} {platform.release()}")
                    print(f"Версия:       {platform.version()}")
                    print(f"Процессор:    {platform.processor()}")
                    print(f"Архитектура:  {platform.machine()}")
                    print(f"\n[★] Скрытые очки: {self.hidden_points}\n")

                elif command == "cleanbin":
                    self.clean_recycle_bin()

                elif command == "ip":
                    print("\n--- ВАШ IP ---")
                    os.system("ipconfig | findstr IPv4")
                    print("")

                elif command == "ping":
                    print("\nПроверка связи с Google...")
                    os.system("ping google.com -n 4")

                elif command == "sysinfo":
                    os.system("systeminfo | findstr /B /C:\"OS Name\" /C:\"OS Version\"")

                elif command == "tasklist":
                    print("\nЗапущенные процессы (ТОП 10):")
                    # Вывод только названий, чтобы не захламлять
                    os.system("tasklist | findstr .exe")

                elif command == "date":
                    print(f"Сейчас: {time.ctime()}")

                elif command == "shutdown":
                    print("ВНИМАНИЕ: Компьютер выключится через 60 секунд!")
                    os.system("shutdown /s /t 60")
                    print("Введите 'cancel' для отмены.")

                elif command == "cancel":
                    os.system("shutdown /a")
                    print("Выключение отменено.")

                elif command == "calc":
                    print("Запуск калькулятора...")
                    subprocess.Popen("calc.exe")

                elif command == "matrix":
                    print("Wake up, Neo...")
                    time.sleep(1)
                    # Запускает отдельное окно с матрицей
                    os.system("start cmd /k \"color 0a && dir /s\"")

                elif command == "version":
                    print(f"Версия Tweaker: {self.version}")
                
                # Найти секцию с командой komaru и заменить её на эту логику:

                elif command == "komaru":
                    self.hidden_points += 1000
                    print(f"\n(>^.^<) Мяу! +1000 очков. Всего: {self.hidden_points}")
                    
                    # Проверка достижений
                    if self.hidden_points == 5000:
                        print("\n[!!!] ДОСТИЖЕНИЕ: 'Продвинутый пользователь'")
                        print(">>> Разблокирована команда: godmode")
                    
                    if self.hidden_points == 10000:
                        print("\n[!!!] ДОСТИЖЕНИЕ: 'Золотой Твикер'")
                        os.system('color 06') # Золотой цвет
                        print(">>> Консоль стала Золотой! Разблокирована команда: ultra_clean")

                    if self.hidden_points == 15000:
                        print("\n[!!!] ДОСТИЖЕНИЕ: 'МАСТЕР КОМАРУ'")
                        print(">>> Введите 'cat' чтобы увидеть истинное лицо Комару.")

                elif command == "godmode":
                    if self.hidden_points >= 5000:
                        print("\n--- GODMODE: SECRET SYSTEM INFO ---")
                        os.system("wmic os get InstallDate, SerialNumber")
                        os.system("wmic cpu get Name, NumberOfCores, MaxClockSpeed")
                    else:
                        print(f"Недостаточно очков! Нужно 5000 (у вас {self.hidden_points})")

                elif command == "ultra_clean":
                    if self.hidden_points >= 10000:
                        print("\n--- ГЛУБОКАЯ ОЧИСТКА (Ultra Clean) ---")
                        print("Очистка кэша обновлений Windows...")
                        # Это серьезная папка, работает только под админом
                        os.system("del /q /s /f C:\\Windows\\SoftwareDistribution\\Download\\*")
                        print("[OK] Глубокая очистка завершена.")
                    else:
                        print(f"Недостаточно очков! Нужно 10000 (у вас {self.hidden_points})")

                elif command == "cat":
                    if self.hidden_points >= 15000:
                        print(r"""
       安                    安
      安安                  安安
     安安安                安安安
    安安安安--------------安安安安
    |  _      ВЫ ОТКРЫЛИ      _  |
    | (O)    СЕКРЕТНУЮ       (O) |
    |        КОМАРУ-АРТ          |
    \__________  W  ____________/
               \___/
                        """)
                    else:
                        print("Слишком рано... собери 15000 очков.")
                        
                elif command == "exit":
                    print("Выход из режима консоли.")
                    break
                elif command == "":
                    pass
                else:
                    print(f"Неизвестная команда: '{command}'")
            except EOFError:
                break
            except Exception as e:
                print(f"Ошибка команды: {e}")

    def main_loop(self):
        while True:
            if msvcrt.kbhit():
                key = msvcrt.getch()
                if key == b'\t': # TAB
                    self.console_mode()
                elif key == b'\x1b': # ESC
                    print("\nВыход...")
                    time.sleep(0.5)
                    sys.exit()
            time.sleep(0.05)

if __name__ == "__main__":
    try:
        tweaker = WindowsTweaker()

        if not tweaker.is_admin():
            print("Попытка запуска от имени Администратора...")
            print("Сейчас откроется НОВОЕ окно. Это окно закроется через 3 секунды.")
            try:
                result = ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
                if result > 32:
                    time.sleep(3) 
                else:
                    print("\n[!] Ошибка: Вы отказали в правах администратора.")
                    input("Нажмите Enter, чтобы продолжить без прав...")
                    tweaker.optimize_system()
                    tweaker.main_loop()
            except Exception as e:
                print(f"Ошибка при перезапуске: {e}")
                input("Нажмите Enter...")
        else:
            tweaker.optimize_system()
            tweaker.main_loop()

    except Exception as e:
        print("\n\n" + "="*30)
        print("КРИТИЧЕСКАЯ ОШИБКА ПРОГРАММЫ")
        print("="*30)
        traceback.print_exc()
        print("="*30)
        input("\nНажмите Enter, чтобы закрыть программу...")