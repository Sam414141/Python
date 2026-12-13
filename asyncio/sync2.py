# import asyncio

# async def func2(name):
#     print("Hello 1 in function 2",name)
#     await asyncio.sleep(3)
#     print("Hello 2 in function 2",name)

# async def func1(name):
#     print("Hello 1 in function 1",name)
#     await func2(name)
#     print("Hello 2 in function 1",name)
    
# async def main():
#     # await func1("KRishhhhh")
#     # await func1("Prathaaam")
#     await asyncio.gather(func1("Krishna"),func1("Anis"))

# asyncio.run(main())
    
import asyncio
async def task1():
    print("T1 Start")
    await asyncio.sleep(3)
    print("T1 End")
async def task2():
    print("T2 Start")
    await asyncio.sleep(2)
    print("T2 End")
    
async def main():
    await asyncio.gather(task1(),task2())
    # await task1()
    # await task2()
    
    

asyncio.run(main())    
    