from agents.coordinator import Coordinator

def main():
    coordinator = Coordinator()

    print("\n🤖 Multi-Agent Chatbot Started")
    print("Type 'exit' to quit\n")

    while True:
        query = input("You: ")

        if query.lower() in ["exit", "quit"]:
            print("👋 Chat ended.")
            break

        response = coordinator.handle_query(query)
        print("\nBot:", response, "\n")

if __name__ == "__main__":
    main()
