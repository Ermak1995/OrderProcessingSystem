from kafka import KafkaConsumer
consumer = KafkaConsumer('orders')
for msg in consumer:
    print(msg)