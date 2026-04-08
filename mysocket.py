clients = set()

async def register(websocket):
    clients.add(websocket)
    print("Client connected")

async def unregister(websocket):
    clients.remove(websocket)
    print("Client disconnected")

async def handler(websocket):
    await register(websocket)

    try:
        async for _ in websocket:
            pass
    finally:
        await unregister(websocket)
