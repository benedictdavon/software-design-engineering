# Visual design decisions

Apply this section only when the task involves visual judgment. Skip it for engineering-only work, including behavior-preserving UI refactors.

- **Open design or redesign.** Use [visual design](visual-design.md) to translate the brief into a reading order. For each independent surface, compare two different rendered compositions at the same size and density before committing. Respect requests for one direction. For plans, describe the comparison. In working tools, give the task itself priority over slogans and decorative copy.
- **Approved designs and scoped refinements.** Preserve the specified composition and design system. Verify the affected states without reopening unrelated choices.
- **Evidence and demos.** Use [data visualization](data-visualization.md) for density, location and change over time. Derive every displayed value, unit, timestamp and status from the same selected record. Keep the original comparison point distinct.
- **Visual review.** Use [visual review](visual-review.md) to compare and verify renders. Exercise the key path. Check each reading with its labels against the source. For interactive work, transcribe the final readout, active marker and action hint from the render. Reconcile them with the available controls before reporting success. For fixed screens, check the longest result with the [frame checker](../scripts/check_frame.js) when available and inspect its screenshot. Fix contradictions or clipped evidence before polishing. If rendering is unavailable, mark visual conclusions provisional.

Keep critiques and plans read-only. A mockup request authorizes the mockup, with product implementation and publication left to the user's scope. Use specialist tools only where needed.
