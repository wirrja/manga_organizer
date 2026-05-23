#!/bin/bash

# Error function
error() {
    echo -e "\033[31m> [ERROR] $1\033[0m"
    read -p "Press Enter to continue..."
    exit 1
}

# Check arguments
if [ $# -lt 1 ]; then
    error "No input folder found. Drag the folder you want to organise onto this script."
elif [ $# -gt 1 ]; then
    error "Too many arguments. Only drag a single folder onto this script that contains subfolders."
fi

directoryPath="$1"
total_i=1
chapter=1

destinationPath="Organised Volume"
mkdir -p "$destinationPath"

# Iterate over subdirectories
for subDirectoryPath in "$directoryPath"/*/; do
    if [ -d "$subDirectoryPath" ]; then
        chapter_i=1
        # Iterate over files in subdirectory
        for entry in "$subDirectoryPath"/*; do
            if [ -f "$entry" ]; then
                extension="${entry##*.}"
                newName="Ch${chapter}-${chapter_i} (${total_i}).${extension}"
                cp "$entry" "$destinationPath/$newName"
                ((chapter_i++))
                ((total_i++))
            fi
        done
        ((chapter))
    fi
done