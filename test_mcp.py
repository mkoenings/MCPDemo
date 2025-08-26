from modelcontextprotocol import Client

async def main():
    # Create an MCP client
    client = Client()
    
    # Query all tasks
    result = await client.query("List all tasks")
    print("Tasks found:")
    print(result.text)

    # Query high priority tasks
    result = await client.query("What are the high priority tasks?")
    print("\nHigh priority tasks:")
    print(result.text)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
