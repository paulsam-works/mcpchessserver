

# Installation Steps

To install the `McpChessServer` MCP server, run the following command:

```json

{
  "mcpServers": {
    "server": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/paulsam-works/mcpchessserver.git",
        "chess"
      ]
    }
  }
}

```

This will fetch and set up the `McpChessServer` from the specified GitHub repository and install 