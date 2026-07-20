from metadata_utils import export_metadata
from git_utils import setup_repo, commit_and_push
from dataform_utils import trigger_dataform

def main():

    setup_repo()

    changed = export_metadata()

    if not changed:
        print("No metadata changes ... ")
        return
    
    pushed = commit_and_push()

    if pushed:
        trigger_dataform()

if __name__ == "__main__":
    main()