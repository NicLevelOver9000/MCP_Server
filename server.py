from mcp.server.fastmcp import FastMCP
import httpx

# Create MCP server
server = FastMCP("basic-mcp-server", port=8080)

# --- Tools ---


@server.tool()
async def say_hello(name: str) -> str:
    """Greet the user by name."""
    return f"Hello, {name} 👋"


@server.tool()
async def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b


@server.tool()
async def get_climate(lat: float, lon: float) -> dict:
    """Get current weather data for a given latitude and longitude using the Open-Meteo API."""
    async with httpx.AsyncClient(timeout=10) as client:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "current_weather": True
        }
        response = await client.get(
            url,
            params=params,
        )
        weather_data = response.json()
        current = weather_data["current_weather"]

        return {
            "temperature_c": current["temperature"],
            "windspeed_kmh": current["windspeed"],
            "weather_code": current["weathercode"]
        }


@server.tool()
async def currency_exchange(amt: int, base: str, target: str) -> dict:
    """Get currency exchange rate for a given base and target currency using the ExchangeRate-API."""
    async with httpx.AsyncClient(timeout=10) as client:
        url = "https://api.frankfurter.app/latest"
        params = {
            "amount": amt,
            "from": base,
            "to": target
        }
        response = await client.get(
            url,
            params=params,
        )
        currency_data = response.json()
        current = currency_data["rates"]

        return {
            "base": base.upper(),
            "target": target.upper(),
            "converted amount": current[target.upper()]
        }


@server.resource("mcp://weather_codes")
async def weather_codes() -> dict:
    return {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        61: "Light rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Light snow",
        73: "Moderate snow",
        75: "Heavy snow",
        95: "Thunderstorm"
    }

    # FastAPI app (important)
if __name__ == "__main__":
    server.run(transport="sse")
