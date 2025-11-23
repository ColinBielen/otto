import typer
import json

from rich.console import Console
from main.git_helper import scan_git_repo
from main.file_sniffer import analyze_files
from main.llm_helper import get_llm_summary
from main.formatter import format

app = typer.Typer()
console = Console()

@app.command()
def summarize(
    path: str = typer.Argument(".", help="Path to git repo"),
    model: str = typer.Option("gemini-2.5-flash", help="Use this model "),
    max_file_num: int = typer.Option(100, help="Total number of files to analyzs"),
):
    
    console.print(f"Examining git repo at '{path}'")
    repo_metadata = scan_git_repo(path)
    file_info = analyze_files(path, max_files=max_file_num)

    summary = get_llm_summary(repo_metadata, file_info, model=model)
    console.print(format(repo_metadata, file_info, summary))
