
# README.md Assignment2 

## Task 2.1

### Prerequisites

This command needs no further tools than bash and the standard Unix file 
handling commands.

### Functionality

Move all files from a directory to another

### Missing Functionality

Specifying file types is not supported, and the program will always move all
files in the directory.

### Usage

To move files, do

```bash
move source destination 
```

## Task 2.2
 
### Prerequisites

GNU date

### Functionality

Track tasks by start and end date, and log this information to a file

### Missing Functionality

Multiple tasks may not be tracked simultaniously.
Changing the label of a started task is not supported.

### Usage

To start tracking a task with label LABEL, use

```bash
track start LABEL 
```

To stop tracking the currently tracked task, use

```bash
track stop
```

To see if a task is being tracked, and if so see its label, use

```bash
track status
```

## Task 2.3


### Prerequisites

GNU date

### Functionality

View time elapsed for each task that has been tracked

### Missing Functionality

Reading of log file
Calculating elapsed time
Handelig multiple entries with same label

### Usage

To show stats for a task with label LABEL, use

```bash
track log LABEL 
```
