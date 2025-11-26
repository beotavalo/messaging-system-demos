## NATS + Python Demo

### Basic Publisher and Subscriber Example Using uv and Docker

This guide demonstrates how to run a lightweight NATS message broker using Docker and how to implement a simple Python publisher and subscriber using the nats-py client. The documentation is designed for beginner to junior-advanced engineers.

1. Requirements

Ensure the following tools are installed:

- Docker

- Python 3.10 or higher

- uv (Python package/environment manager)

If you need to install uv:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Running the NATS Server with Docker

Start a local NATS server using Docker:

```bash
docker run -p 4222:4222 nats
```

This makes NATS available at:

```
nats://127.0.0.1:4222
```

3. Project Structure

A simple project layout:

```
nats-demo/
│
├── subscriber.py
├── publisher.py
├── pyproject.toml
└── README.md
```

4. Creating the Python Environment with uv

Create a minimal pyproject.toml file:
```toml
[project]
name = "nats-demo"
version = "0.1.0"
dependencies = ["nats-py"]
```

Install dependencies:
```bash
uv sync
```


This sets up the virtual environment and installs the NATS Python client.

5. Subscriber Example (subscriber.py)

```python
import asyncio
from nats.aio.client import Client as NATS

async def run():
    nc = NATS()

    await nc.connect("127.0.0.1:4222")

    async def handler(msg):
        print(f"[SUB] Message received on '{msg.subject}': {msg.data.decode()}")

    await nc.subscribe("updates", cb=handler)

    print("Subscriber listening on 'updates'. Press Ctrl+C to exit.")

    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("Shutting down...")
        await nc.drain()

if __name__ == "__main__":
    asyncio.run(run())
```

6. Publisher Example (publisher.py)

```python
import asyncio
from nats.aio.client import Client as NATS

async def run():
    nc = NATS()
    await nc.connect("127.0.0.1:4222")

    for i in range(5):
        msg = f"Hello from publisher #{i}"
        await nc.publish("updates", msg.encode())
        print(f"[PUB] Sent: {msg}")

    await nc.drain()

if __name__ == "__main__":
    asyncio.run(run())

```

7. Running the Components with uv
7.1. Start the Subscriber
```bash
uv run subscriber.py
```


Expected output:

```ngix
Subscriber listening on 'updates'.
```

7.2. Start the Publisher

Open a second terminal and run:

```bash
uv run publisher.py
```


Expected output:

```csharp
[PUB] Sent: Hello from publisher #0
[PUB] Sent: Hello from publisher #1
...
```

7.3. Verify Messages on the Subscriber

The subscriber terminal should print something like:

```csharp
[SUB] Message received on 'updates': Hello from publisher #0
[SUB] Message received on 'updates': Hello from publisher #1
...
```
8. Summary

This example demonstrates:

- How to run a NATS server using Docker

- How to use Python (`nats-py`) to publish and subscribe to messages

- How to manage the environment and run code using uv

- How to structure a minimal messaging project

This sets the foundation for more advanced topics such as:

- JetStream (message persistence and durable consumers)

- Event-driven microservice architectures

- Worker queue patterns

- Integration with FastAPI or other frameworks

- Docker Compose multi-service development setups

