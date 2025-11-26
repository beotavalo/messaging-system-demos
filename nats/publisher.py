import asyncio
from nats.aio.client import Client as NATS

async def run():
    nc = NATS()
    await nc.connect("127.0.0.1:4222")

    for i in range(5):
        msg = f"Hola mundo #{i}"
        await nc.publish("updates", msg.encode())
        print(f"[PUB] Enviado: {msg}")

    await nc.drain()

if __name__ == "__main__":
    asyncio.run(run())
