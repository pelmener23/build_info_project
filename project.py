# PJ11_gitinfo_07.py
# Студент №7

import subprocess
from datetime import datetime

def get_git_commit_hash():
    """Получает хэш последнего коммита из Git."""
    try:
        commit_hash = subprocess.check_output(['git', 'rev-parse', 'HEAD']).decode('utf-8').strip()
        return commit_hash
    except subprocess.CalledProcessError:
        return "Git commit не найден"

def get_git_commit_date():
    """Получает дату последнего коммита из Git."""
    try:
        commit_date = subprocess.check_output(['git', 'log', '-1', '--format=%cd']).decode('utf-8').strip()
        return commit_date
    except subprocess.CalledProcessError:
        return "Дата коммита не найдена"

def save_build_info():
    """Сохраняет информацию о сборке в файл build_info.txt."""
    commit_hash = get_git_commit_hash()
    commit_date = get_git_commit_date()
    build_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("build_info.txt", "w", encoding="utf-8") as file:
        file.write(f"Commit hash: {commit_hash}\n")
        file.write(f"Commit date: {commit_date}\n")
        file.write(f"Build time: {build_time}\n")
        file.write(f"Student ID: 7\n")

    print("Файл build_info.txt успешно обновлён.")

if __name__ == "__main__":
    save_build_info()