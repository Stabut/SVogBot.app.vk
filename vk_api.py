import os
import requests

# Ключи берём из переменных окружения, а не пишем прямо в код!
VK_APP_SECURE_KEY = os.getenv('VGMU3pRRjp1xLYbmJyeO')      # защищённый ключ приложения
VK_SERVICE_TOKEN = os.getenv('c8416bd3c8416bd3c8416bd378cb063b32cc841c8416bd3a37203b1c899b76d36320a12')        # сервисный ключ сообщества

API_VERSION = '5.199'
VK_API_URL = 'https://api.vk.com/method/'

def vk_request(method: str, params: dict, token: str = None):
    """Отправка запроса к VK API"""
    p = params.copy()
    p['v'] = API_VERSION
    if token:
        p['access_token'] = token
    resp = requests.post(VK_API_URL + method, data=p)
    return resp.json()

# Пример: отправить сообщение от имени сообщества пользователю
def send_message_to_user(user_id: int, message: str, community_id: int):
    # Для каждого сообщества у вас должен быть свой токен или один общий с правами на группы
    # Здесь для простоты используем VK_SERVICE_TOKEN (должен иметь право messages)
    result = vk_request(
        'messages.send',
        {
            'peer_id': user_id,
            'random_id': random.randint(1, 1_000_000_000),
            'message': message
        },
        token=VK_SERVICE_TOKEN   # <-- вот сюда подставляется сервисный ключ
    )
    return result
