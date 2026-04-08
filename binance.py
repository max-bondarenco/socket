import asyncio
import json
import websockets
from mysocket import clients

async def stream_binance():
    uri = "wss://stream.binance.com:9443/ws/btcusdt@trade"

    while True:
        try:
            async with websockets.connect(uri) as ws:
                print("Connected to Binance")

                async for message in ws:
                    data = json.loads(message)

                    processed = {
                        "price": data["p"],
                        "quantity": data["q"]
                    }

                    if clients:
                        await asyncio.gather(*[
                            client.send(json.dumps(processed))
                            for client in clients
                        ])

        except Exception as e:
            print("Reconnect...", e)
            await asyncio.sleep(5)
