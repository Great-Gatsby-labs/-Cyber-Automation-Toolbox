# Linux Core & Terminal Playbook

A dedicated reference manual for system navigation, data redirection, and terminal utilities.

## 1. System Navigation Core
* `pwd` - Print Working Directory (Locate current folder position)
* `ls` - List files and directories in the current path
* `cd [path]` - Change directory (Move into a specific folder)
* `cat [file]` - Concat and read the raw text of a file
* `mkdir [name]` - Create a new directory
* `nano [file]` / `mousepad [file] &` - Open text editors

## 2. Data Redirection & Piping
* `>` - Redirect operator (Overwrites or creates a new file with command output)
* `>>` - Append operator (Safely adds data to the bottom of an existing file)
* `|` - Pipe operator (Feeds the output of one command as the input to the next)

## 3. Network Diagnostics (Passed to Terminal)
* `ping -c 1 [IP]` - Sends exactly 1 packet to verify if a host is awake. The `-c 1` count flag functions as a resource safeguard, preventing infinite loops and terminal execution locks.
