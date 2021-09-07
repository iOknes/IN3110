#!/bin/bash
function move {
    # Check if there are enough arguments
    if [ $# -lt 2 ];
    then
        echo "Not enough arguments! Proper use: move source destination"
        return
    fi

    # Store arguments
    argv=( "$@" )
    
    # Check if source path exists
    if [ ! -d "${argv[1]}" ];
    then
        echo "Source path does not exist! Proper use: move source destination"
        return
    fi
    
    # Store source dir listing
    src=$(ls ${argv[1]})

    # Check if destination path exists
    if [ ! -d "${argv[2]}" ];
    then
        echo "Destination path does not exist! Proper use: move source destination"
        return
    fi

    for s in $src; do
        echo "$s"
        echo "${argv[1]}/$s"
    done
}