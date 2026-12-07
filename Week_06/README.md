# Week 06 — Static triage of Microsoft Process Monitor

**Disposition: consistent with the legitimate Microsoft Sysinternals Process Monitor utility.** The assistant-run analysis on 7 December 2026 recorded a Microsoft download and a valid Authenticode signature from Microsoft Corporation. The PE layout, product strings and imports are consistent with a Windows tool that monitors file system, Registry and process activity. The signature status is a recorded observation. [Microsoft Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon) · [Recorded static output](evidence.txt)

## Selected recorded artefacts

| Type | Recorded value | Interpretation |
|---|---|---|
| String | `!This program cannot be run in DOS mode.` | The standard Windows PE DOS-stub message appears at the start of the dump. The leading exclamation mark is part of the extracted byte sequence. [Microsoft PE format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format) |
| Strings | `PROCMON25.SYS` and `PROCMON_WINDOW_CLASS` | These look like a Process Monitor driver filename and a Windows UI class identifier. Their presence does not establish that a driver loaded or a window opened. |
| Strings | `http://schemas.microsoft.com/SMI/2005/WindowsSettings` and `https://www.sysinternals.com0` | The first appears in an embedded application manifest as an XML namespace. The second resembles a Sysinternals URL with a trailing extracted character. Neither establishes a network connection. |
| DLL imports | `FLTLIB.DLL` — `FilterConnectCommunicationPort`, `FilterGetMessage` | These APIs support communication between a user-mode process and a file-system minifilter, consistent with a monitoring utility. The imports alone show availability of the APIs. [Microsoft FilterConnectCommunicationPort documentation](https://learn.microsoft.com/en-us/windows/win32/api/fltuser/nf-fltuser-filterconnectcommunicationport) |
| DLL imports | `VERSION.dll` — `GetFileVersionInfoW`, `VerQueryValueW`. `WS2_32.dll` — `WSAStartup`, `connect`, `recv`. | The first group reads and queries file version information. The second provides socket capabilities. The import table does not identify an actual connection, endpoint or data transfer. |
| PE header | Machine `0x14c`. Entry-point RVA `0xAAA30`. Preferred image base `0x400000`. Five sections. | The machine value identifies 32-bit x86. The entry point would be at `0x4AAA30` if loaded at the preferred base. The five sections are `.text`, `.rdata`, `.data`, `.rsrc` and `.reloc`. For example, `.text` has a virtual size of 901,610 bytes and a raw size of 901,632 bytes, consistent with file alignment. [Microsoft PE format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format) |

The four product and URL strings are recorded in the local `extracted_strings.txt` dump at lines 27,802, 29,309, 24,471 and 6,128 respectively. The extractor recorded 33,743 ASCII and UTF-16LE strings, including duplicates and incidental printable bytes.

## Hashes and the avalanche effect

- Original SHA-256: `92725ab527576eca667bd9284004a516f32fa6ac6550376b91bb7a54efbe0df8`
- SHA-256 after flipping one bit in the first byte of an in-memory copy: `b788c8a9cc934b84e5ae9f45c6a937dc4b57589bbbf7415e02015d5d6255e680`

The two digests differ in **137 of 256 bits**, illustrating the avalanche effect. A small input change can alter many output bits. The original file was unchanged. SHA-256 is suitable for comparing file identity against a trusted reference digest. A mismatch establishes a difference in bytes when the hashes are computed correctly. It does not identify the changed bytes or their meaning. The recorded MD5 and SHA-1 values are useful as legacy identifiers.

## YARA and triage limits

`ContainsHTTP` matched because it looks for the literal bytes `http` anywhere in the file. The recorded namespace and URL-like strings are examples of benign data consistent with the rule. The scanner did not report the exact matching offset. This broad match provides little evidence for a malware verdict.

Static inspection shows file structure and potential capabilities. It does not reveal which imports are called, whether a driver loads, or whether addresses are contacted. It can also miss compressed material and APIs resolved at runtime. The binary was inspected as data and is excluded from the public submission.

To reproduce the static check, run this from Week_06 with the environment active and the sample at the path you supply. Keep the generated string dump local.

    python lab.py "C:/path/to/Procmon.exe" --strings-out extracted_strings.txt

**Personal reflection pending:** Add one interpretation of the recorded strings, imports or hashes and one limitation of that evidence.
