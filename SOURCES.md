# Sources, Licenses, and Attribution

This repository contains a curated snapshot of **159** upstream skill definitions. Each imported skill has a `SOURCE.md` file with its exact upstream file URL and pinned revision. Upstream `SKILL.md` bodies were retained; eight Google Stitch namespace-style names were normalized to Agent Skills-compatible names while leaving their instructional bodies unchanged.

## Imported collections

| Collection | Upstream repository | Skills | License identified in imported snapshot | Pinned upstream commit |
|---|---|---:|---|---|
| Anthropic | https://github.com/anthropics/skills | 18 | Apache License 2.0 (per-skill LICENSE.txt) | `719bc4d770751e89b8937629f83a2f87bcdef070` |
| Supabase | https://github.com/supabase/agent-skills | 2 | MIT | `c9be0e931b7930f7d02126d04774d904c381e7d7` |
| Google Labs Stitch | https://github.com/google-labs-code/stitch-skills | 16 | Apache License 2.0 | `5f0a59a4b58fd4e1eac60b95447bfb8005412902` |
| Expo | https://github.com/expo/skills | 25 | MIT; Expo Animation has an additional skill-specific MIT notice | `759923e0f388dbdab41d014a47fbf87a74bf6621` |
| Trail of Bits | https://github.com/trailofbits/skills | 98 | CC BY-SA 4.0 | `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5` |
| **Total** | | **159** | Multiple licenses; see notices below | |

## License notices

- **Anthropic:** each imported skill carries its original `LICENSE.txt` in that skill folder.
- **Supabase:** [MIT notice](LICENSES/supabase-MIT.txt).
- **Google Labs Stitch:** [Apache 2.0 notice](LICENSES/google-stitch-Apache-2.0.txt).
- **Expo:** [repository MIT notice](LICENSES/expo-MIT.txt), [Expo plugin MIT notice](LICENSES/expo-plugin-MIT.txt), and the [Expo Animation skill-specific notice](skills/expo-animation/LICENSE).
- **Trail of Bits:** [CC BY-SA 4.0 notice](LICENSES/trailofbits-CC-BY-SA-4.0.txt). Attribution is included in individual `SOURCE.md` files. If adapting and distributing this material, follow the license's ShareAlike terms.

**There is no single license for this whole repository.** Each imported work remains subject to its own upstream license and attribution requirements.

## Not copied

- https://github.com/vercel-labs/agent-skills — the checked repository snapshot did not expose a repository-level or per-skill license file, so its contents were not copied.
- https://github.com/remotion-dev/skills — the checked repository snapshot did not expose a repository-level or per-skill license file, so its contents were not copied.
- Anthropic's `doc-coauthoring` and its generic template were not imported because no per-skill license was present for them in the checked snapshot.

These are deliberate copyright-respecting exclusions, not claims that the upstream projects are unusable.

## Import limitations

The import mirrors each eligible `SKILL.md`, provenance note, and applicable license notice. It does not mirror all companion scripts, reference documents, images, or templates. Some instructions may point to such files; use the original URL in each `SOURCE.md` to retrieve the complete upstream package.

Snapshot date: **2026-12-24**.
