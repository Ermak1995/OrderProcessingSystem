import json

from kafka import KafkaConsumer

consumer = KafkaConsumer('orders', group_id='payment-service')
for msg in consumer:
    try:
        order = json.loads(msg.value.decode("utf-8"))
        # print(order)
        print(f"Order {order['order_id']} paid successfully")
    except Exception as e:
        print(f'Ошибка: {e}')