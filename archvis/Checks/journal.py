## Check for critical journal messages using journalctl

from archvis.Core.runner import command_available, run_command
from archvis.UI.output import error, success, warning, plain


def check_journal() -> bool:
    if not command_available("journalctl"):
        error("The 'journalctl' command is not available. Please ensure it is installed.")
        return False

#  Limit the query so a health check never dumps an unbounded journal. Basically... we are not sliming ourselves
    result = run_command(
        ["journalctl", "-p", "3", "-xb", "--no-pager", "-n", "100", "-o", "short-iso"]
    )
    if not result.ok:
        error(result.error or result.stderr.strip() or "journalctl command failed.")
        return False

    messages = [line for line in result.stdout.splitlines() if line.strip()]
    if not messages:
        success("No critical journal messages found.")
        return True

    warning(f"{len(messages)} critical journal messages found (Last 100 lines):")
    plain("\n".join(messages[-5:]))  # Show the last 5 critical messages for context
    return False