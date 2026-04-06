import os 
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv()

VAULT_PATH = Path(os.getenv("USER_VAULT_PATH"))

mcp = FastMCP(
    name="obsidian-vault-mcp",
    description="Obsidian Vault MCP",
    version="1.0.0",
    api_version="1.0.0",
    
)

@mcp.tool()
def read_note(note_name: str) -> str:
    note_path = VAULT_PATH / f"{note_name}.md"
    if note_path.exists():
        return note_path.read_text()
    else:
        return f"Note '{note_name}' not found."


if __name__ == "__main__":
    mcp.run()