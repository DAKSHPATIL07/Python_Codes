# Synchronous programming

def task1():
    print("Task 1 Started")
    print("Task 1 Completed")


def task2():
    print("Task 2 Started")
    print("Task 2 Completed")


# Execute tasks one after another (task2 waits until task1 finishes)
task1()
task2()

