
import schedule
import time
import requests
from config import settings
API_URL = settings.api_url

def send_notifications(): 
    try:
        response = requests.get(f"{API_URL}/notifications/managers")
        if response.status_code != 200:
            print(f"[!] Ошибка получения данных: {response.status_code}")
            return
        managers = response.json()
        for manager in managers:
            if manager['new_responses_count'] > 0:
                send_email(
                    manager['username'],
                    manager['email'],
                    manager['new_responses_count']
                )
    except Exception as e:
        print(f"[!] Ошибка: {e}")

def send_email(name, email, count):
    """Формирование и 'отправка' письма (вывод в консоль)"""
    message = f"""
    ================================================
    Кому: {email}
    Тема: Новые отклики на ваши вакансии
    
    Здравствуйте, {name}!
    
    У вас {count} новых откликов, требующих обработки.
    ================================================
    """
    print(message)


def main():
    schedule.every().day.at("08:00").do(send_notifications)
    while True:
        schedule.run_pending()
        time.sleep(30)  # Проверяем каждые 30 секунд

if __name__ == "__main__":
    main()