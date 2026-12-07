# Week 03 — Authentication and Access Control

From the portfolio root, run the six workshop demonstrations with the project's activated environment.

    python Week_03/lab.py

| Section | What the code checks | Recorded outcome |
|---|---|---|
| 1. Password strength and entropy | Score length and character-class use and calculate a rough search-space estimate. | The short example scored 3/6. The common password scored zero even though the formula returned 37.60 bits. |
| 2. Password hashing | Time one MD5, SHA-256 and bcrypt hash on random input, then verify the bcrypt result. | MD5 took 55 µs, SHA-256 took 19 µs and bcrypt took approximately 345 ms. bcrypt verification succeeded. |
| 3. Salt and pepper | Compare unsalted hashes, hashes with two random salts and HMAC with a separate key. | Identical unsalted inputs matched. The two salts produced different hashes, and adding the pepper changed both outputs. |
| 4. TOTP | Verify a locally generated code and construct a provisioning QR in memory. The optional app check below uses a separate disposable account. | The automated code verified and the in-memory QR was created. The student confirmed successful verification with an authenticator app on 7 December 2026. |
| 5. Synthetic candidate comparison | Compare three self-generated random candidates against a digest made from the third candidate. | Both algorithms matched on attempt three. The recorded times were 10 µs for MD5 and 6 µs for SHA-256. |
| 6. Mock registration and login | Check correct credentials, wrong password, wrong code, malformed code, unknown username, duplicate signup and weak signup. | Correct credentials succeeded. The original run recorded all other rejections except malformed code, which was added and verified in the revised run. |

## What the timings show

The original assistant-run [evidence.txt](evidence.txt) records one measurement per algorithm. bcrypt took about 6,300 times as long as MD5 and 18,000 times as long as SHA-256 in that run. bcrypt is deliberately costly. MD5 and plain SHA-256 are fast general-purpose hashes and are unsuitable for password storage. Single measurements are sensitive to clock resolution, library overhead, machine load and bcrypt's work factor. The MD5 and SHA-256 results are too small and too sparsely sampled to establish a reliable speed ranking. The three-candidate comparison is a separate exercise and does not predict real-world guessing rates.

A unique salt makes identical passwords hash differently and prevents reuse of one precomputed lookup across accounts. A real pepper needs separate secret storage. The salted SHA-256 and HMAC examples illustrate those concepts. The mock login stores a bcrypt hash.

## What the entropy estimate assumes

The estimate is length × log₂(alphabet size). It assumes every character is chosen independently and uniformly from the inferred character classes. Human choices such as common words, repeated characters, predictable capitals and appended digits break that assumption. The generated example also has a fixed prefix. Its 16 random hexadecimal characters represent 64 bits from the eight random bytes, while the classroom formula returns about 131 bits. The formula therefore measures a hypothetical search space. The meter's score is a classroom heuristic. For passwords outside the supported printable ASCII classes, the function leaves the search-space estimate unavailable.

## Verify a disposable account with your authenticator

From the portfolio root, run:

    python Week_03/lab.py --verify-totp

On Windows, if the working folder's environment is already installed but inactive, use:

    .\.venv\Scripts\python.exe Week_03\lab.py --verify-totp

1. Open your authenticator's QR scanner and add **Week 03 disposable**. Use a local authenticator profile with sync or cloud backup off for this entry. The desktop window displays the QR directly from memory. Keep the window out of screenshots and screen sharing.
2. Type an intentionally incorrect value such as letters to confirm rejection, then type the current six-digit code from the app into the masked field. If the code is about to refresh, wait for the next one. A successful check displays **Verified** and clears the active account.
3. Close the window and remove the disposable entry from the app. In your coursework, record only the date, whether the app accepted the QR and whether the desktop check accepted or rejected each attempt. Leave out the QR, secret and codes.

## Authentication evidence and limitations

The original [evidence.txt](evidence.txt) is preserved and remains labelled here as assistant-run. The revised assistant-run test also rejected a malformed code. On 7 December 2026, the student confirmed that the disposable account worked with their authenticator app. The outcome of the manual rejection attempt was not reported. Input validation rejects blank usernames on registration, empty or oversized passwords, and codes that are anything other than six ASCII digits. bcrypt's input limit is 72 UTF-8 bytes.

This is an in-memory demonstration. It has no production account persistence, rate limiting, replay prevention, secret storage or recovery flow. The automated TOTP self-check and the personal authenticator-app check are separate observations.

## Personal reflection

I verified the disposable account by entering the current code from my authenticator app. The check worked, and it made me think about the value of checking authentication regularly. My test covered a valid code. The assistant-run tests separately checked incorrect credentials and malformed codes.
