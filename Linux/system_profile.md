# Linux System Profile

**Student:** Shambhavi Singh &nbsp;|&nbsp; **Roll No:** 2601060033
**Course:** CSE103 – CS Fundamentals Lab &nbsp;|&nbsp; **Section:** C
**Environment:** Ubuntu 26.04.1 LTS running on WSL2 (Windows 11)
**Captured:** 3 December 2026

---

## 1. Operating system

| Field | Value |
| --- | --- |
| Distribution | Ubuntu 26.04.1 LTS (Resolute Raccoon) |
| `ID` | `ubuntu` |
| `ID_LIKE` | `debian` |
| `VERSION_ID` | `26.04` |
| `VERSION_CODENAME` | `resolute` |
| Host platform | Windows Subsystem for Linux 2 (WSL2) |

Raw values from `/etc/os-release`:

```text
PRETTY_NAME="Ubuntu 26.04.1 LTS"
NAME="Ubuntu"
VERSION_ID="26.04"
VERSION="26.04.1 LTS (Resolute Raccoon)"
VERSION_CODENAME=resolute
ID=ubuntu
ID_LIKE=debian
```

## 2. Kernel and architecture

| Field | Value |
| --- | --- |
| Kernel release | `6.18.58.1-microsoft-standard-WSL2` |
| Kernel build | `#1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026` |
| Architecture | `x86_64` (64-bit Intel/AMD) |
| Hostname | `DESKTOP-JG1MNQ0` |

Raw values from `uname -a`:

```text
Linux DESKTOP-JG1MNQ0 6.18.58.1-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026 x86_64 GNU/Linux
```

## 3. Processor (CPU)

| Field | Value |
| --- | --- |
| Model | Intel(R) Core(TM) 7 240H |
| Logical CPUs (`CPU(s)`) | 16 |
| Cores per socket | 8 |
| Threads per core | 2 |

## 4. Memory

| Type | Total | Used at capture | Available |
| --- | ---: | ---: | ---: |
| RAM | 7.6 GiB | 623 MiB | 7.0 GiB |
| Swap | 2.0 GiB | 0 B | 2.0 GiB |

RAM is volatile working memory; swap is disk space the kernel uses as an overflow when
physical memory is full, which is why swap is much slower.

## 5. Storage

| Filesystem | Size | Used | Available | Use % | Mounted on |
| --- | ---: | ---: | ---: | ---: | --- |
| `/dev/sdd` | 1007 G | 1.6 G | 955 G | 1 % | `/` (root) |

Other mounts visible in `df -h` belong to WSL2's virtualised devices (for example
`/mnt/wsl`, `/run`, and the Windows drive at `/mnt/c`).

## 6. User and host

| Field | Value |
| --- | --- |
| Current user | `shambhavi_18` |
| Home directory | `/home/shambhavi_18` |
| Shell | Bash 5.3.9 (`x86_64-pc-linux-gnu`) |
| System uptime at capture | 1 minute, 1 user, load average 0.65 / 0.19 / 0.07 |

The user is a **standard (non-root) user**. Administrative commands need `sudo`, which is
safer than working permanently as `root`.

## 7. Binary number conversions

A binary digit (bit) can only be `0` or `1`. Each position is a power of two, starting at
`2⁰` on the right.

| Conversion | Working | Result |
| --- | --- | --- |
| Decimal `75` → binary | 75 = 64 + 8 + 2 + 1 = `2⁶ + 2³ + 2¹ + 2⁰` | `1001011` |
| Binary `110101` → decimal | `32 + 16 + 4 + 1` | `53` |

Repeated division by 2 (decimal 75):

```text
75 ÷ 2 = 37 remainder 1   -> last bit
37 ÷ 2 = 18 remainder 1
18 ÷ 2 =  9 remainder 0
 9 ÷ 2 =  4 remainder 1
 4 ÷ 2 =  2 remainder 0
 2 ÷ 2 =  1 remainder 0
 1 ÷ 2 =  0 remainder 1   -> first bit
Reading the remainders bottom-to-top: 1001011
```

Binary `110101` expanded by place value:

```text
1×32 + 1×16 + 0×8 + 1×4 + 0×2 + 1×1 = 32 + 16 + 4 + 1 = 53
```

## 8. Why computers use binary

Electronic circuits are most reliable when they only have to distinguish two states:
**on** (high voltage, `1`) and **off** (low voltage, `0`). A two-state system is cheap to
build, resistant to electrical noise, and easy to represent with transistors. All data —
numbers, text, images, audio and program instructions — is therefore encoded as patterns
of bits. Text uses codes such as ASCII/UTF-8, colours use RGB byte values, and machine
instructions are binary opcodes that the CPU decodes directly.

---

*Evidence for this profile is in [`commands_output.txt`](commands_output.txt) and the
terminal screenshots in [`../Screenshots/`](../Screenshots/).*
