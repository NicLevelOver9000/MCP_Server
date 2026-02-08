import asyncio
from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport


async def main():
    transport = StreamableHttpTransport("http://127.0.0.1:8080/mcp")
    client = Client(transport)

    async with client:
        tools = await client.list_tools()
        print("Tools:", [t.name for t in tools])

        result = await client.call_tool(
            "say_hello",
            {"name": "Angsu"}
        )
        print(result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
