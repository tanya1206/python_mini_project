tasks = []

while True:
    print("\n📋 To-do list")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete")
    print("4. Exit")
    
    choice = input("Enter choice:")
    
    if choice == "1":
        task = input("Enter task:")
        tasks.append(task)
        print("✅Task added!")
        
    elif choice == "2":
        print("\n Your tasks:")
        if len(tasks) == 0:
            print("No task yet.")
        else: 
            for i, task in enumerate(tasks, start = 1):
                print(f"{i}, {task}")
                
    elif choice == "3":
        num = int(input("Enter task number to delete: "))
        if 0 < num <= len(tasks):
            tasks.pop(num-1)
            print("🗑️ Task deleted")
        
    elif choice == "4":
        print("👋 Goodbye!")
        break
    
    else:
        print("❌ Invalid choice")