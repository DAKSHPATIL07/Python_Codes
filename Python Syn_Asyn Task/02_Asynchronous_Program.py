import asyncio

async def task1():
    print("Task1 started")
    await asyncio.sleep(5)  # Wait for 5 seconds without blocking other tasks
    print("Task1 Finished")


async def task2():
    print("Task2 started")
    await asyncio.sleep(5)  # Allows other tasks to run during the wait
    print("Task2 Finished")


async def task3():
    print("Task3 started")
    await asyncio.sleep(5)  # Asynchronous sleep for 5 seconds
    print("Task3 Finished")


async def task4():
    print("Task4 started")
    await asyncio.sleep(5)  # Asynchronous sleep for 5 seconds
    print("Task4 Finished")


async def main():
    # Runs all four tasks concurrently
    await asyncio.gather(task1(),task2(),task3(),task4())


# Starts the asynchronous event loop and runs main()
asyncio.run(main())

