# MCP (Model Context Protocol) - Python Example

A simple, practical example of the Model Context Protocol implementation in Python.

## What is MCP?

The Model Context Protocol (MCP) is a standardized protocol that enables AI models to interact with external tools, resources, and systems safely and effectively. It allows you to:

- Define custom tools that models can use
- Expose data resources to models
- Build AI-powered applications with extended capabilities

## Project Structure

```
mcp-example/
├── mcp_calculator_server.py   # MCP server implementation
├── mcp_client_example.py       # MCP client demonstration
├── mcp_advanced_server.py     # Server with tools + resources
├── mcp_advanced_client.py      # Advanced client demo
├── README.md                   # This file
├── MCP_GUIDE.md                # Architecture & concepts guide
├── QUICKSTART.md               # Quick reference
└── requirements.txt            # Dependencies
```

## Files Explained

### `mcp_calculator_server.py`

A simple MCP server that exposes calculator tools:

- **add**: Add two numbers
- **subtract**: Subtract two numbers
- **multiply**: Multiply two numbers
- **divide**: Divide two numbers

**How it works:**

1. Reads JSON requests from stdin
2. Processes the request (list tools or call a tool)
3. Returns JSON response to stdout

### `mcp_client_example.py`

Demonstrates how to interact with an MCP server:

1. Starts the server as a subprocess
2. Lists available tools
3. Calls various tools with arguments
4. Handles responses

## Installation & Usage

### Prerequisites

- Python 3.8+

### Run the Example

**Option 1: Run the demo client**

```bash
python mcp_client_example.py
```

This will:

1. Start the MCP server
2. List all available tools
3. Execute several calculator operations
4. Display results

**Option 2: Run server manually**

Terminal 1 (Start the server):

```bash
python mcp_calculator_server.py
```

Terminal 2 (Send requests):

```bash
# Send a request via stdin
echo '{"method": "tools/list"}' | python mcp_calculator_server.py
```

## MCP Protocol Format

### Request Format

```json
{
  "method": "tools/list" or "tools/call",
  "params": {
    "name": "tool_name",        // for tools/call only
    "arguments": { /* args */ }  // for tools/call only
  }
}
```

### Tool Listing Response

```json
{
  "tools": [
    {
      "name": "add",
      "description": "Add two numbers",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": { "type": "number" },
          "b": { "type": "number" }
        },
        "required": ["a", "b"]
      }
    }
  ]
}
```

### Tool Call Response

```json
{
  "status": "success",
  "result": 15
}
```

## Key MCP Concepts

### 1. Tools (Functions)

**What are they?**
Tools are functions/capabilities that the MCP server exposes to AI models.

**Example:**

```python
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
}
```

**How the model uses it:**

1. Server advertises the `add` tool with its schema
2. Model requests to use it: `"call_tool(add, {a: 5, b: 3})"`
3. Server executes and returns result: `{status: "success", result: 8}`

### 2. Resources

**What are they?**
Resources are pieces of data/context that the server makes available to the model.

**Example:**

```python
"languages": {
    "description": "List of programming languages",
    "uri": "resource://languages",
    "mimeType": "application/json"
}
```

**How the model uses it:**

1. Server advertises resource with URI
2. Model requests: `"read_resource(resource://languages)"`
3. Server returns the data

## Extending the Example

### Add a New Calculator Tool

```python
# In SimpleMCPServer.tools dict:
"power": {
    "description": "Raise a number to a power",
    "inputSchema": {
        "type": "object",
        "properties": {
            "base": {"type": "number"},
            "exponent": {"type": "number"}
        },
        "required": ["base", "exponent"]
    }
}

# In execute_tool method:
elif tool_name == "power":
    result = arguments["base"] ** arguments["exponent"]
    return {"status": "success", "result": result}
```

### Add File Reading Tool

```python
"read_file": {
    "description": "Read contents of a file",
    "inputSchema": {
        "type": "object",
        "properties": {
            "path": {"type": "string"}
        },
        "required": ["path"]
    }
}

# In execute_tool:
elif tool_name == "read_file":
    try:
        with open(arguments["path"], "r") as f:
            content = f.read()
        return {"status": "success", "result": content}
    except Exception as e:
        return {"status": "error", "error": str(e)}
```

## Example Output

```
Starting MCP Server...

1. Listing available tools:
{
  "tools": [
    {
      "name": "add",
      "description": "Add two numbers",
      ...
    },
    ...
  ]
}

2. Calling tools:

   add(10, 5) = {'status': 'success', 'result': 15}
   subtract(10, 3) = {'status': 'success', 'result': 7}
   multiply(7, 6) = {'status': 'success', 'result': 42}
   divide(20, 4) = {'status': 'success', 'result': 5.0}
   divide(10, 0) = {'status': 'error', 'error': 'Division by zero'}

MCP Server closed.
```

## Use Cases

1. **AI-Powered Applications**: Give LLMs access to custom tools
2. **Data Integration**: Expose databases as tools
3. **System Automation**: Create CLI wrappers for complex operations
4. **Knowledge Bases**: Provide semantic search or document retrieval
5. **Real-time Analytics**: Expose metrics and monitoring tools

## Real-World Example

An AI assistant could use MCP to:

- Query a database tool to get user information
- Call an email tool to send notifications
- Access a file system tool to retrieve documents
- Execute a weather tool to get forecast data

All without the AI model needing direct access to these systems!

## Resources

- [Anthropic MCP Documentation](https://modelcontextprotocol.io)
- [MCP Specification](https://spec.modelcontextprotocol.io)
- [Official MCP Examples](https://github.com/modelcontextprotocol/servers)

## Notes

- This is a simplified implementation for learning
- Production servers should add authentication, error handling, and logging
- MCP can also expose resources (data) in addition to tools
- Consider using official MCP libraries for production use
