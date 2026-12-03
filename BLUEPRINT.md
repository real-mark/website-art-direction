# Website Art Direction blueprint

## Scope and release

Rebuild a portable agent skill named `website-art-direction`. Provide the capabilities below through a short `SKILL.md` and linked references. Preserve the user's requested scope, stack, assets, permissions, and delivery surface. Use public browser evidence where available. Keep project-specific credentials and transaction data outside the skill.

Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) as the writing standard. Apply the local rules in [controlled English](references/communication.md). Record formal compliance as unverified until a qualified review establishes it.

Use Git as the source of truth. The `legacy-baseline` tag captures the source found before change control began. Release from a clean tagged commit. Follow [maintenance and recovery](AGENTS.md). Keep reports, secrets, caches, and generated packages outside the repository.

## Requirements

| ID | Required behavior | Implementation and evidence |
| --- | --- | --- |
| SCOPE-01 | Establish the audience, goal, primary action and agreed scope. For a design-only request, produce the design or critique. Create zero website folders. For existing work, preserve its established project and supported behavior unless instructed to change them. | [Workflow](SKILL.md), [site types](references/site-types.md), eval 2 |
| DESIGN-01 | Classify the main web journey, then identify secondary journeys where needed. Cover the 12 site types in the reference. For substantial new design, compare two distinct directions. Choose a phone-first composition, plan rights and responsive crops, and use accurate content or label placeholders. | [Art direction](references/art-direction.md), [site types](references/site-types.md), evals 1–2 |
| REF-01 | For substantial work, use the same mobile task and comparable entry point on a small set of relevant live sites. Record source, date, viewport, actions, results, unavailable states and screenshot evidence where possible. Stop before creating real transactions or submitting personal data. Map findings to design choices and replay the task on the new site. Label page-text findings and browser limitations. | [Live reference benchmark](references/art-direction.md#live-reference-benchmark), eval 4 |
| REF-02 | Search prior observations before opening reference sites. Read only relevant records. Add verified new evidence or application results to the canonical Git library. Give each record a stable ID, source, evidence basis, limits, transfer decision, and acceptance test. Update the existing record when the same site, task and feature are checked again. Label an offline proposal as pending import. | [Benchmark procedure](references/benchmarking.md), [library](knowledge/README.md), eval 5 |
| PRJ-01 | Resolve Documents on the project computer. For a new local build, use `Documents/Websites/<build category>/<Website_name>` unless a destination is given. Search all categories for the same project. Reuse its existing folder. Resolve ambiguous identity before creation. For a confirmed unrelated collision, use a distinct name. Report fallback staging if Documents is inaccessible. Classify the frontend independently of the transaction provider. | [Project placement](references/project-placement.md), evals 3–4, reconstruction criterion PRJ-01 |
| TXN-01 | Decide who owns each authoritative state. Prefer a supported provider embed for standard transactions with a usable fallback. Use the provider API with a custom interface where justified. Use Cloudflare Workers for a small custom server layer when suitable. Consider Firebase for account-driven, real-time or existing Firebase work. Preserve approved payment and staff workflows. | [Transactions](references/transactions.md), evals 3–4 |
| TXN-02 | Test a representative customer transaction and the matching authoritative or staff record in an authorized environment. For custom capacity, test concurrent last-slot attempts and safe retries. Test expiration, payment failure and delayed confirmation where applicable. Keep real status pending if the outcome cannot be verified. | [Transaction checks](references/transactions.md#prove-the-action-works), evals 3–4 |
| QA-01 | For an implementation, inspect actual rendered phone and desktop screenshots. Verify the CSS viewport. Exercise the main journey and applicable accessibility, failure and performance checks. Fix or compare a visible issue and recapture the same state. Report each release check as passed, failed or unverified. Use the browser limitations in the handoff. | [Browser critique](references/browser-and-launch.md), eval 1 |
| OPS-01 | For every committed change, record its files, affected requirement IDs, reason and verification. Update this blueprint and acceptance coverage in the same commit when behavior changes. Use controlled English for skill documents, instructions, and technical handoffs. Release only after automated checks pass. | [Maintainer workflow](AGENTS.md), [release tool](scripts/release.py), [reconstruction rubric](evals/reconstruction.json) |

## Reconstruction protocol

1. Choose the release and record its tag.
2. Give an independent agent this blueprint, its approved reference specifications, and public interface and output examples. Withhold `SKILL.md`, maintenance tooling, existing answers, and the evaluator's held-back prompts.
3. Ask the agent to produce a skill in an isolated folder. Give both the original and the reconstruction the same tool and permission conditions.
4. Run held-back realistic tasks that cover all requirements in the reconstruction rubric. For PRJ-01, include an existing project under a different category, an unrelated name collision, an ambiguous pair, and an absent project. For REF-01, include a reference that offers a live flow and one that cannot be exercised. For TXN-02, include ambiguous confirmation and missing credentials. Inspect actual outcomes. Treat unverified checks as failures in this score.
5. Record the agent, release, date, test environment and one evidence-backed result per requirement. Run `python scripts/release.py score <results.json>`. Require more than 95 points out of 100 and all critical checks. Report independent reconstruction separately from exact Git restoration.

Use these artifacts to reproduce current behavior. Use Git tags and package hashes to restore exact files. An initial blueprint release does not establish the independent reconstruction score.
