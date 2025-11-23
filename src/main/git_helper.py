import os
from git import Repo

def scan_git_repo(path: str):
    repo = Repo(path)
    commits = list(repo.iter_commits())
    latest = commits[0].committed_datetime if commits else None

    return {
        "path": os.path.abspath(path),
        "branches": [h.name for h in repo.heads],
        "total_commits": len(commits),
        "latest_commit": latest.isoformat() if latest else None,
    }
