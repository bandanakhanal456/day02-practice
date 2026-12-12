tasks = []
 
tasks.append(input("Task 1: "))
tasks.append(input("Task 2: "))
tasks.append(input("Task 3: "))
 
print(tasks)
print(f"You have {len(tasks)} tasks")
print(f"First job: {tasks[0]}")
 
# Your turn: remove a task by number
number = int(input ("Enter the task number to remove:"))

# number = int(input("Done with task: "))
number =int(input("done with tasks:") )
done = tasks.pop(number - 1)

print(f"Completed tasks: {done}")
print(f"Remaining tasks:", tasks)
print(f"You have{len(tasks)}tasks left")




