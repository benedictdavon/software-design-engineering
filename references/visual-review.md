# Reviewing a rendered interface

Inspect the actual output in its intended context. A supplied screenshot supports conclusions about that frame. Interactions, off-screen states and other sizes require their own evidence. For a critique, stay read-only and use the evidence available.

## Inspect in two passes

First judge the composition without relying on the implementation rationale or automated scores. Compare alternatives at the same scale and with identical content. For an approved design, compare the implementation directly against it.

| Question | Evidence to look for | If it fails |
| --- | --- | --- |
| What attracts attention first? | At a glance or reduced scale, the intended subject or action dominates | Reduce competing chrome, move supporting details or redistribute space |
| Can the viewer follow the task? | Related information stays together and the next action is recognizable | Regroup the sequence or expose the missing decision |
| Does the design fit this product? | The main content, labels and interactions reflect the actual task | Replace interchangeable filler with useful domain evidence |
| Does the chosen reference survive? | Specific relationships such as scale, alignment, cropping or timing match the intended principle | Correct the relationship before adding decoration |
| Can someone read the key state? | At intended size, dense labels, long names, units, focus and outcomes remain clear | Change placement or information priority before shrinking type |
| Does the result explain the change? | Selection, time and context remain identifiable before and after | Maintain a stable anchor and emphasize what changed |

Then check behavior and accessibility. Exercise the relevant path at the requested sizes with representative content. Inspect focus, keyboard and pointer access, contrast, zoom, clipping, scrolling and reduced motion where applicable. Include meaningful loading, empty, error or extreme states when they can alter the design. Record which checks actually ran.

## Check the result after interaction

For a build, exercise the actual controls and inspect the changed state. Compare the selected item, value, unit, time and status wherever repeated. Verify that unrelated rows and fixed comparison points stay unchanged. For reversible actions, return to the initial state. Report specific states checked and any gaps.

Read the final screenshot as a new viewer. In your test notes, quote the complete readout with units, every label claiming to be current, and any next-action instruction. Compare each quote with the actual state and enabled controls. Use the rendered text of the whole screen to find stale captions outside the updated component. A request for work can leave the underlying issue unresolved. In working tools, remove invented filler that explains neither the task nor its state. Preserve required copy.

Inspect the longest result at the smallest requested size. Check the visible edges of the result text, action and labels against the viewport, fixed panels and clipping parents. A page can report zero overflow while hiding its conclusion. For a fixed presentation, reserve room for the outcome before the reveal. For a scrolling page, verify the new content is discoverable and reachable.

For a fixed-size web view with an authorized browser test runner, evaluate the bundled [frame checker](../scripts/check_frame.js) after the first render and after the longest reveal. For example, in Playwright with Node, pass the skill directory as `skillDir` and use the existing page.

```js
await page.evaluate(() => document.fonts.ready.then(() => true))
const { readFileSync } = await import("node:fs")
const { join } = await import("node:path")
const result = await page.evaluate(readFileSync(join(skillDir, "scripts/check_frame.js"), "utf8"))
console.log(result)
```

Match the flagged coordinates to the screenshot. Confirm essential content is actually visible. Intentionally offscreen text can be flagged. Missing elements, overlays, canvas drawings, nested documents and visual quality need direct inspection. For scrolling pages, inspect the reachable content instead of requiring everything above the fold. Keep the check in the test environment.

## Decide whether to revise

Prioritize failures that obscure the primary action, distort evidence or make the result unreadable. A passed build, contrast scan or checklist cannot settle these questions. A familiar layout is appropriate when it supports the task.

- If every option has the same failure, reconsider the shared assumption. For instance, if a persistent inspector obscures a comparison, test an inline expansion or a separate detail state.
- If the composition works, fix local defects in type, spacing, labels or feedback. During implementation, render the same case again to verify the change. Stop once the task is legible and the relevant constraints hold.
- In a critique, identify the affected state and visible symptom, explain its impact and propose a specific correction and retest. Avoid generic style preferences and invented precision.

Report the strongest evidence concisely. For a build, include the chosen direction, important tradeoff, actual views inspected and any unresolved limitation. For a review, lead with the highest-impact finding. Distinguish a simulated viewing distance from a physical projector test. If you cannot view a render, identify source-based hypotheses and leave visual quality unverified.
