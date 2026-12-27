

from archvis.Core.health import run_health_checks
from archvis.Checks.pacman import update_system
from archvis.Checks.aur import aur_update
from archvis.UI.output import heading, plain, error, success, banner, warning

def main() -> int:
    banner()

    heading("Starting ArchVis...")
    plain("ArchVis is a tool to help you maintain your Arch Linux system.")
    plain("Updating your system...")
    pacman_ok = update_system()

    heading("Checking for AUR updates...")
    aur_ok, aur_available = aur_update()

    heading("Running health checks...")
    health_ok = run_health_checks()

    heading("Overall Summary:")
    if pacman_ok and aur_ok and health_ok:
        success("All checks passed successfully.")
        success("Healthy")

    else:
        warning("Needs attention:")

    if not aur_available:
        warning("AUR updates could not be checked because yay is not installed.")
    if not pacman_ok:
        warning("System update failed. Please check the output above for details.")

    return 0 if pacman_ok and aur_ok and health_ok else 1

if __name__ == "__main__":
    raise SystemExit(main())