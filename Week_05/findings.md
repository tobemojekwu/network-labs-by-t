# Week 05 — Wapiti scan findings

The assistant ran Wapiti 3.3.5 on 7 December 2026 against a user-authorised OWASP Juice Shop 20.5.0 training instance on loopback at http://127.0.0.1:3000/. The [original HTML report](wapiti_report/127.0.0.1_3000_12072026_0133.html) records a scan time of **01:33:10 UTC** and folder scope. The closing line of the original local scan log, wapiti_scan.log, names the same timestamped file. The server was stopped after testing.

## Coverage

The log lists eight discovered URLs and forms in aggregate. The listed requests are the root page and seven JavaScript assets. It separately reports **eight requests skipped due to network issues**. The log does not identify which requests were skipped, so that count cannot be mapped one-to-one to the discovered URLs.

Wapiti launched its CSRF, SQL injection, XSS and HTTP methods modules. The recorded run used a non-headless crawl, a 90-second scan limit and a 30-second per-module limit. It did not exercise authenticated functionality. The shallow crawl of a JavaScript-driven application and the skipped requests limit what can be inferred about API endpoints, forms and other user flows.

## Seven informational HTTP-method alerts

Wapiti emitted one informational entry per path. On each path it observed HTTP 200 responses for POST, PUT, PATCH and DELETE, and the log records that the response bodies differed from GET. The entries concern seven JavaScript asset URLs.

| Path | Report classification |
|---|---|
| /chunk-ChpS9ZCw.js | Informational |
| /chunk-DBPdFzgj.js | Informational |
| /chunk-DUxhVIAN.js | Informational |
| /main.js | Informational |
| /polyfills.js | Informational |
| /rolldown-runtime-BoHGiXSq.js | Informational |
| /scripts.js | Informational |

The previously recorded manual follow-up covered **only /main.js**. GET returned JavaScript. The four other methods returned HTML. The JavaScript retrieved with GET had the same recorded SHA-256 prefix, fb1826ca37a7dfe5, before and after. The follow-up is documented as a separate observation from the automated scan.

An HTML response is consistent with an application fallback, although the routing cause was not verified. The observations establish a difference in responses and no observed change to the retrieved JavaScript. They do not establish unauthorised modification, deletion, access-control bypass or any other confirmed vulnerability. For a production service, review whether static routes should explicitly reject unsupported methods, and check that state-changing routes enforce authorisation. The limited scan recorded zero SQL injection, XSS and CSRF alerts.

## Report files

Keep the original HTML alongside [css/style.css](wapiti_report/css/style.css), [js/app.js](wapiti_report/js/app.js) and [logo_clear.png](wapiti_report/logo_clear.png). The HTML references them by relative path. The original HTML was preserved byte for byte.
