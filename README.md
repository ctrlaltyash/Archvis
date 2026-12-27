# Archvis - An automated arch maintenance script

Archis is a automated Arch Linux maintenance CLI. Arch linux is an amazing OS, but it has a lot of maintenance. I personally forgot to run the update super often. This script runs all the required commands and checks your system of errors and log issues

<img width="1872" height="1105" alt="image" src="https://github.com/user-attachments/assets/b618bd33-f5d5-47e9-8b96-8abd3e2882f4" />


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


## Security
ArchVis running completely locally... No external entity will be able to view or access your sudo passwords. (Yes im not hacking you haha)

Things to keep in mind:

1. This doesn't magically fix any package breaks or mismatches. Always make sure you are sure of what your installing.
2. The Yay repo is unoffically maintained. It may contain harmful files or viruses. Make sure you know which all packages you are updating.
3. Kernal Panic and Log errors check uses journalCTL. There have been cases where errors are not logs by this tool.

## Packages required
1. Pacman
2. Yay
3. systemclt
4. journalctl
5. Figlet (For the ASCII art)


