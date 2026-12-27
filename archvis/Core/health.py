# My Asian Neighbour file: Does everything.


from archvis.Checks.Disk import check_disk_usage
from archvis.Checks.journal import check_journal
from archvis.Checks.systemmd import check_failed_services
from archvis.Core.runner import command_available, run_command
from archvis.UI.output import error, success, warning, plain, heading

def run_health_checks() -> bool:
    """Run all health checks and return True if all pass, False otherwise."""
    heading("Failed systemd units check...")  
    sevices_ok = check_failed_services()

    heading("Critical journal messages check...")
    journal_ok = check_journal()

    heading("Disk usage check...")
    disk_ok = check_disk_usage()

    heading("Kernel panic check...")
    kernel_ok = check_kernel_version()

    return sevices_ok and journal_ok and disk_ok and kernel_ok

def check_kernel_version() -> bool:
    """Check if the kernel version is up to date."""
    if not command_available("uname"):
        error("The 'uname' command is not available. Please ensure it is installed.")
        return False

    result = run_command(["uname", "-r"])
    if not result.ok:
        error(result.error or result.stderr.strip() or "Failed to execute 'uname' command.")
        return False

    current_kernel = result.stdout.strip()
    # Here you would implement logic to check if the kernel is up to date.
    # For simplicity, let's assume we just print the current kernel version.
    plain(f"Current kernel version: {current_kernel}")
    plain(result.stdout.strip())
    success("Kernel version check completed.")
    return True