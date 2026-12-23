# Using Design Kit in a project

Keep shared guidance in `kits/` and project decisions alongside the work. Adapt this example to existing project conventions. Design Kit works on its own. The [combined installer](https://github.com/stevencasteel/agent-kit/blob/main/INSTALL.md) sets up both kits with one refresh helper.

```text
your-project/
├── AGENTS.md              Entry point and startup instructions
├── kits/
│   ├── design-kit/        Shared design guides and rules
│   └── agent-kit/         Optional agent coordination guides
└── project/
    ├── direction.md       Audience, goals and creative direction
    ├── production.md      Milestones, responsibilities and constraints
    └── overrides.md       Project-specific exceptions and their rationale
```

Choose one update method per kit. Run setup commands from the project root. If the destination already exists, inspect it and preserve any local work before changing how it is managed.

## Check for updates every 24 hours

Follow [INSTALL.md](../INSTALL.md) for a local copy without update branches. Before starting each task, even in an ongoing chat, one agent runs the project’s refresh helper. Each checkout shares one timestamp across sessions. A successful check skips further network requests for 24 hours. Offline attempts leave the last successful timestamp intact.

Commit the ignore rule, helper and instructions with the project. A fresh checkout downloads the kit the first time an agent runs the helper. This depends on the agent following the instructions.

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
