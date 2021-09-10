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
            if [[ -z $2 ]];
            then
                echo "Starting a tracker requires a label! Proper use: track start [label]"
            elif [[ ! ${TRACKER_RUNNING} == "" ]];
            then
                echo "A task is already being tracked. End this task to track a new one."
            else
                echo START $(date +"%a %b %d %H:%M:%S %Z %Y") >> $LOGFILE
                echo LABEL $2 >> $LOGFILE
                export TRACKER_RUNNING="$2"
            fi
            ;;

        stop)
            if [[ ${TRACKER_RUNNING} == "" ]];
            then
                echo "No task is currently being tracked."
            else
                echo END $(date +"%a %b %d %H:%M:%S %Z %Y") "
                " >> $LOGFILE
                export TRACKER_RUNNING=""
            fi
            ;;

        status)
            if [[ ${TRACKER_RUNNING} == "" ]];
            then
                echo "No task is currently being tracked."
            else
                echo "You are currently tracking $TRACKER_RUNNING."
            fi
            ;;
        
        log)
            if [[ -z $2 ]];
            then
                echo "track log requires you specify a label."
                echo "Proper use: track log LABEL"
            else
                log_entry=$(cat $LOGFILE | grep $2 -A 1 -B 1)
                if [$log_entry == ""];
                then
                    echo "No tracked activity with that label found."
                    return
                fi
                start_entry=
                date --date "" "%s"
            fi
            ;;

        *)
            echo "$1 not a recognized action for track."
            echo "Proper use: track (start | stop | status)"
            ;;

    esac
}
