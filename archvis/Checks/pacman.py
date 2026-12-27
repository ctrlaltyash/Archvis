# Pacman package manager update script... nomnomnomnom
#  ᗧ · · · ᗣ · · · ᗣ · · ·

from archvis.Core.runner import command_available, run_command
from archvis.UI.output import error, success, warning, plain

def update_system() -> bool:
    if not command_available("sudo"):
        error("Sudo is not available. Please ensure it is installed.")
        return False
    if not command_available("pacman"):
        error("Pacman is not available. Please ensure it is installed.")
        return False

    plain("Running: sudo pacman -Syu to update the system...")
    result = run_command(["sudo", "pacman", "-Syu"], capture_output=False)
    if result.stdout:
        plain(result.stdout.rstrip())  # Print the output of the command if available
    if result.stderr:
        plain(result.stderr.rstrip())  # Print the error output if available

    if not result.ok:
        error(result.error or f"Pacman exited with code {result.returncode}.")
        return False

    success("System updated successfully.")
    return True