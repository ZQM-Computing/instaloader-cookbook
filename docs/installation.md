# Installation and runtime prerequisites

## Offline pattern

The bundled Instagram post fixture is flattened using Python's standard library. It does not require Instaloader, an Instagram account, a session, credentials, or network access:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Instaloader tool

The README lists Instaloader in historical fleet Python tooling but does not pin a version or dependency set. Use the official [Instaloader project](https://github.com/instaloader/instaloader), select an exact release, verify Python compatibility and package provenance, and install in an isolated virtual environment. Record exact versions before claiming reproducibility.

Authenticated collection is explicitly session-gated. Do not request or store session cookies in this workflow. Collect only public data you are permitted to access and process; respect Instagram's terms, rate limits, and privacy constraints. Do not bypass access controls or run bulk collection during installation verification.

**Status: offline fixture runnable; Instaloader versioned install and live platform behavior remain unverified.**
