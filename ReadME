# Archvis - An automated arch maintainence script

Archis is a automated arch-linux maintainence CLI. Arch linux is an amazing OS, but it has a lot of maintainence. I personally forgot to run the update super often. This script runs all the required commands and checks your system of errors and log issues

After completing the one-time installation below, run ArchVis from any terminal
with:

```bash
archvis
```

## Bugs

1. I had the main file as SRC...  but idk it was js not working... i was advised to change it to the project name.. and it works now.., idk what happened?

## Features

1. Updates official arch packages using pacman
2. Updates all the unoffical packages using Yay
3. Checks Disk space to make sure that the SSD isn't close to exploding
4. Checks Offical Logs on your system to make sure everything is in place
5. Checks for Kernal issues and panic

## Installation

1. **Step 1 - Clone the repo**

   ```bash
   git clone https://github.com/ctrlaltyash/Archvis
   ```

2. **Step 2 - Enter the local Files**

   ```bash
   cd ArchVis
   ```

3. **Step 3 - Create a virtual environment and install ArchVis**

   ```bash
   python -m venv .venv
   ./.venv/bin/python -m pip install -e .
   ```

4. **Step 4 - Add the command to your user bin directory**

   ```bash
   mkdir -p ~/.local/bin
   ln -s "$PWD/.venv/bin/archvis" "$HOME/.local/bin/archvis"
   ```

5. **Step 5 - Add `~/.local/bin` to your shell's PATH**

   For Fish, run:

   ```fish
   fish_add_path "$HOME/.local/bin"
   ```

   For Bash, add it to `~/.bashrc` and reload that file from Bash:

   ```bash
   echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
   source ~/.bashrc
   ```

Now `archvis` can be run from any terminal without activating the virtual
environment. These setup steps are only needed once. ArchVis performs system
maintenance when launched.
