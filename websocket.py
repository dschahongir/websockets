import asyncio
import websockets

async def connect_and_send():
    # Connect to the server URL
    url = "ws://localhost:8764"
    try:
        async with websockets.connect(url) as websocket:
            message_to_send = "Hello, World!"
            print(f"Sending: {message_to_send}")
            await websocket.send(message_to_send)

            response = await websocket.recv()
            print(f"Received from server: {response}")

    except ConnectionRefusedError:
        print("Connection failed. Make sure the server is running.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(connect_and_send())
