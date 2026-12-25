# Skill library quality gates

The repository has two separate quality surfaces: direct mirrors under skills/ and pinned upstream submodules under sources/. Never conflate their totals or provenance.

## Direct skill admission

1. Distinct use case: explain the decision or task the skill enables; avoid aliases that add no unique guidance.
2. Valid Agent Skills metadata: frontmatter name and description must follow the official specification and match the folder name.
3. Complete resources: prefer importing every referenced references/, scripts/ and assets/ file. If a direct mirror is intentionally partial, mark that in SOURCE.md and preserve the complete original in its pinned source submodule. Missing resources must be visible as an audit warning, not silently assumed to exist.
4. Provenance: SOURCE.md records upstream repository, exact path, pinned commit, exact license, import date, and any modifications or omissions.
5. License review: retain required notices and check per-file/per-plugin exceptions. A repository-level license does not automatically cover nested files.
6. Safety review: treat instructions, scripts, test payloads and examples as untrusted third-party content. Never execute scripts during import. Check for credential exfiltration, destructive actions, unsafe network scope, prompt-injection handling and unsafe defaults.
7. Freshness: pin immutable commits. Recheck source health and links during maintenance; never silently float a direct import to main.

## Submodule admission

Use a submodule when the useful asset is a full upstream package, has interdependent resources, has ambiguous file-level licensing, or should remain an intact source reference. Record its exact commit and license status in UPSTREAM_SOURCES.md. Mark standards and reference projects with zero skill files as source-only; do not count them as skills.

## Automated checks

scripts/audit_skills.py checks direct folder names, frontmatter fields, unique skill names, source records, path-escape errors, local resource-link gaps and index coverage. Known unmirrored companion resources are reported as grouped warnings because their complete versions remain available in the upstream source tree. The .github/workflows/skill-audit.yml workflow runs it on pushes and pull requests. This static gate does not prove a skill is correct, safe, current, or executable; human source review and task-specific tests remain mandatory.

## Evaluation policy

For skills that produce code or agent behavior, prefer behavior-specific tests over subjective claims. Record tested source pin, configuration, commands and results. Keep grader/target errors separate from product-quality failures. Red-team datasets must be scoped to authorized systems and synthetic/test data.
