# Evals

The 1.3.0 candidate extends the v1.2.0 fixtures. See [visual workflow](visual-workflow.md) for the independent design cases and scope controls. Preserve the previous fixtures when comparing versions. Check rendered results separately from delivery, behavior and architecture.

These are prompt and rubric fixtures, not executable benchmark repositories or evidence of improved agent performance. `trigger-queries.json` describes expected routing; `evals.json` describes behavior and review criteria.

For a lightweight development comparison, select six representative tasks (including a necessary-safeguards task, a no-op review, and an ordinary fix). Instantiate realistic repository snapshots and behavioral checks. Compare no skill, v1.1.0 (commit `8378c348a191f14a943a271955a877ed97a9b698`), and v1.2.0 with the same model, settings, tools, prompts and starting state. Run twice per task and condition (36 sessions). Keep the optional snippet absent across arms if measuring the skill alone; label any combined-package or snippet-only comparison separately.

Review every diff and outcome. Evaluate correctness and regressions first, then safety, scope, justified complexity, and efficiency. File/line counts and token use are diagnostic signals, not automatic quality scores. Keep hidden evaluator tests separate from editable repository tests; legitimate test maintenance is allowed. Record failures and infrastructure blockers separately, investigate correctness drops, and rerun ambiguous cases without mixing follow-up runs into the initial comparison.

This is a development benchmark, not a statistical performance claim. No live comparison has been run for v1.2.0.
