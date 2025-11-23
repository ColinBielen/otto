from rich.panel import Panel

def format(repo_meta, file_info, llm_summary):
    text = f"""
Repo:\t{repo_meta['path']}
Commits:\t{repo_meta['total_commits']}
Branches:\t{", ".join(repo_meta['branches'])}
Latest Commit:\t{repo_meta['latest_commit']}
Top Files:
"""
    for f in file_info[:5]:
        text += f"{f['path']} ({f['size']} bytes)\n"

    text += f"\nSummary:\n{llm_summary['summary']}"
    return text
    #return Panel(text, title="Git Repo Summary")
