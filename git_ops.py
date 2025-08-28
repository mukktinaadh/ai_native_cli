# git_ops.py
from git import Repo, InvalidGitRepositoryError
from typing import Tuple

def ensure_repo(path: str = ".") -> Tuple[bool, str]:
    try:
        repo = Repo(path)
        return True, "Repo exists"
    except InvalidGitRepositoryError:
        repo = Repo.init(path)
        return True, "Initialized new repo"
    except Exception as e:
        return False, str(e)

def add_and_commit(message: str = "Auto commit", path: str = ".") -> Tuple[bool, str]:
    try:
        repo = Repo(path)
        repo.git.add(A=True)
        if repo.is_dirty(index=True, working_tree=True, untracked_files=True):
            repo.index.commit(message)
            return True, f"Committed: {message}"
        else:
            return True, "No changes to commit"
    except Exception as e:
        return False, f"Git error: {e}"