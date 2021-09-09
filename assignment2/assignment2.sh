#!/bin/bash
function move {
    # Check if there are enough arguments
    if [ $# -lt 2 ];
    then
        echo "Not enough arguments! Proper use: move source destination"
        return
    fi
    
    # Check if source path exists
    if [ ! -d "$1" ];
    then
        echo "Source path does not exist!"
        return
    fi
    
    # Store source dir listing
    src=$(ls $1)

    # Check if destination path exists
    if [ ! -d "$2" ];
    then
        echo "Destination path does not exist!"
        return
    fi

    files=$(ls $1)

    # Move the files
    for file in $files; do
        mv "$1/${file}" "$2/${file}"
    done
}

function track {
    # If environment variable LOGFILE is not set, set it
    if [ -z "$LOGFILE" ];
    then
        export LOGFILE=~/.local/share/.timer_logfile
    fi

    # Handle 
    case $1 in
        start)
            echo "Starting..."
            if [ -z $2 ];
            then
                echo "Starting a tracker requires a label! Proper use: track start [label]"
            fi
            ;;
        stop)
            echo $(date +"%a %b %d %H:%M:%S %Z %Y") >> ${LOGFILE}
            ;;
        status)
            echo "Statusing..."
            ;;
        *)
            echo "No valid operation provided..."
            ;;
    esac
}
