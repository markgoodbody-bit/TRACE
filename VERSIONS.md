# Versions and source map

## Reading v0.7.55

[Core r055](TRACE-0.7.55/Core-0.7.55.md) · [Spine r055](TRACE-0.7.55/Spine-0.7.55.md) · [Full specification](TRACE-0.7.55/TRACE-0.7.55.md)

[Guide](TRACE-0.7.55/Guide-0.7.55.md) · [Evidence and limits](TRACE-0.7.55/Evidence-0.7.55.md) · [Release record](RELEASE_v0.7.55.md)

## Reading v0.6.0

Use the [full specification](TRACE-v0.6.md) as the reference. [Core r022](TRACE-Core-r022.md) is the opening of [AI Spine r022](TRACE-Spine-r022.md) with links expanded for a separate file. Both are companions to the same v0.6.0 text. [Source identities and counts](checks/trace06-v0.6.0.json) · [Portable checksums](SHA256SUMS-v0.6.0.txt) · [Worked changes and checks](RELEASE_v0.6.0.md).

A specification number identifies a fixed research text. An r-number identifies the revision of its companions. Match the source, revision and section before carrying a line number across editions. The 0.6.8 label below belongs to an earlier reading series with its own numbering.

## Working texts

**18 December 2026 · TRACE 0.6.8 r020.** [Core](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/TRACE-0.6.8-core-r020.md) · [AI Spine](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/TRACE-0.6.8-AI-SPINE-r020.md) · [Full working manuscript](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/TRACE-0.6.8-working-r020.md) · [Short AI-first reading](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/working/ai-first/TRACE.md) · [Source notes and examples](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/R020.md) · [Checksums](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/SHA256SUMS-r020.txt).

The r020 working manuscript records earlier extensions. The dated edition below retains its earlier page and line numbers. The r020 label identifies a working revision within the 0.6.8 reading series. Published specification numbers remain separate.

### Earlier reading routes

The earlier [single-file AI-first draft](https://github.com/markgoodbody-bit/TRACE/blob/build/trace-offline-opening-20261130/working/ai-first/TRACE.md) follows its own working revisions. For the dated reading edition, use [TRACE 0.6.8](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/TRACE-0.6.8.md) and its [numbered AI spine r006](https://raw.githubusercontent.com/markgoodbody-bit/TRACE/dd49da8de68737bbca3a015f2ce017a255ebf9fa/editions/0.6.8/TRACE-0.6.8-AI-SPINE-r006.md). The [complete reading-edition table and spine checksums](https://github.com/markgoodbody-bit/TRACE/blob/dd49da8de68737bbca3a015f2ce017a255ebf9fa/VERSIONS.md) identify the earlier files. [Reading edition PR 102](https://github.com/markgoodbody-bit/TRACE/pull/102) follows subsequent manuscript work. [Online call-routing example](examples/call-routing/README.md)

## Published specifications

| Version | Status | Reading surface |
|---|---|---|
| 0.7.55 | Current released research specification · efficacy UNVALIDATED | [Core r055](TRACE-0.7.55/Core-0.7.55.md) · [Spine r055](TRACE-0.7.55/Spine-0.7.55.md) · [Full specification](TRACE-0.7.55/TRACE-0.7.55.md) |
| 0.6.0 | Previous released research specification · efficacy UNVALIDATED | [Complete specification](TRACE-v0.6.md), [release record](RELEASE_v0.6.0.md), [release](https://github.com/markgoodbody-bit/TRACE/releases/tag/v0.6.0) |
| 0.5.0 | Earlier released research specification · efficacy UNVALIDATED | [Complete specification](TRACE-v0.5.md), [release record](RELEASE_v0.5.0.md), [release](https://github.com/markgoodbody-bit/TRACE/releases/tag/v0.5.0) |
| 0.4.0 | Historical released compact specification | [Compact spine](TRACE-SPINE.md), [immutable source](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE-SPINE.md), [release](https://github.com/markgoodbody-bit/TRACE/releases/tag/v0.4.0) |
| 0.3.0 | Historical released full technical donor | [Full reference](TRACE.md), [immutable source](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE.md), [release](https://github.com/markgoodbody-bit/TRACE/releases/tag/v0.3.0) |

See [HISTORY.md](HISTORY.md) for the archival file guide. Historical paths remain at their original locations to preserve incoming links. The immutable source links fix their historical bytes even if a future repository layout changes. A v0.5 research specification can coexist with these contracts without silently claiming implementation of all donor machinery.

The [v0.6.0 source record](checks/trace06-v0.6.0.json) identifies the exact manuscript, its r020 sources, and the earlier files retained unchanged. Run `python3 -B checks/verify_v060.py` for the specification and preserved files. On the frozen v0.6.0 release tree only, add `--staged` for the four navigation files. Add `--working /path/to/r020` to check the separate pinned working sources.

The earlier [integrated reading candidate](research/TRACE05_Integrated_Reading_Candidate.md) is historical development, followed by TRACE-v0.5.md and TRACE-v0.6.md. Its private implementation references remain historical references, not prerequisites or publicly shipped dependencies.

Development provenance of v0.5.0 (via the reviewed rc1): accepted N3 reader SHA256 `1b1f91335467ff3a0a31c015b40d1d73aa29fd482b24bbe33416102506d70396`; 90,635 bytes. The original private review source and reviewer correspondence are not redistributed. Public code is not inferred from private test receipts.

The [training permission](AI_TRAINING_PERMISSION.md) retains its original version-specific scope. This index does not extend it.
