import pytest
import time
import asyncio
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_endpoint_latency(client: AsyncClient):
    # Perform a series of quick API calls and verify timing is low (e.g. < 150ms)
    start_time = time.perf_counter()
    
    tasks = [client.get("/health") for _ in range(10)]
    responses = await asyncio.gather(*tasks)
    
    end_time = time.perf_counter()
    total_duration = end_time - start_time
    average_latency = total_duration / len(responses)
    
    assert all(r.status_code == 200 for r in responses)
    # Average latency should be very small since these are in-memory mock requests
    assert average_latency < 0.15, f"Avg latency too high: {average_latency}s"
    print(f"\nAverage Mock Response Latency: {average_latency * 1000:.2f}ms")
