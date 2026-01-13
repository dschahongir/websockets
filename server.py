import asyncio
import websockets

async def echo(websocket):
    async for message in websocket:
        print(f"Получено от клиента: {message}")
        await websocket.send(f"Эхо от сервера: {message}")

async def main():
    server = await websockets.serve(echo, "localhost", 8764)
    print("Сервер запущен на ws://localhost:8764")
    await server.wait_closed()

if __name__ == "__main__":
    asyncio.run(main())