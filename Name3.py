import re

def analyze_log_file(log_file_path):
    status_counts = {}
    pattern = re.compile(r'"[^"]*"\s+(\d{3})(?:\s|$)')

    try:
        with open(log_file_path, "r", encoding="utf-8", errors="replace") as file:
            for line in file:
                match = pattern.search(line)
                if match:
                    code = int(match.group(1))
                    status_counts[code] = status_counts.get(code, 0) + 1

    except FileNotFoundError:
        print(f"Помилка: файл '{log_file_path}' не знайдено.")

    except IOError as error:
        print(f"Помилка читання файлу: {error}")

    return status_counts

if __name__ == "__main__":
    result = analyze_log_file("apache_logs.txt")
    print("Результати аналізу:")
    print(result)