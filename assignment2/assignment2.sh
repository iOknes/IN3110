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

    # Check first argument to provoke the correct action
    case $1 in
        start)
            # Check that there is a third argument to be used as the label
            if [[ -z $2 ]];
            then
                # If there is not, print an error message
                echo "Starting a tracker requires a label! Proper use: track start [label]"
                # Check if there is already a timer being tracked
            elif [[ ! ${TRACKER_RUNNING} == "" ]];
            then
                # Print an error if there is a timer being tracked
                echo "A task is already being tracked. End this task to track a new one."
            else
                # Log the current time to file as start
                echo START $(date +"%a %b %d %H:%M:%S %Z %Y") >> $LOGFILE
                echo LABEL $2 >> $LOGFILE
                # Set the current timer to be the label of the timer
                export TRACKER_RUNNING="$2"
            fi
            ;;

        stop)
            # If no timer is running, print an error
            if [[ ${TRACKER_RUNNING} == "" ]];
            then
                echo "No task is currently being tracked."
            else
                # If a timer is running, log the end date to file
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
        
        # Unfinished - didn't have time to implement
        log)
            # Check that enough arguments are provided
            if [[ -z $2 ]];
            then
                # Print error message if not
                echo "track log requires you specify a label."
                echo "Proper use: track log LABEL"
            else
                # Look for label in log file and save result
                log_entry=$(cat $LOGFILE | grep $2 -A 1 -B 1)
                # If results are empty, print error message
                if [$log_entry == ""];
                then
                    echo "No tracked activity with that label found."
                    return
                fi
                # This part was supposed to use get the formated dates from
                # the log file and convert them to Unix time with GNU date. 
                # Finding the consumed time would be done by taking the 
                # difference, then converting that from Unix epoch to a date in
                # HH:MM:SS format again using the GNU date command. This number 
                # should then be adjusted for time zones as to not get a few
                # hours too many or too few.
                
                #start_entry=
                #date --date "" "%s"
            fi
            ;;

        *)
            # Default case - no valid command given
            echo "$1 not a recognized action for track."
            echo "Proper use: track (start | stop | status)"
            ;;

    esac
}
