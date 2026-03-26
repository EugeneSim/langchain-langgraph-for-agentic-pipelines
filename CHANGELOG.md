# Changelog

## 0.1.0 - Initial release

- Built a domain-locked AGI buildout bottleneck analyst using LangChain and LangGraph.
- Added interactive MCQ CLI wizard with built-in sample prompts for first-time users.
- Integrated live Groq-backed specialist analysis with safe token limits and robust fallback behavior.
- Implemented staged graph flow (scope, retrieval, specialist analysis, critic, scenarios, synthesis report).
- Upgraded report output to include executive summary, dependency-chain context, recommendations, and risk mitigations.
- Added project security and governance scaffolding (`.env.example`, `.gitignore`, Cursor rules, mistakes log).
- Added reproducible setup/bootstrap and test coverage for graph flow, scope deflection, CLI wizard, and report contracts.
