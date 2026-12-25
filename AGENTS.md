# Jainism: agent instructions

This repo is a submodule of [WebServices](https://github.com/ShreyasVora/WebServices), checked out at `WebServices/Jainism/`. The shared development rules (git workflow, deployment, coding standards, the container setup) are in WebServices' `GEMINI.md`: `../GEMINI.md` in a WebServices checkout, or `gh api repos/ShreyasVora/WebServices/contents/GEMINI.md -H 'Accept: application/vnd.github.raw'` from a standalone clone. Read it before working here; §4 is the git workflow. This file only repeats the parts of it that are about this repo.

## Git workflow

- **Never commit to `main` directly.** Branch off an up-to-date `origin/main`, commit, push the branch and open a PR (`gh pr create`). The owner reviews and merges; agents never merge.
- PRs here merge with **merge commits only** (squash and rebase are switched off), so a PR branch's commit SHAs are still valid after the merge.
- **Merging here does not deploy.** After a merge, `.github/workflows/notify-webservices.yml` has WebServices open (or update) a `Bump Jainism to <sha>` PR; merging that one deploys. So for a change in this repo only, this PR is all you open. If WebServices must change in the same release, use the linked flow instead: also open a WebServices PR that points `Jainism` at this PR's branch tip, with `Depends on ShreyasVora/Jainism#<this PR's number>` in its description, and say in this PR which WebServices PR goes with it. This PR merges first, then the WebServices one; no bump PR opens in between. Details: WebServices `GEMINI.md` §4.
