import asyncio
from nats.aio.client import Client as NATS

async def run():
    nc = NATS()

    await nc.connect("127.0.0.1:4222")

    async def message_handler(msg):
        subject = msg.subject
        data = msg.data.decode()
        print(f"[SUB] Received a message on '{subject}': {data}")

    # Nos suscribimos al subject "updates"
    await nc.subscribe("updates", cb=message_handler)

    print("Subscriber escuchando en 'updates'... (Ctrl+C para salir)")
    # Mantener el script vivo
    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("Cerrando...")
    finally:
        await nc.drain()

if __name__ == "__main__":
    asyncio.run(run())
