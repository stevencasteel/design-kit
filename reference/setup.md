# Using Design Kit in a project

Keep shared guidance in `kits/` and project decisions alongside the work. Adapt this example to existing project conventions. Design Kit works on its own.

```text
your-project/
├── AGENTS.md              Entry point and startup instructions
├── kits/
│   ├── design-kit/        Shared design guides and rules
│   └── agent-kit/         Optional, planned coordination kit
└── project/
    ├── direction.md       Audience, goals and creative direction
    ├── production.md      Milestones, responsibilities and constraints
    └── overrides.md       Project-specific exceptions and their rationale
```

Choose one update method per kit. Run setup commands from the project root. If the destination already exists, inspect it and preserve any local work before changing how it is managed.

## Latest at session start

For projects that want current guidance without update branches, add `/kits/design-kit/` to the project's `.gitignore`. Commit that ignore rule and the startup instructions with the project. Each workspace gets a separate local copy. Merge the following into the project's existing `AGENTS.md` or equivalent.

> At session start, have one agent refresh Design Kit before anyone reads it. If the folder is missing, run `git clone --branch main https://github.com/stevencasteel/design-kit.git kits/design-kit`. For an existing copy, confirm it is a separate checkout of that repository on main with a clean working tree and no local commits ahead of upstream. Then run `git -C kits/design-kit pull --ff-only origin main`. If offline, use the last available copy and note that freshness is unconfirmed. If the checkout is unexpected, diverged or locally edited, preserve it and flag the problem. Never reset it. If no copy is available, report that the kit is unavailable.
>
> For design reviews, read the project's own brief and applicable overrides, then `kits/design-kit/START.md`. Use the same revision throughout the review. Record `git -C kits/design-kit rev-parse HEAD` with findings when reproducibility matters.

This depends on the agent reading the startup instructions and having network access. A fresh project clone contains the instructions. The kit arrives when the agent performs the first refresh. To try it manually, run the same clone command once and the pull command on later visits.

## Pin a shared version and review updates

Choose this when every checkout should use the same revision. Leave the kit path out of the ignore rules. Add the [Git submodule](https://git-scm.com/docs/gitsubmodules) once and commit the resulting `.gitmodules` and kit pointer with the project.

```sh
git submodule add https://github.com/stevencasteel/design-kit.git kits/design-kit
```

For a fresh checkout, use `git clone --recurse-submodules <project-url>` in place of a normal clone. For an existing checkout, run the following after cloning or pulling changes to the kit pointer.

```sh
git submodule update --init -- kits/design-kit
```

To receive update PRs, copy [the Dependabot example](../examples/dependabot.yml) into the consuming project's `.github/dependabot.yml` on its default branch. If a configuration exists, merge the entry under `updates` or adjust the existing submodule schedule. This checks all root submodules on [weekdays](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference). Private kits may need [additional access](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-access-to-private-registries). After merging an update PR, pull the project and run the update command above. Pulling main inside a pinned kit would bypass the project's chosen revision.
