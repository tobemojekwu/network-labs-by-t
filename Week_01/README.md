# Week 01: Foundations of Computer Security

## CIA case studies (worksheet pp. 3–4)
| Incident | Primary impact | Reason | Secondary impact |
|---|---|---|---|
| Equifax | Confidentiality | Personal and financial records were accessed without permission. | Further misuse may affect integrity. |
| Stuxnet | Integrity | Control behaviour was altered. | Equipment disruption affected availability. |
| Dyn DNS | Availability | Excess traffic prevented access to services. | No confidentiality loss established by the worksheet. |
| Colonial Pipeline | Availability | Pipeline operations were shut down. | Ransomware may also compromise integrity and confidentiality. |
| MOVEit | Confidentiality | Sensitive data was stolen through file-transfer software. | Other impacts are not established here. |
| SolarWinds | Integrity | A trusted software update was altered. | Subsequent unauthorised access threatens confidentiality. |

Passive attacks observe information; active attacks change data or disrupt services. Least privilege limits access, and defence in depth avoids reliance on one control.

### Accuracy review and sources

These are reasonable primary classifications, not claims that each incident affected only one CIA property. The worksheet itself is not included in this workspace, so its full requirements and wording still need to be checked against the original.

- **Equifax:** Confidentiality is supported by the exposure of personal information. The integrity consequence in the table is a possible consequence of misuse, not a confirmed change to Equifax records. [FTC](https://www.ftc.gov/enforcement/refunds/equifax-data-breach-settlement).
- **Stuxnet:** Integrity is a good choice because malicious code changed industrial controller behaviour. Equipment damage can also affect availability. [MITRE](https://attack.mitre.org/software/S0603/).
- **Dyn DNS:** Availability is the main impact: a DDoS attack disrupted DNS resolution for affected services. The absence of evidence of data disclosure in this example does not prove no confidentiality impact ever occurred. [Cloudflare incident analysis](https://blog.cloudflare.com/how-the-dyn-outage-affected-cloudflare/).
- **Colonial Pipeline:** Availability is supported by the operator's precautionary shutdown after the ransomware attack; do not assume the attackers directly disabled pipeline control equipment. Other CIA impacts require evidence specific to this incident. [US Department of Energy](https://www.energy.gov/ceser/colonial-pipeline-cyber-incident).
- **MOVEit:** Confidentiality is supported by data theft following exploitation of MOVEit Transfer. Other effects depend on the affected organisation and evidence. [CISA and FBI advisory](https://www.cisa.gov/sites/default/files/2023-06/aa23-158a-stopransomware-cl0p-ransomware-gang-exploits-moveit-vulnerability_0.pdf).
- **SolarWinds:** Integrity is supported by malicious code being inserted into software updates; subsequent access could compromise confidentiality. [CISA](https://www.cisa.gov/sites/default/files/publications/AR21-134A_Remediating_Networks_Affected_by_the_SolarWinds_and_Active_Directory_M365_Compromise.pdf).

Confidentiality means restricting information to authorised parties; integrity means protecting information and systems against unauthorised alteration; availability means authorised users can access information and services when needed. A passive attack observes without altering the target, while an active attack alters, injects or disrupts. Least privilege gives users and processes only the access needed for their tasks; defence in depth uses multiple complementary safeguards so one failure does not remove all protection.

## Career research (worksheet pp. 5–6)
The [career research table](career_research.md) compares three graduate consulting roles. My current ratings, project context and development priorities are recorded there.

## Personal reflection

Confidentiality, integrity and availability stood out to me as foundations of cyber security. In the career research, I could see how those ideas connect to the skills consultants need to assess risk and explain controls. I am particularly interested in compliance, risk and evidence review.

**Pending:** My observation on one specific CIA case and my final employer-fit assessment.
