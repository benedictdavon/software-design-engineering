# Security Policy

## Supported versions

The default branch and latest tagged release are supported.

## Reporting a vulnerability

Use GitHub's private security advisory flow if it is enabled for the repository. If private advisories are unavailable, contact the repository owner through the public profile contact method instead of opening a public issue.

## Security notes

This skill is mostly instruction content. The included scripts:

- use the Python standard library or native browser APIs
- do not access the network
- do not execute shell commands
- inspect text geometry locally for frame checks without returning page text
- write output only when the user supplies an output path

Review script changes carefully before release.
