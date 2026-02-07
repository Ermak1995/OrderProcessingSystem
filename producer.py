import json

from fastapi import FastAPI
from kafka import KafkaProducer
from schemas import OrderCreateSchema

producer = KafkaProducer(bootstrap_servers='localhost:9092')

app = FastAPI()

@app.post('/orders/create')
def create_order(order: OrderCreateSchema):
    try:
        order_id = str(order.order_id)
        payload = json.dumps(order.model_dump())
        producer.send(topic='orders', value=payload.encode('utf-8'), key=order_id.encode('utf-8'))
        return {'status': 'OK'}
    except Exception as e:
        return {'Error': f'Oops, {e}'}