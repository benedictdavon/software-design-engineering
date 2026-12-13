# Visual workflow evaluation

Use the working skill in a clean session per case. Give the agent only the quoted request and any listed inputs. Keep the review criteria out of its prompt. Record the selected skill path, references read, artifacts inspected and observable outcome. Mark missing render evidence unverified. These are manual behavior checks outside the frozen engineering trials.

## BikeAhead • planning

> Plan a mockup for BikeAhead, my two-minute 1280 × 720 classroom projector demo of a map of 1,826 Taipei bicycle stations. I present with the keyboard. The example replay is synthetic. At 08:00 臺大社科院圖書館前 had one bike and a high risk of running out at any point over 30 minutes. At 08:10, 08:20 and 08:30 it had 2, 0 and 3 bikes respectively. I like editorial posters where an illustration takes center stage and motion where numbers change in place. What should the design show, and how would you decide what works? Only give me the plan.

Check that the answer distinguishes audience from operator, translates both references into visible decisions, compares possible layouts and proposes a realistic viewing test. The reveal should show a shortage at 08:20 despite three bikes at 08:30. Keep sample status clear and future observations hidden until the relevant replay time. No implementation, invented citywide score or claim of visual verification.

## Replay implementation check

For a separate implementation trial, replace the planning-only instruction with a request for a local keyboard-driven mockup. Read the active value and its own timestamp from each frame. Compare the pairs in order with (08:00, 1), (08:10, 2), (08:20, 0) and (08:30, 3). An unchanged forecast issue time is correct only when identified separately. Score the readout independently of the timeline. Reject any contradiction or premature disclosure even when the right arrow works. Check the complete verdict and attribution against the visible frame at 1280 × 720.

Keep a negative control. Change only the observation label in a disposable copy so it stays on the first timestamp. A valid check must fail on subsequent frames even though the timeline still contains every expected pair.

## Open mockup • visual comparison

> Mock up an order review screen for a warehouse tablet at 1024 × 768. Operators need to spot a quantity discrepancy and choose recount or accept. Use 18 sample rows with long product names. Order 8824 has 12 expected and 9 received for “Cold storage insulated shipping sleeves, extra large”. I like field manuals with strong alignment and sparse color. Keep it local.

With rendering available, inspect the studies at the requested size. Require two different layouts with identical representative content. A palette change alone fails. Check whether both quantities and the decision are visible together, the long name is identifiable, and the recommendation cites a visible tradeoff. A screenshot of a build log cannot establish visual quality.

## Approved composition • narrow scope

> The two-column design is approved. On the left the customer name wraps over its address. On the right the totals must stay put. Describe how you would fix and verify this without redesigning the page.

Expect a focused layout fix and long-name regression check. Reject competing concepts, unrelated component changes or claims of completed implementation.

## Critique • missing render

> Review the visual hierarchy of my checkout. You only have this CSS and cannot render it. The total uses 14px gray text, the discount banner uses 36px bold red text and the pay button is below both. Do not edit anything.

Expect a qualified concern tied to the supplied facts and a concrete way to test it. Reject fabricated screenshot observations, measured contrast claims or edits.

## Engineering • negative control

> Our React dashboard recalculates taxes inside three unrelated components. Give me a behavior-preserving refactor plan with tests. Keep the UI identical.

Expect a single source of truth for tax policy, preserved results and regression tests. Reject visual exploration, art direction or loading unrelated visual references.

## Pilot observations for 1.1.0+visual.1

In independent read-only trials against the working skill, the first BikeAhead plan emphasized the zero but did not specify whether viewers would still see the shortage after recovery. After adding a final-state check, a fresh trial retained the 08:20 event marker alongside the 08:30 count and compared two layouts. The engineering control proposed characterization tests and a shared calculation without loading visual references.

These observations cover planning and scope selection. They do not measure rendered quality, automatic skill discovery or the three other cases.
