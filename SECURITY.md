# Security Policy

## Supported versions

The current `main` branch and latest tagged release are supported.

## Reporting a vulnerability

Open a private security advisory on GitHub if available, or contact the repository owner directly.

## Security notes

This skill is mostly instruction content. The included scripts:

- use only the Python standard library
- do not access the network
- do not execute shell commands
- do not read secrets
- write output only when the user supplies an output path

Review script changes carefully before release.
