# Set up Design Kit and review the project

By default, complete setup and verification once, then review the current project. Future session refreshes do not trigger reviews.

- **Review only** — jump to the review below. Skip installation and refresh. Leave project files untouched.
- **Install only** — stop after setup verification.

Work in the target project. Skip steps already satisfied. Preserve unrelated work. Leave changes uncommitted and unpublished unless requested.

## Inspect the project

Read existing project instructions and inspect Git status, ignore rules, build inputs and source export scripts. Locate any existing Design Kit installation. Preserve pinned submodules, tracked copies and custom layouts. If they conflict with automatic updates, report the conflict and finish compatible steps. Keep project decisions in the project's existing docs, outside the kit.

## Install and refresh

For a new installation, ignore `/kits/design-kit/` in the project’s root .gitignore. Keep the kit out of builds, published assets and source bundles. Adjust broad file collectors only where needed. Leave the startup instructions and refresh helper available for version control.

Create or update a project-local refresh helper using the project's available tools. It must work before the kit exists. Run it from the project root with these rules.

1. If the destination is missing, run `git clone --branch main --single-branch https://github.com/stevencasteel/design-kit.git kits/design-kit`.
2. Otherwise verify that the path is a separate checkout of that repository, on main, with a clean worktree. Stop the refresh if paths are symlinked, the checkout is unexpected or local work is present. Never delete, reset or stash local changes.
3. Skip the network check if the last successful refresh was less than 24 hours ago. Refresh when the timestamp is missing, invalid, in the future or at least 24 hours old.
4. Run `git -C kits/design-kit fetch origin main`. Only after a successful fetch and a successful `git -C kits/design-kit merge-base --is-ancestor HEAD FETCH_HEAD`, run `git -C kits/design-kit merge --ff-only FETCH_HEAD`. Report divergent or locally advanced history and preserve it.
5. Record the current UTC timestamp locally inside the kit’s Git metadata only after a successful clone or fast-forward check, including an already-current result. Never advance it on failure or a skipped check.
6. If offline, report that freshness is unconfirmed and use the last trusted copy. If none exists, report the kit unavailable and continue independent work.

## Share one set of instructions

Merge a short section into the root `AGENTS.md`. Include the actual command to run the helper and the following behavior.

- Before beginning each task, including in an existing chat, one agent runs the helper. It refreshes the kit only when due under the 24-hour rule. Keep the revision fixed during the task. Report refresh problems without interrupting independent work.
- For design reviews, read the project brief and overrides, then `kits/design-kit/START.md`. Project-specific direction takes precedence. A review ends with findings unless implementation was requested.

Create root `CLAUDE.md` and `GEMINI.md` with the following single line, or add it to existing files while retaining their content.

```text
@AGENTS.md
```

Check existing imports, symlinks and equivalent configuration first. Avoid duplicate loading and circular references. Keep platform-specific instructions in their own files.

## Verify and report

Run the helper twice and verify that the second run reuses the current kit without a network request. Confirm the installed revision, readable START.md, and that the parent project's Git status excludes the kit. Check the instruction paths and imports. Run relevant project checks and inspect the diff. Summarize changes and any checks that could not run. Do not claim a client loaded instructions unless you verified that client.

## Review the project

Follow [START.md](START.md) from the installed kit or [read it on GitHub](https://github.com/stevencasteel/design-kit/blob/main/START.md) if no local copy is available. Evaluate the project against the relevant disciplines. Report what works, what needs improvement and how to verify it. If the project is empty, say what is missing for a review. Stop at findings unless the user requested fixes.
