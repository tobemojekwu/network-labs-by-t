# Portfolio completion report

Audit date: 7 December 2026. The original local worksheets were identified by their internal headings. The Week 08 e-portfolio marking criteria and public link requirement were verified from NSSec_W07_Sem.pdf, pages 1?3. See the [current portfolio checklist](Week_08/portfolio_checklist.md) for the rubric-based self-assessment and remaining gaps.

Status meanings: **PASS** = the specific documented check has recorded evidence or was verified in this audit; **PARTIAL** = some work or evidence exists but has a stated gap; **NOT TESTED** = no corresponding test is recorded; **MANUAL ACTION REQUIRED** = the student or original source is needed. PASS does not mean personal execution or complete worksheet compliance.

## Week 01 — foundations and career

| Exercise | Status | Evidence or outstanding action |
|---|---|---|
| CIA case studies and security concepts | PARTIAL | Six incidents, explanations and sources are in `Week_01/README.md`; original worksheet coverage is unverified. |
| Three job postings and employer research | PASS | The Week 01 career research table consolidates three researched roles, employer context, and verified or qualified selection criteria. |
| Skills gap analysis and priorities | PARTIAL | Three Developing ratings are confirmed and three development priorities are documented. Specific personal evidence and final employer suitability still need confirmation. |
| Reflection | MANUAL ACTION REQUIRED | A 50–80 word evidence-based draft exists; add your own learning. |

## Week 02 — network security

| Exercise | Status | Evidence or outstanding action |
|---|---|---|
| RSA key generation and local AES/TCP exchange | PASS | Assistant-run generation and round trip are recorded in `Week_02/evidence.txt`; the decrypted message matched. The demo does not authenticate ciphertext or verify public keys. |
| Peer comparison and joint reflection | MANUAL ACTION REQUIRED | Discussion date, shared gaps, partner strength, feedback and joint reflection are blank in `peer_feedback.md`. |
| Reflection | MANUAL ACTION REQUIRED | Draft cites the assistant-run result; add personal observations if appropriate. |

## Week 03 — authentication

| Exercise | Status | Evidence or outstanding action |
|---|---|---|
| Strength and estimated entropy | PASS | Assistant-run sanitised results in `Week_03/evidence.txt`; estimate assumes random characters. |
| MD5, SHA-256, bcrypt, salt and pepper | PASS | Digest lengths, bcrypt verification and hash comparisons recorded; no claim of production password-storage suitability for plain SHA-256. |
| TOTP and in-memory QR | PASS | The student confirmed successful disposable authenticator-app verification. The QR and secret stayed outside the submission. |
| Controlled dummy comparison | PASS | Synthetic MD5 and SHA-256 comparisons each found the dummy target on attempt three. |
| Registration and successful/unsuccessful login | PASS | Correct login and rejection of wrong password, code, user, duplicate and weak registration recorded. Production safeguards are incomplete. |
| Reflection | MANUAL ACTION REQUIRED | Add personal observations without publishing credentials. |

## Week 04 — defensive simulation

| Exercise | Status | Evidence or outstanding action |
|---|---|---|
| SHA-256 baseline and changes | PASS | The Week 04 README links the new assistant-run transcript and both generated CSV files. |
| Inert signature detection | PASS | Recorded matches are harmless text, not malware execution. |
| In-memory propagation model | PASS | The Week 04 README links a labelled graph of the two recorded in-memory simulations. |
| Synthetic anomaly monitoring | PASS | Recorded output and `alerts.csv` flag demo-B; the threshold is illustrative. |
| Reflection | MANUAL ACTION REQUIRED | Add personal observations; interpret limitations and false positives. |

## Week 05 — web security

| Exercise | Status | Evidence or outstanding action |
|---|---|---|
| Wapiti installation and authorised scan | PARTIAL | Assistant-run local Juice Shop scan, log and HTML report exist. Eight requests were skipped, and authenticated functionality was not covered. |
| Alert review and mitigations | PASS | The Week 05 findings record seven informational method alerts and one follow-up. The definitive HTML and its assets are identified, and the blank template was removed. |
| Other injection or upload challenges | NOT TESTED | No confirmed individual XSS, SQL injection, SSRF or file-upload challenge is evidenced; verify which the original worksheet requires. |
| Reflection | MANUAL ACTION REQUIRED | Draft describes the actual limited scan; add personal authorised observations. |

## Week 06 — static binary analysis

