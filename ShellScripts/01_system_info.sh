#!/usr/bin/env bash
#
# 01_system_info.sh - Print a formatted Linux system information report.
#
# Concepts demonstrated: variables, command substitution, functions,
# printf formatting, awk/grep text processing.
#
# Usage: ./01_system_info.sh
#
set -u

rule() { printf '%s\n' "------------------------------------------------------------"; }

rule
printf '%-12s %s\n' "REPORT" "Linux System Information"
printf '%-12s %s\n' "Generated" "$(date '+%d %B %Y, %H:%M:%S %Z')"
printf '%-12s %s\n' "Hostname" "$(hostname)"
rule

os_name=$(grep '^PRETTY_NAME=' /etc/os-release | cut -d= -f2- | tr -d '"')
kernel=$(uname -r)
arch=$(uname -m)
cpu_model=$(lscpu | awk -F': +' '/Model name/ {print $2}')
cpu_count=$(nproc)
mem_total=$(free -h | awk '/^Mem:/ {print $2}')
mem_available=$(free -h | awk '/^Mem:/ {print $7}')
disk_total=$(df -h / | awk 'NR==2 {print $2}')
disk_used=$(df -h / | awk 'NR==2 {print $3}')
disk_percent=$(df -h / | awk 'NR==2 {print $5}')
uptime_pretty=$(uptime -p)

printf '%-12s %s\n' "OS" "$os_name"
printf '%-12s %s\n' "Kernel" "$kernel"
printf '%-12s %s\n' "Architecture" "$arch"
printf '%-12s %s (%s logical CPUs)\n' "CPU" "$cpu_model" "$cpu_count"
printf '%-12s %s total, %s available\n' "Memory" "$mem_total" "$mem_available"
printf '%-12s %s of %s used (%s)\n' "Disk (/)" "$disk_used" "$disk_total" "$disk_percent"
printf '%-12s %s\n' "Uptime" "${uptime_pretty#up }"
printf '%-12s %s\n' "User" "$(whoami)"

rule

if [ "$(id -u)" -eq 0 ]; then
    printf '%-12s %s\n' "Privileges" "root (full administrative access)"
else
    printf '%-12s %s\n' "Privileges" "standard user (use sudo for admin tasks)"
fi
