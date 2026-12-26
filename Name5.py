from pathlib import Path

def filter_ips(input_file_path, output_file_path, allowed_ips):
    counts = {}

    try:
        with open(input_file_path, "r", encoding="utf-8", errors="replace") as file:
            for line in file:
                parts = line.split()
                if parts and parts[0] in allowed_ips:
                    counts[parts[0]] = counts.get(parts[0], 0) + 1
    except FileNotFoundError:
        print(f"Помилка: файл {input_file_path} не знайдено.")
        return
    except IOError as error:
        print(f"Помилка читання файлу: {error}")
        return

    try:
        with open(output_file_path, "w", encoding="utf-8") as file:
            for ip, count in counts.items():
                file.write(f"{ip} - {count}\n")
    except IOError as error:
        print(f"Помилка запису у файл: {error}")
        return

    print(f"Результат записано у файл {output_file_path}")

allowed_ips = ["192.168.1.1", "192.168.1.2", "10.0.0.5"]
folder = Path(__file__).parent

filter_ips(folder / "access.log", folder / "result.txt", allowed_ips)