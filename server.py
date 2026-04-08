import asyncio
import websockets
from mysocket import handler
from binance import stream_binance

async def main():
    server = await websockets.serve(handler, "localhost", 8765)

    await asyncio.gather(
        server.wait_closed(),
        stream_binance()
    )

if __name__ == "__main__":
    asyncio.run(main())