| Exercise | Status | Evidence or outstanding action |
|---|---|---|
| Procmon acquisition and hashes | PASS | Microsoft download, assistant-run MD5/SHA-1/SHA-256 results and unchanged SHA-256 are recorded; executable was not run. |
| Strings, PE headers and imports | PASS | Assistant-run evidence and `extracted_strings.txt` are present. |
| Candidate URLs/IPs and YARA | PASS | Candidates and an `http` demonstration-rule match are recorded; neither proves malicious activity. |
| Symbolic execution | N/A | The Week 06 worksheet uses this term in its title. The practical instructions cover static inspection and do not set a separate symbolic-execution task. |
| Reflection | MANUAL ACTION REQUIRED | Add a personal interpretation of the recorded evidence. |

## Week 07 — penetration testing

| Exercise | Status | Evidence or outstanding action |
|---|---|---|
| Local DNS, HTTP headers and white-box comparison | PASS | Assistant-run localhost-only output in `Week_07/evidence.txt`. |
| Local fixed-port checks | PASS | The temporary service port was open and four selected ports not reachable during the test; this is not a full scan. |
| Nmap service scan | PASS | Python-Nmap reported the disposable loopback HTTP service open and the listener was verified closed after shutdown. See Week_07/nmap-evidence.txt. |
| IP metadata exercise | PASS | Week 07 records passive DNS, public IP metadata and ARIN allocation data for approved example.com, plus limitations. |
| Reflection | MANUAL ACTION REQUIRED | Add personal observations and limits of the local check. |

## Week 08 — assessment and feedback

| Exercise | Status | Evidence or outstanding action |
|---|---|---|
| Assessment brief and First-Class criteria | PASS | Verified from NSSec_W07_Sem.pdf, the Week 08 worksheet, pages 1?3. |
| Actual feedback and response | MANUAL ACTION REQUIRED | Feedback, improvement and remaining-action fields are blank; do not invent them. |
| Portfolio checklist | PASS | The Week 08 checklist maps the verified 21?24 band to current evidence and remaining gaps. |
| Reflection | MANUAL ACTION REQUIRED | Add genuine feedback and your own response. |

## Week 09 — generative AI security

| Exercise | Status | Evidence or outstanding action |
|---|---|---|
| Ollama and two models | PASS | Local service and requested models were available for the recorded assistant-run tests. |
| Baseline and direct/indirect instruction conflicts | PASS | Both model outputs and timings are in `evidence_smollm2_utf8.txt` and `evidence_qwen.txt`. |
| Misleading context and fresh control | PASS | Synthetic results recorded; this is not training-data poisoning. |
| Fictional identity and repeated queries | PASS | Recorded simulated responses do not prove memorisation or model extraction. |
| Comparison and defences | PARTIAL | Actual results and suggested measures are documented; the original blank comparison template remains above them and personal interpretation is outstanding. |
| Reflection | MANUAL ACTION REQUIRED | Add your own observations after reviewing or repeating tests. |

## Technical and publication audit

- PASS: all nine weekly Python scripts parsed successfully with Python 3.12.10. This is syntax validation, not a fresh end-to-end execution of every script.
- PASS: all nine imports corresponding to `requirements.txt` are available, and `pip check` reports no broken installed requirements. The Python Nmap binding does not include the Nmap executable; Wapiti, Procmon and Ollama are separate external tools or services.
- PASS: all nine weekly folders and README files are present, and the root README links to them. All nine reflection drafts have personal-input prompts. Original PDF alignment remains unverified.
- PARTIAL: a targeted pattern search of portfolio text for private-key headers and common token formats found no matches outside excluded local files. This is not a comprehensive secret or personal-data review. `Week_02/private_key.pem` exists locally; the root ignore file excludes `.pem`, `.exe` and `.zip` files. The workspace has no `.git` directory, so tracked-file and history checks could not be performed. Browser uploads do not enforce `.gitignore`.
- PARTIAL: the local Windows username was redacted from the results-folder line in `Week_04/evidence.txt` before publication; the test results were preserved. Review reports, logs, extracted strings and other files for personal data or secrets; do not assume the pattern search finds everything.
- PARTIAL: local generated items include the private and public keys, Python installer and installation logs, virtual environment, local Python installation, Juice Shop archive and unpacked application, Wapiti session data, and Procmon archive and executable. These remain on disk; no existing work was deleted. Do not upload those local dependencies, keys, executables, archives or session data. Review `ASSISTANT_TEST_LOG.txt` and partial/superseded model output for relevance rather than presenting old failures as current results.
- MANUAL ACTION REQUIRED: obtain the actual assessment instructions, confirm disclosure and personal-evidence rules, complete the personal items above, verify all links and review the final public repository before submission.
