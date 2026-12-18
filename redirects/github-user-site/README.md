# TreyModels.github.io

The site at treymodels.github.io. Its only job: send old Atlas addresses to their new home.

Atlas Worlds was published at `treymodels.github.io/atlas-of-education/` until the repository was renamed `atlas-worlds` in December 2026. GitHub forwards old repository links but not old website links. Any address this site does not have is answered by `404.html`, which sends `/atlas-of-education/<rest>` to `/atlas-worlds/<rest>`, keeping the query and hash. Everything else goes to the Atlas Worlds home page.

Do not add an `atlas-of-education` folder or repository: a repository with that name would stop GitHub forwarding the old repository links.

Source and test: `redirects/github-user-site/` and `scripts/check-redirects.mjs` in TreyModels/atlas-worlds.
