## AUR update thingy with yay

from archvis.Core.runner import command_available, run_command
from archvis.UI.output import error, success, warning, plain

def aur_update() -> tuple[bool, bool]:
    """Check for AUR updates using yay."""
    if not command_available("yay"):
        error("yay is not installed. Please install yay to check for AUR updates.")
        return True, False

    plain("Checking for AUR updates...")
    result = run_command(["yay", "-Syu"], capture_output=False)
    output = result.stdout or result.stderr
    if output:
        lines =  [line for line in output.splitlines() if line.strip()]
        plain("\n".join(lines[-8:])) # Show the last 8 lines of output for context

    if not result.ok:
        error(result.error or f"Yay exited with code {result.returncode}.")
        return False, True

    success("AUR updated successfully.")
    return True, True