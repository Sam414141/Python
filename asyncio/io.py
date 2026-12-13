import asyncio
async def upi():
    print("1 . UPI opened...")
    await asyncio.sleep(2)
    print("1 . Doing payment...")
    await payment()
    print("1 . pyment done ")
    print("1 . closing app")
    
async def payment():
    print("1 . Entering pin ")
    print("1 . Processing payment...")
    await asyncio.sleep(3)
    print("1 . Payment success")
    
async def game():
    print("2 . opening game")
    await asyncio.sleep(3)
    print("2 . game opened")
    await asyncio.sleep(5)
    print("2 . Closing game ")
    print("2 . Game Closed ")
    
async def main():
    await asyncio.gather(upi(),game())
    
asyncio.run()