from confluent_kafka import Producer

producer_conf = {
    'bootstrap.servers': 'kafka-bootstrap-staging.kksd.kz:443',  # staging
    # 'bootstrap.servers': 'kafka-bootstrap-prod.kksd.kz:443',   # prod
    'security.protocol': 'SASL_SSL',
    'sasl.mechanisms': 'SCRAM-SHA-512',     # или 'PLAIN' (уточнить у DevOps)
    'sasl.username': 'kafkauser',
    'sasl.password': 'QzKc0zkE2KkPm7ONhWF2a6c2eTDlPbID',
    'client.id': 'python-producer'
}

producer = Producer(producer_conf)

def delivery_report(err, msg):
    if err is not None:
        print(f"❌ Ошибка доставки: {err}")
    else:
        print(f"✅ Отправлено в {msg.topic()} [{msg.partition()}] offset {msg.offset()}")

producer.produce(
    topic="test-topic",   # замени на реальный топик
    key="key1",
    value="Привет, Kafka через VPN!",
    callback=delivery_report
)

producer.flush()