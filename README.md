# Applied Crypto Lab

Hands-on lab covering the cryptography a security engineer meets every day:
how trust is built (hashes, signatures, certificates), how it breaks
(bad randomness, weak keys, stolen signing keys) and how organisations
migrate to post-quantum algorithms.

Everything runs locally on keys I generate myself, for learning purposes.

## Why this lab exists

In late 2026, rumours of a broken RSA-2048 spread online. None were
verified, but the question is practical: if a public-key algorithm falls,
what actually breaks, and what is the engineering response? This lab
answers that by building each piece and then breaking it in a controlled way.

## Modules

- [ ] 01 Hashing: integrity, avalanche effect
- [ ] 02 Digital signatures: sign, verify, and what a forged signature means
- [ ] 03 Private CA: issue and inspect TLS certificates with OpenSSL
- [ ] 04 SSH: key types, Ed25519 migration, key hygiene
- [ ] 05 Post-quantum: hybrid TLS (X25519MLKEM768) and ML-DSA keys
- [ ] 06 Crypto inventory: scan certificates and flag weak or legacy algorithms

## Setup

    python3 -m venv venv && source venv/bin/activate
    pip install -r requirements.txt

Tested on Ubuntu (WSL2), Python 3.14, OpenSSL 3.5.

## Safety

Experiments use only self-generated test keys. Key files are excluded
via .gitignore and never committed.
