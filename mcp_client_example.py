"""
Simple MCP Client Example
Demonstrates how to communicate with an MCP server
"""

import json
import subprocess
import sys


class MCPClient:
    """Basic MCP client"""
    
    def __init__(self, server_command: list):
        """
        Initialize client with server process
        
        Args:
            server_command: List of command and arguments to start server
                          e.g., ["python", "mcp_calculator_server.py"]
        """
        self.process = subprocess.Popen(
            server_command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
    
    def send_request(self, method: str, params: dict = None) -> dict:
        """Send a request to the MCP server and get response"""
        request = {
            "method": method,
            "params": params or {}
        }
        
        # Send request
        self.process.stdin.write(json.dumps(request) + "\n")
        self.process.stdin.flush()
        
        # Read response
        response_line = self.process.stdout.readline()
        return json.loads(response_line)
    
    def list_tools(self) -> dict:
        """List all available tools"""
        return self.send_request("tools/list")
    
    def call_tool(self, tool_name: str, arguments: dict) -> dict:
        """Call a specific tool"""
        return self.send_request("tools/call", {
            "name": tool_name,
            "arguments": arguments
        })
    
    def close(self):
        """Close the server process"""
        self.process.stdin.close()
        self.process.wait()


def main():
    """Demo: Create client, list tools, and perform calculations"""
    
    # Start the MCP server
    print("Starting MCP Server...")
    client = MCPClient(["python", "mcp_calculator_server.py"])
    
    try:
        # List available tools
        print("\n1. Listing available tools:")
        tools = client.list_tools()
        print(json.dumps(tools, indent=2))
        
        # Call some tools
        print("\n2. Calling tools:")
        
        # Addition
        result = client.call_tool("add", {"a": 10, "b": 5})
        print(f"\n   add(10, 5) = {result}")
        
        # Subtraction
        result = client.call_tool("subtract", {"a": 10, "b": 3})
        print(f"   subtract(10, 3) = {result}")
        
        # Multiplication
        result = client.call_tool("multiply", {"a": 7, "b": 6})
        print(f"   multiply(7, 6) = {result}")
        
        # Division
        result = client.call_tool("divide", {"a": 20, "b": 4})
        print(f"   divide(20, 4) = {result}")
        
        # Division by zero (error handling)
        result = client.call_tool("divide", {"a": 10, "b": 0})
        print(f"   divide(10, 0) = {result}")
        
    finally:
        client.close()
        print("\nMCP Server closed.")


if __name__ == "__main__":
    main()