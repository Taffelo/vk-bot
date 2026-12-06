import os
import time
import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType
from vk_api.utils import get_random_id

TOKEN = os.environ.get("vk1.a.Jz-PaLpS_Gu3-ZWFJO-MYENGOC7_eYlTpG4yewh9bFfDq_A7jYN3sjr4t4EQUJc3ytWCgS1VQTpTuuv-vHMWhQOf_0G7doOPUuf5y27GsJ7wktqyb0UfCrSH2ryCuWRgbT3NMaAkMVY-M8Fs4HwUH2T-WcEK9WVmJ7OIFp8OSJafDZaxHKmWoDNAYfHbX-7J-EUAXzLiHiBsGqVAprLBjA")

if not TOKEN:
    raise ValueError("Не задан токен VK_TOKEN в переменных окружения!")

vk_session = vk_api.VkApi(token=TOKEN)
vk = vk_session.get_api()

group_info = vk.groups.getById()
if isinstance(group_info, dict) and "groups" in group_info:
    group_id = group_info["groups"][0]["id"]
else:
    group_id = group_info[0]["id"]

print(f"Бот запущен для группы ID: {group_id}")

while True:
    try:
        longpoll = VkBotLongPoll(vk_session, group_id)
        for event in longpoll.listen():
            if event.type == VkBotEventType.MESSAGE_NEW:
                msg = event.obj.message
                text = msg.get("text", "").strip().lower()

                if text == "/привет":
                    vk.messages.send(
                        peer_id=msg["peer_id"],
                        message="Привет! Я работаю 24/7.",
                        random_id=get_random_id()
                    )
    except Exception as e:
        print(f"Ошибка соединения: {e}. Перезапуск через 5 секунд...")
        time.sleep(5)
