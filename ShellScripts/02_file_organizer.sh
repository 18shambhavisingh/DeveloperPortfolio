#!/usr/bin/env bash
#
# 02_file_organizer.sh - Sort the files in a folder into subfolders by type.
#
# Concepts demonstrated: positional arguments, a --dry-run flag, case
# statements, while-read loops, associative arrays, safe handling of
# filenames that contain spaces.
#
# Usage: ./02_file_organizer.sh [--dry-run] <directory>
#
set -u

DRY_RUN=0
if [ "${1:-}" = "--dry-run" ]; then
    DRY_RUN=1
    shift
fi

TARGET=${1:-}
if [ -z "$TARGET" ]; then
    echo "Usage: $0 [--dry-run] <directory>" >&2
    exit 2
fi
if [ ! -d "$TARGET" ]; then
    echo "Error: '$TARGET' is not a directory." >&2
    exit 1
fi

declare -A counts=()
moved=0

printf 'Organising: %s%s\n' "$TARGET" "$([ "$DRY_RUN" -eq 1 ] && echo ' (dry run)')"
printf '%s\n' "------------------------------------------------------------"

while IFS= read -r -d '' file; do
    name=$(basename "$file")

    case "$name" in
        *.*) ext=${name##*.}; ext=${ext,,} ;;
        *)   ext="none" ;;
    esac

    case "$ext" in
        jpg|jpeg|png|gif|webp|svg)                  folder="images" ;;
        pdf|doc|docx|txt|md|csv|xlsx|ppt|pptx)      folder="documents" ;;
        zip|tar|gz|rar|7z)                          folder="archives" ;;
        py|sh|js|html|css|json|ipynb)               folder="code" ;;
        *)                                          folder="other" ;;
    esac

    if [ "$DRY_RUN" -eq 1 ]; then
        printf '[dry-run] %-28s -> %s/\n' "$name" "$folder"
    else
        mkdir -p "$TARGET/$folder"
        mv -- "$file" "$TARGET/$folder/"
        printf '%-28s -> %s/\n' "$name" "$folder"
    fi

    counts[$folder]=$(( ${counts[$folder]:-0} + 1 ))
    moved=$((moved + 1))
done < <(find "$TARGET" -maxdepth 1 -type f -print0)

printf '%s\n' "------------------------------------------------------------"
printf 'Files processed: %d\n' "$moved"
for folder in "${!counts[@]}"; do
    printf '  %-12s %d\n' "$folder" "${counts[$folder]}"
done

if [ "$moved" -eq 0 ]; then
    echo "Nothing to organise - the folder has no loose files."
fi
