import json

from kafka import KafkaConsumer

MAX_RETRIES = 3
consumer = KafkaConsumer('orders', group_id='notification-service')

for msg in consumer:
    for attempt in range(MAX_RETRIES):
        try:
            order = json.loads(msg.value.decode("utf-8"))
            # print(order)
            print(f"Email sent to user {order['user_id']} for order {order['order_id']}")
        except Exception as e:
            print(f'Ошибка: {e}')