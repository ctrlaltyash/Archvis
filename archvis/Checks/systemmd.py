# Making sure that the systemctl command is available and checking for failed systemd units. Basically did you blow up ur system.

from archvis.Core.runner import command_available, run_command
from archvis.UI.output import error, success, warning, plain


def check_failed_services() -> bool:
    if not command_available("systemctl"):
        error("The 'systemctl' command is not available. Please ensure it is installed.")
        return False

    result = run_command(["systemctl", "--failed", "--no-pager"])
    if result.stdout:
        lines = [line for line in result.stdout.splitlines() if line.strip()]
        # If there are any failed units, we want to display them to the user
        failures = [
            line for line in lines
            if not line.lstrip().startswith("UNIT") and not line.lstrip().startswith("LOAD")
            and not line.lstrip().startswith("0 loaded units listed.")
        ]
    else:
        failures = []

    if not result.ok:
        error(result.error or result.stderr.strip() or f"systemctl exited with code {result.returncode}.")
        return False
    if not failures:
        success("No failed systemd units found.")
        return True

    warning("Failed systemd units detected:")
    plain("\n".join(failures))
    return False