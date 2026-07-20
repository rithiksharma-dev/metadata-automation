from google.cloud import dataform_v1beta1 as dataform
import time

from config import (
    PROJECT_ID,
    REGION,
    DATAFORM_REPO,
    BRANCH,
    SERVICE_ACCOUNT
)

def trigger_dataform():

    client = dataform.DataformClient()

    repository = (
        f"projects/{PROJECT_ID}/locations/{REGION}/repositories/{DATAFORM_REPO}"
    )

    print("WAITING for GITHUB sync.....")

    time.sleep(20)

    print("Creating compilation result ....")

    compilation = client.create_compilation_result(
        parent=repository,
        compilation_result=dataform.CompilationResult(git_commitish=BRANCH)
    )

    print(f"Compilation Result :  {compilation.name}")

    print("Creating workflow invocation ....")

    workflow = client.create_workflow_invocation(
        parent=repository,
        workflow_invocation=dataform.WorkflowInvocation(
            compilation_result=compilation.name,
            invocation_config = dataform.InvocationConfig(
                service_account = SERVICE_ACCOUNT
            )
        )
    )

    print(f"Workflow Invocation : {workflow.name}")

