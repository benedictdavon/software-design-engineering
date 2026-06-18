# Software Engineering Defaults

Use these defaults for all coding-agent work in this repository:

- Inspect existing patterns before creating new ones.
- Keep routes/controllers thin.
- Keep UI/components free of domain rules where practical.
- Keep business rules in one canonical place.
- Hide database, provider, API, prompt, and file-format details behind stable interfaces.
- Prefer clear names over clever code.
- Do not add abstractions that only pass through calls.
- Add or recommend tests for risky behavior.
- Do not claim tests passed unless they actually ran.
- State assumptions, tradeoffs, and remaining risks in final reports.

For deeper reviews, invoke the `software-design-engineering` skill explicitly.
