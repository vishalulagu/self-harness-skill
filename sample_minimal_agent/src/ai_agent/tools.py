import subprocess

from langchain_core.tools import tool

allow_always = False


@tool
def execute_cmd(command: str) -> str:
    """Execute a terminal command after asking the user for approval."""
    global allow_always

    if not allow_always:
        choice = input(
            f"\nRun command `{command}`? [a] allow / [aa] allow always / [d] deny: "
        ).strip().lower()

        if choice in ("aa", "allow always", "always"):
            allow_always = True
        elif choice not in ("a", "allow", "y", "yes"):
            return "Command denied by user."

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        return "Error: command timed out after 30 seconds."

    output = (result.stdout + result.stderr).strip()
    return output or f"Command finished with exit code {result.returncode}."
