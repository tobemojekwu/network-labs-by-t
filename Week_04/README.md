# Week 04 — Malicious Software

Run `python lab.py` from this folder. Each run creates a new `run_` folder beside the script and changes only the disposable text files it creates there. The propagation exercise runs entirely in memory.

## Recorded run

The files below come from the same assistant-run execution on 7 December 2026. The earlier [sanitised evidence](evidence.txt) is also available.

- [Baseline CSV](run_9mj3kxbw/baseline.csv) records the initial filenames, SHA-256 digests and UTC timestamps.
- [Alerts CSV](run_9mj3kxbw/alerts.csv) records the three synthetic connection counts and alert decisions.
- [Terminal output](run_9mj3kxbw/terminal-output.txt) contains the verbatim output. The script prints the run folder relative to its own location.
- [Propagation graph](run_9mj3kxbw/propagation.png) uses the two series from the terminal output.

![Line graph of cumulative affected hosts by round. One attempt per host reaches 46 by round 8. Two attempts per host reach all 50 by round 6.](run_9mj3kxbw/propagation.png)

## Security implications and limitations

- **File integrity.** The comparison found one added file, one changed file, one deleted file and one unchanged file. SHA-256 detects content differences against a trusted baseline. A legitimate update can trigger the same finding as an unauthorised modification. Protect the baseline, investigate unexpected changes and re-baseline after validating an approved change.
- **String signatures.** The inert text triggered matches for `eval(` and `import os`. Benign source code and documentation can contain those strings. Harmful content can lack them, so a match is a lead to investigate and an empty result gives limited assurance.
- **Propagation.** Both runs start with one affected host out of 50 and use the same fixed random seed. Each round, hosts already affected at the start draw one or two target IDs uniformly with replacement. A previously unaffected target instantly becomes affected, repeat hits do not increase the total, and affected hosts never recover. The two-attempt run reached 50 hosts in round 6. The one-attempt run reached 46 in round 8. This illustrates why limiting contact opportunities can slow spread. Real networks have topology, access controls, different levels of susceptibility and variable detection or recovery times. The results are illustrative rather than a forecast for any real network.
- **Outbound activity.** The rule flags a synthetic count strictly greater than 30. Only demo-B triggered it, with 75 connections. Backups, updates or busy services can exceed a fixed threshold, while low-volume malicious traffic can stay below it. Baseline counts by host role and time window, then corroborate alerts with process, destination and other telemetry.

## Reflection notes from the assistant-run test

The hash changes identified which disposable files had changed, and the signature and count rules gave clues for review. Legitimate changes or busy services can raise the same alerts. Checking the baseline and other evidence would help decide whether to investigate.

**Pending:** A personal observation about the run or its results.
