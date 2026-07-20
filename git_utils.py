import os
import shutil
import subprocess

from config import (
    GITHUB_REPO,
    LOCAL_REPO,
    BRANCH
)

def run_git(cmd):
    print("Running", " ".join(cmd))

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )

    if result.stdout:
        print(result.stdout)

    if result.stderr:
        print(result.stderr)
    
    if result.returncode != 0:
        raise Exception(result.stderr)

    return result

def setup_repo():

    if os.path.exists(LOCAL_REPO):
        shutil.rmtree(LOCAL_REPO)

    run_git([
        "git",
        "clone",
        "--branch",
        BRANCH,
        GITHUB_REPO,
        LOCAL_REPO
    ])

    run_git([
        "git",
        "-C",
        LOCAL_REPO,
        "config",
        "user.name",
        "Cloud Schedule"
    ])

    run_git([
        "git",
        "-C",
        LOCAL_REPO,
        "config",
        "user.email",
        "cloudscheduler@google.com"
    ])

def commit_and_push():

    run_git([
        "git",
        "-C",
        LOCAL_REPO,
        "add",
        "."
    ])

    status = subprocess.run([
        "git",
        "-C",
        LOCAL_REPO,
        "status",
        "--porcelain"
    ], capture_output=True, text=True)

    if status.stdout.strip() == "":
        print("No changes detected. Skipping commit ......")
        return False

    run_git([
        "git",
        "-C",
        LOCAL_REPO,
        "commit",
        "-m",
        "Auto refresh Dataform metadata"
    ])

    run_git([
        "git",
        "-C",
        LOCAL_REPO,
        "push",
        "orgin",
        BRANCH
    ])

    print("Successfully pushed to GITHUB")

    return True