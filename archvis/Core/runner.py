## Making a wrapper around terminal commands to make them easier to use and report errors in a clear way

from dataclasses import dataclass
import shutil
import subprocess
from typing import Sequence

@dataclass
class CommandResult:
    """Represents the result of a command execution."""
    returncode: int
    stdout: str = ""
    stderr: str = ""
    error: str = ""

    @property
    def ok(self) -> bool:
        """Returns True if the command executed successfully (return code 0)."""
        return self.returncode == 0 and not self.error

def command_available(command: str) -> bool:
    """Checks if a command is available in the system's PATH."""
    return shutil.which(command) is not None

def run_command(command: Sequence[str], capture_output: bool = True, check: bool = False) -> CommandResult:
    """ Run a commaand without a shell and retain output for clear reporting"""
    try:
        completed_process = subprocess.run(
            list(command),
            capture_output=capture_output,
            text=True,
            check=check
        )
    except FileNotFoundError:
        return CommandResult(127, error=f"Command not found: {command[0]}")
    except OSError as exc:
        return CommandResult(1, error=f"OS error occurred: {exc}")

    return CommandResult(
        completed_process.returncode,
        stdout=completed_process.stdout,
        stderr=completed_process.stderr
    )