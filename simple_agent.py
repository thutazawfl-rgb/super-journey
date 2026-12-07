class SimpleAgent:
    def __init__(self, name):
        self.name = name
        self.takes = []

    def plan_and_act(self, tasks):
        print(f"🤖 {self.name} is starting...")

        for task in tasks:
            print(f"   📝 Step: {task}")
            self.organize_file(task)

        return True

    def organize_file(self, file_name):
        try:
            with open(f'./files/{file_name}', 'r') as f:
                f.read()
                print(f"   ✅ Read file: {file_name}")
                return True
        except FileNotFoundError:
            print(f"   ⚠️ Warning: File not found: {file_name}")
            return False


if __name__ == "__main__":
    agent = SimpleAgent(name="AI Assistant")
    tasks_to_do = ["Organize my data", "Log errors", "Update report"]

    print("🚀 Starting mission...")
    result = agent.plan_and_act(tasks_to_do)
    print(f"\n✅ Result: {result}")
