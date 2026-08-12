from app.pipeline import  create_hr_agent_with_tools, ask_hr_agent

def main():
    print("Building the HR Policy Assistant...")
    agent=create_hr_agent_with_tools()
    print("HR Policy Assistant is ready! You can ask questions about the company's policies and procedures.")

    while True:
        query=input("\nEnter your question (or type 'exit' to quit): ")
        if query.lower()=='exit':
            print("Exiting the HR Policy Assistant. Goodbye!")
            break
        response=ask_hr_agent(agent,query)
        print("="*100)
        print(f"\nAnswer: {response}")

if __name__=="__main__":
    main()