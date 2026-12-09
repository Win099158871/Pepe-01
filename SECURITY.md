# Security / Seguridad

This experimental preview trusts the local Python interpreter, source code, catalog and operator. The approval digest binds task bytes but is not authentication. Local modules are ordinary Python code with the operator's privileges, not a sandbox. Do not add untrusted code. Use a trusted local directory and new output file. Receipts are not signed or crash-atomic. No remote execution, credentials or network transport are implemented. Report suspected vulnerabilities privately to the repository owner; no private reporting channel has yet been verified.

Esta versión no ofrece aislamiento, autenticación ni recuperación durable. Revisar el código local y no utilizar datos sensibles.
