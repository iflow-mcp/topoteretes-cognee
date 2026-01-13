#!/usr/bin/env python3
import asyncio
import json
import sys

async def test_mcp():
    proc = await asyncio.create_subprocess_exec(
        sys.executable, "src/server.py", "--no-migration",
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
        cwd="/Users/liuzhi/Desktop/notest-l1/data/topoteretes-cognee/cognee-mcp"
    )
    
    # Initialize
    init_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "clientInfo": {"name": "test", "version": "1.0.0"}
        }
    }
    proc.stdin.write((json.dumps(init_request) + "\n").encode())
    await proc.stdin.drain()
    
    # Read init response
    response_line = await asyncio.wait_for(proc.stdout.readline(), timeout=30)
    print(f"Init response: {response_line.decode().strip()}")
    
    # Send initialized notification
    initialized = {"jsonrpc": "2.0", "method": "notifications/initialized"}
    proc.stdin.write((json.dumps(initialized) + "\n").encode())
    await proc.stdin.drain()
    
    # List tools
    list_request = {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}
    proc.stdin.write((json.dumps(list_request) + "\n").encode())
    await proc.stdin.drain()
    
    # Read tools response
    response_line = await asyncio.wait_for(proc.stdout.readline(), timeout=30)
    print(f"Tools response: {response_line.decode().strip()}")
    
    proc.terminate()
    await proc.wait()

if __name__ == "__main__":
    asyncio.run(test_mcp())