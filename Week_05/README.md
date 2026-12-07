# Week 05 — Web Security

This exercise reviews the output of a Wapiti scan against a disposable, locally hosted training application. Open the [original HTML report](wapiti_report/127.0.0.1_3000_12072026_0133.html) and read the [findings and coverage notes](findings.md). From this folder, run `python report.py` to locate the HTML report. The raw scan log remains in the working folder as wapiti_scan.log.

## Recreate the authorised local training environment

1. Use a workstation or isolated VM you control. Download the pre-packaged **OWASP Juice Shop 20.5.0** Windows x64 release matching your Node.js major version. The existing Windows setup uses Node.js **24.17.0**. Extract it to a disposable working directory outside the submission folder. [Juice Shop 20.5.0 release](https://github.com/juice-shop/juice-shop/releases/tag/v20.5.0) · [Official installation guide](https://help.owasp-juice.shop/part1/running.html)
2. Before starting, open the extracted copy's build/server.js. In the server startup call, ensure the host parameter is 127.0.0.1, so the call starts with server.listen(port, '127.0.0.1', ...). Keep port 3000 available and leave port forwarding disabled. Start the application from the extracted package directory with npm start.
3. In a second PowerShell window, run the listener check below. Confirm LocalAddress is 127.0.0.1 for the Juice Shop listener, then open http://127.0.0.1:3000/ to check that the training landing page loads. Stop the process if it is listening on a non-loopback address.
4. Use disposable training data. Keep the scope on the local instance authorised for this exercise. Stop the app with Ctrl+C in the startup terminal when finished, and check that its listener has gone.

    Get-NetTCPConnection -State Listen -LocalPort 3000 |
        Select-Object LocalAddress, LocalPort, OwningProcess

## Reflection notes from the assistant-run test

The scanner flagged seven JavaScript paths for review. The recorded follow-up on one path returned different content types while the retrieved JavaScript hash prefix stayed the same. This showed why a status code alone gives limited evidence about whether an HTTP method performed an action. Eight skipped requests and the lack of authenticated coverage also limit what this scan can establish. 

**Pending:** A personal observation about the report or an authorised exercise.
