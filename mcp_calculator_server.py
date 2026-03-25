"""
Simple MCP Server Example - Calculator Tools
A basic MCP server that exposes calculator functions as tools.
"""

import json
from typing import Any
import sys
import logging

# Configure logging
logging.basicConfig(level=logging.ERROR, stream=sys.stderr)

class SimpleMCPServer:
    """Basic MCP server implementation"""
    
    def __init__(self):
        self.tools = {
            "add": {
                "description": "Add two numbers",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "a": {"type": "number", "description": "First number"},
                        "b": {"type": "number", "description": "Second number"}
                    },
                    "required": ["a", "b"]
                }
            },
            "subtract": {
                "description": "Subtract two numbers",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "a": {"type": "number", "description": "First number"},
                        "b": {"type": "number", "description": "Second number"}
                    },
                    "required": ["a", "b"]
                }
            },
            "multiply": {
                "description": "Multiply two numbers",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "a": {"type": "number", "description": "First number"},
                        "b": {"type": "number", "description": "Second number"}
                    },
                    "required": ["a", "b"]
                }
            },
            "divide": {
                "description": "Divide two numbers",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "a": {"type": "number", "description": "Numerator"},
                        "b": {"type": "number", "description": "Denominator"}
                    },
                    "required": ["a", "b"]
                }
            }
        }
    
    def list_tools(self):
        """Return list of available tools"""
        return {
            "tools": [
                {
                    "name": name,
                    "description": tool["description"],
                    "inputSchema": tool["inputSchema"]
                }
                for name, tool in self.tools.items()
            ]
        }
    
    def execute_tool(self, tool_name: str, arguments: dict) -> dict:
        """Execute a tool with given arguments"""
        
        if tool_name == "add":
            result = arguments["a"] + arguments["b"]
            return {"status": "success", "result": result}
        
        elif tool_name == "subtract":
            result = arguments["a"] - arguments["b"]
            return {"status": "success", "result": result}
        
        elif tool_name == "multiply":
            result = arguments["a"] * arguments["b"]
            return {"status": "success", "result": result}
        
        elif tool_name == "divide":
            if arguments["b"] == 0:
                return {"status": "error", "error": "Division by zero"}
            result = arguments["a"] / arguments["b"]
            return {"status": "success", "result": result}
        
        else:
            return {"status": "error", "error": f"Unknown tool: {tool_name}"}
    
    def handle_request(self, request: dict) -> dict:
        """Handle incoming MCP requests"""
        method = request.get("method")
        
        if method == "tools/list":
            return self.list_tools()
        
        elif method == "tools/call":
            tool_name = request.get("params", {}).get("name")
            arguments = request.get("params", {}).get("arguments", {})
            return self.execute_tool(tool_name, arguments)
        
        else:
            return {"error": f"Unknown method: {method}"}


def main():
    """Main function - read requests from stdin and send responses to stdout"""
    server = SimpleMCPServer()
    
    try:
        while True:
            # Read request from stdin
            line = sys.stdin.readline()
            if not line:
                break
            
            request = json.loads(line)
            response = server.handle_request(request)
            
            # Send response to stdout
            print(json.dumps(response))
            sys.stdout.flush()
    
    except Exception as e:
        error_response = {"error": str(e)}
        print(json.dumps(error_response))
        sys.stdout.flush()


if __name__ == "__main__":
    main()