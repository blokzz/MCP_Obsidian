import os 
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import pypdf

load_dotenv()

VAULT_PATH = Path(os.getenv("USER_VAULT_PATH"))

mcp = FastMCP(
    name="obsidian-vault-mcp"
)

@mcp.tool()
def list_notes() -> list[str]:
    files = []
    for file in VAULT_PATH.rglob("*.md"):
        files.append(str(file.relative_to(VAULT_PATH)))
    return files

@mcp.tool()
def read_note(file_path: str) -> str:
    full_path = VAULT_PATH / file_path
    if not full_path.exists() or not file_path.endswith(".md"):
        return "Error : File dont exist or is not a markdown file."
    with open(full_path , "r" , encoding="utf-8") as f :
        return f.read()

@mcp.tool()
def search_note(note: str) -> str:
    results = []
    for file in VAULT_PATH.rglob("*.md"):
        with open(file ,"r" , encoding="utf-8") as f :
            if note.lower() in f.read().lower() : 
                results.append(str(file.relative_to(VAULT_PATH)))
    if not results:
        return f"couldnt find {note}"
    return f"found note in " + ", ".join(results)

@mcp.tool()
def save_note(file_name: str, content: str) -> str:
    target = (VAULT_PATH / file_name).resolve()
    if not target.is_relative_to(VAULT_PATH.resolve()):
        return "Error: Path outside vault."
        
    full_path = VAULT_PATH / file_name
    
    with open(full_path, "a", encoding="utf-8") as f:
        f.write(f"\n{content}\n")
        
    return f"Successfully added to note: {file_name}"

@mcp.tool()
def read_pdf(file_path: str) -> str:
    try:
        full_path = VAULT_PATH / file_path
        if not full_path.resolve().is_relative_to(VAULT_PATH.resolve()):
            return "Error: Path outside vault."
        
        reader = pypdf.PdfReader(full_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
            
        if not text.strip():
            return "Error : Couldnt extract text from pdf."
            
        return f"Document content ({len(reader.pages)} pages):\n\n{text[:50000]}"
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

@mcp.tool()
def get_backlinks(note_path: str) -> list[str]:
    results = []
    for file in VAULT_PATH.rglob("*.md"):
        with open(file, "r", encoding="utf-8") as f:
            if note_path in f.read():
                results.append(str(file.relative_to(VAULT_PATH)))
    return results

if __name__ == "__main__":
    mcp.run()