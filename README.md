# Network Labs by T
Networks and Systems Security — Weeks 01–09

This portfolio follows the internal week headings in the seminar worksheets. The Week 06 to Week 08 filenames differ from their internal headings.

## Windows quick start

In PowerShell at the portfolio root, use an existing working .venv or create a Python 3.12 environment and install the dependencies.

    py -3.12 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

If the Windows launcher does not list Python 3.12, use your installed Python 3.12 executable to create the environment. In the original working folder, .\.python312\python.exe -m venv .venv is available when the local runtime is present. If activation is unavailable, use .\.venv\Scripts\python.exe from the root or ..\.venv\Scripts\python.exe from a weekly subfolder in place of python. The weekly READMEs specify which folder to use. Save new personal output to a separate file such as personal-evidence.txt to preserve the recorded evidence.

Week 06 needs the local Microsoft sample for static inspection. Week 07 needs the Nmap executable for service detection. Week 09 needs a running local Ollama service and the two documented model tags.

| Week | Topic | Run or action |
|---|---|---|
| [01](Week_01/README.md) | CIA and career | Complete personal career research |
| [02](Week_02/README.md) | RSA and TCP | Generate keys, start receiver, then sender; complete peer work |
| [03](Week_03/README.md) | Authentication | Run `lab.py` |
| [04](Week_04/README.md) | Malware simulation | Run `lab.py` with harmless local data |
| [05](Week_05/README.md) | Web security | Review the local Wapiti report and findings |
| [06](Week_06/README.md) | Static analysis | Run `lab.py` with an executable path; do not execute the sample |
| [07](Week_07/README.md) | Pen testing | Run Python-Nmap against the temporary localhost service |
| [08](Week_08/README.md) | Feedback | Record genuine feedback and check the portfolio audit |
| [09](Week_09/README.md) | AI security | Run `lab.py` with installed model names and compare outputs |

See [completion report](COMPLETION_REPORT.md) for the audit and outstanding work. Assistant-run results are labelled in the weekly notes. Week 03 separately records the student-confirmed authenticator check. The Week 08 worksheet confirms the public portfolio requirement and the 21–24 marking criteria. See the [current portfolio checklist](Week_08/portfolio_checklist.md).

## AI assistance and evidence attribution

I used OpenAI Codex on 7 December 2026 for limited help on specific tasks. These included a few coding and debugging issues, script readability, checks on some commands and links, and help with parts of the research and documentation. Codex ran and recorded the tests marked as assistant-run in the weekly notes. I personally confirmed the Week 03 disposable authenticator check and reported running the Week 07 local exercise. The saved Week 07 transcript comes from the check Codex ran. Personal observations and lecturer or peer feedback are identified where available.

Goldsmiths sets AI allowances at assessment level. Check the module VLE statement for this portfolio and use any declaration or citation format it specifies. [Goldsmiths guidance on AI in assessment](https://libguides.gold.ac.uk/AI/assessment) and [Goldsmiths guidance on acknowledging AI](https://libguides.gold.ac.uk/AI/referencing).

## Before submitting
- Open every weekly README and edit the reflection to reflect your own experience.
- Save actual outputs or screenshots; add an explanation of unexpected results and limitations. Do not fabricate peer feedback, career postings, scans, or AI outputs.
- Review files for secrets (private_key.pem, TOTP QR, passwords, personal information); GitHub browser uploads do not automatically obey .gitignore, so exclude them manually.
- Create a public repository named `network-labs-by-t` on GitHub. Upload README.md, requirements.txt, .gitignore, and the nine weekly folders (excluding secret files and binary downloads). Commit changes. Open the repository link in a private browser window to confirm access. Submit that link to the assessment portal.
- Week 8 specifies a public link, not just a ZIP. Check the live submission portal for any additional instructions.

## Source mapping
Goldsmiths uploaded seminar sheets: W01 Workshop, W02 Sem(1), W03 Sem, WK04 Sem, W05 Sem, W08 Sem (internal Week 6), W06 Sem (internal Week 7), W07 Sem (internal Week 8), W09 Sem.
