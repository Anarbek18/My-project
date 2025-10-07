from confluent_kafka import Producer

conf = {
    # для staging или prod указываем свой bootstrap
    'bootstrap.servers': 'kafka-bootstrap-staging.kksd.kz:443',
    'security.protocol': 'SSL',   # так как брокер работает через TLS
    'client.id': 'python-producer'
}

producer = Producer(conf)


def delivery_report(err, msg):
    if err is not None:
        print(f"Ошибка доставки: {err}")
    else:
        print(f"Сообщение отправлено в {msg.topic()} [{msg.partition()}] offset {msg.offset()}")


# пример отправки
producer.produce(
    topic='test-topic',
    key='test-key',
    value='Привет, Kafka!'
)

# ждем, пока все сообщения отправятся
producer.flush()
