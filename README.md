# Cyber Automation Toolbox

A centralized repository of foundational automation engines, network scripts, and infrastructure logic built using Python and Linux. 

## Core Architecture Reference

### 1. Linux Navigation Core
* `pwd` - Print Working Directory (Locate current folder position)
* `ls` - List files and directories in the current path
* `cd [path]` - Change directory (Move into a specific folder)
* `cat [file]` - Concat and read the raw text of a file
* `mkdir [name]` - Create a new directory
* `nano [file]` / `mousepad [file] &` - Open text editors

### 2. Data Redirection & Processing
* `>` - Redirect operator (Overwrites or creates a new file with command output)
* `>>` / `"a"` flag - Append operator (Safely adds data to the bottom of an existing file)
* `|` - Pipe operator (Feeds the output of one command as the input to the next)
* `f"Text {variable}"` - Dynamic Formatted String template

### 3. Execution Control Models
* **Sequential Loops (`for`):** Synchronous execution engine that processes targets one-at-a-time, maintaining strict resource control to prevent server overloading or local memory crashes.
* **Conditional Forks (`if / elif / else`):** Error-handling and data-sorting guardrails used to intercept network timeouts or handle variable naming conventions.
