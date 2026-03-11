# tg_bot1
запустить бота у себя 

создание оброза:
```bash
docker build -t my_bot .
```
запуск контейнера(вместо 123456 укажите свой TOKEN)
```bash
docker run -d  -e TOKEN=123456 my_bot
```
