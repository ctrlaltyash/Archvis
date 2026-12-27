# Checking to make sure that the disk usage is not too high. If it is, then we spamm the user

import re

from archvis.UI.output import error, success, warning, plain
from archvis.Core.runner import run_command, command_available

def check_disk_usage() -> bool:
    if not command_available("df"):
        error("The 'df' command is not available. Please ensure it is installed.")
        return False

    result = run_command(["df", "-h"])
    if not result.ok:
        error(result.error or result.stderr.strip() or "Failed to execute 'df' command.")
        return False

    high_usage = []
    for line in result.stdout.splitlines()[1:]:  # Skip the header line
        match = re.search(r"(\d+)%", line)
        if match and int(match.group(1)) >= 90: ## Extract the percentage value from the command output (Like 95% or smth)
            high_usage.append(line)

    if high_usage:
        warning("High disk usage detected:")
        for line in high_usage:
            warning(line)
        return False

    success("Disk usage is within acceptable limits.")
    return True