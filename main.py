class MessageBroker:
    def __init__(self):
        self.subscribers = {}
        self.publisher = {}

    def subscribe(self, topic, callback):
        if topic not in self.subscribers:
            self.subscribers[topic] = []
        self.subscribers[topic].append(callback)

    def unsubscribe(self, topic, callback):
        if topic in self.subscribers:
            self.subscribers[topic].remove(callback)

    def publish(self, topic, message):
        if topic in self.subscribers:
            for callback in self.subscribers[topic]:
                callback(message)

    def add_publisher(self, name, callback):
        self.publisher[name] = callback

    def remove_publisher(self, name):
        if name in self.publisher:
            del self.publisher[name]

    def list_publishers(self):
        return list(self.publisher.keys())

    def list_subscribers(self, topic):
        if topic in self.subscribers:
            return self.subscribers[topic]
        else:
            return []

class Publisher:
    def __init__(self, name, broker):
        self.name = name
        self.broker = broker
        self.broker.add_publisher(self.name, self.send_message)

    def send_message(self, topic, message):
        self.broker.publish(topic, message)

class Subscriber:
    def __init__(self, name, broker):
        self.name = name
        self.broker = broker

    def receive_message(self, message):
        print(f"{self.name} received: {message}")

    def subscribe(self, topic):
        self.broker.subscribe(topic, self.receive_message)

    def unsubscribe(self, topic):
        self.broker.unsubscribe(topic, self.receive_message)

broker = MessageBroker()
publisher = Publisher("Publisher1", broker)
subscriber = Subscriber("Subscriber1", broker)
subscriber.subscribe("Topic1")
publisher.send_message("Topic1", "Hello, world!")
broker.remove_publisher("Publisher1")
broker.list_publishers()
broker.list_subscribers("Topic1")