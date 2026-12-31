# Changelog

All notable changes to the Team Durham harness will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.7.0] - 2026-12-31

### Added
- Client campaign workflow with seven story pairs, free practice checks and a calendar builder that protects existing revisions.

## [0.6.0] - 2026-12-24

### Added
- Hook and CTA preflight before marketing production, with separate attention
  and action rankings, delivery checks and private test design. The offline
  calculator scores declared judgments and keeps blocked candidates out of the shortlist.
- Industry evidence checks and a sensitivity analysis for competing editorial priorities.

## [0.5.0] - 2026-12-24

### Added
- Seven marketing skills for customer intelligence, offer architecture, pricing,
  marketing strategy, conversion review, interactive experiences and lead magnets.
- Shared decision rules, candidate evaluation cases and a dependency-free pricing
  calculator with regression checks. The seven existing roles retain ownership.

### Changed
- Keep client evidence in the authorized project and separate journey findings
  from brand readiness scores. Preserve creative and release approvals.

## [0.4.6] - 2026-10-20

### Fixed
- Preserve Kotler's eight-choice domain menu as selectable Codex chat items, with
  native choices or rendered bullets on other hosts.
- Require the five-field closing reflection after substantive replies and carry
  Kotler's voice and this contract through follow-ups, handoffs, and compaction.
- Keep reflection reporting separate from authorized memory writes and
  human-approved semantic promotion; preserve project write holds and brand gates.
- Keep the Claude quick-command body and Codex skill body identical; add targeted
  source-contract checks. Live behavior requires separate activation probes.

## [0.4.1] - 2026-10-13

### Fixed
- Encode ten agent descriptions and their examples as valid YAML string scalars,
  preserving model inheritance and existing tool permissions in Claude.
- Validate the restricted canonical metadata format offline, with regression
  cases for malformed examples, duplicate fields, and invalid scalar types.
- Verified native Claude plugin validation; no live model performance claim.

## [0.4.0] - 2026-10-13

### Changed
- Added one adaptive operating policy with quick/standard/sensitive routes,
  accountable producers, risk-selected independent review, and dependency gates.
- Canonical agents inherit the runtime model; overrides require availability and
  task capability checks. Tool permissions are unchanged.
- Entry skills, router, orchestration and auto commands reuse scoped context and
  skip menus for clear tasks. Migrated orchestration delegates to the canonical command.
- ContextPacket v1.1 records tenant/project, freshness, source/dependency revisions,
  authority and Brain status; refresh old packets before reuse.
- Independent approved copy/visual preparation may run concurrently. STP, naming
  dependencies, read-only QA, and human shipping/promotion authority are preserved.
- Removed direct database fallback from orchestration; missing Brain is reported
  as degraded. Outcome traces do not autonomously promote brand truth.

- Codex manifest exposes supported skills only; the main skill indexes all bundled
  command runbooks without claiming native command or agent registration.

### Validation
- Added deterministic offline risk/dependency fixtures and entry-policy contract
  checks. No live performance or model-quality improvement is claimed.

## [0.1.1] - 2026-07-16

### Added
- Added `.claude-plugin/plugin.json` manifest — Team Durham now loads in Claude Code (was Codex-only)
- Created `brand-loop` skill following loopy's feedback-cycle contract (observe/choose/act/verify/record/stop) using Durham agents: Aaker (strategy), Kotler (positioning), Glaser (visual), Ogilvy (copy), Munari (QA), Rubin (taste gate)
- Added `/brand-auto` command — bounded autonomous brand execution with specialist routing, Munari/Rubin verification gates, and Brain writeback
- HITL taste gate preserved: brand-auto does not ship brand without explicit approval
- Uses `group_id: "allura-team-durham"` on all Brain operations

### Changed
- Registered `brand-auto.md` in the new Claude manifest commands array (9 commands)

### Fixed
- Claude Desktop loading failure: Team Durham had no `.claude-plugin/` manifest, so it only loaded in Codex. Now loads in both runtimes.