# Security Basics

## Vulnerability, Threat, and Risk

- **Vulnerability:** a weakness in a system, code, configuration, or process that could be exploited. Example: a login that builds SQL by concatenating user input.
- **Threat:** someone or something that could exploit a vulnerability, such as an external attacker, a malicious insider, or automated scanners on the internet.
- **Risk:** the chance that a threat exploits a vulnerability, combined with the harm it would cause. A vulnerability with no reachable threat carries low risk; the same flaw exposed on the internet carries much higher risk.

Do not treat these terms as synonyms. Naming a vulnerability is not the same as rating its risk.

## CIA Triad

- **Confidentiality:** prevents unauthorized access to information.
- **Integrity:** protects data and systems from unauthorized or unintended modification.
- **Availability:** keeps authorized users able to access systems and data when needed.

When assessing a vulnerability, identify how it affects confidentiality, integrity, and availability. A flaw may affect more than one area.

## Risk Assessment

Use three core dimensions:

- **Probability:** how likely the vulnerability is to be exploited. Consider exposure, attacker skill, existing controls, and known exploit activity.
- **Impact:** what harm could result if it is exploited. Consider data exposure, fraud or alteration, operational disruption, and effects on users or the organization.
- **Severity:** the overall priority based on probability and impact. State whether the evidence supports a low, medium, high, or critical rating, and explain the uncertainty.

Keep the conclusion evidence-based. Facts, assumptions, and unknowns should be clearly separated.

## Response Priorities

- **Immediate mitigations:** reduce exposure quickly, such as disabling the vulnerable feature, restricting access, adding validation or monitoring, changing credentials, or applying a temporary network control.
- **Permanent fixes:** remove the root cause through secure design, patches, configuration changes, validation, least privilege, or architectural improvements.
- **Verification:** test the fix, confirm related systems are protected, and monitor for recurrence.

## Remediation Reasoning

A useful remediation explanation identifies:

- Which threat or attack path the action blocks.
- Which CIA property it protects.
- Why the action works at its control point.
- Which residual risk remains.
- How to verify that the control is effective.

Prefer this reasoning over presenting a patch or configuration change without context.

## Good Practices

- **Never trust input:** use parameterized queries and validate data on the server side.
- **Least privilege:** give users, services, and database accounts only the access they need.
- **Protect secrets:** store passwords with a slow hash (bcrypt, Argon2) and keep credentials out of the code.
- **Reduce exposure:** close ports and disable services that do not need to be reachable.
- **Keep systems updated:** apply security patches and track dependency versions.
- **Log and monitor:** record authentication attempts and alert on unusual behavior.
- **Defense in depth:** do not rely on a single control; combine layers.
- **Test only with authorization:** use your own lab systems; never test third-party systems without permission.