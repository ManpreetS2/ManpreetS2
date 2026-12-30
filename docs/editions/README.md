# Profile editions

This profile has two separately preserved creative editions.

| Edition | Status | Where it is kept |
| --- | --- | --- |
| Midnight Arcade | Final, archived | Branch `archive/midnight-arcade`, tag `midnight-arcade-final` |
| Engineering Exhibition | In progress | Branch `redesign/engineering-exhibition` |

Midnight Arcade is commit `4176ae3ffee72a198e84ff4fc88c98156bd73b5b`, whose file tree is `22ea542034b39b976b1c0fe941696d36e2236557`.

## Rules

- Never push to `archive/midnight-arcade`, and never move or delete `midnight-arcade-final`.
- Redesign work happens only on `redesign/engineering-exhibition`.
- The redesign is merged only with the owner's explicit approval. Once it is merged, tag the resulting `main` commit `engineering-exhibition-final` so that edition is preserved the same way.

## Restore Midnight Arcade

This adds one new commit on top of `main`. It rewrites no history and needs no force-push. Start in a clone with no uncommitted changes.

```bash
git fetch origin main archive/midnight-arcade
git switch -c restore/midnight-arcade origin/main
git restore --source=4176ae3ffee72a198e84ff4fc88c98156bd73b5b --staged --worktree :/
git commit -m "Restore the Midnight Arcade profile"
git diff --exit-code 4176ae3ffee72a198e84ff4fc88c98156bd73b5b HEAD
git push -u origin restore/midnight-arcade
```

The `git diff` must print nothing: every file then matches the archived edition, and files that only the redesign had are gone. Open a pull request from `restore/midnight-arcade` into `main` and merge it.

These notes leave `main` too, because the restore is exact. They stay on the redesign branch, and the tag's message carries the same steps (`git show midnight-arcade-final`).

## Bring Engineering Exhibition back afterwards

Use the same steps with the `engineering-exhibition-final` tag as the source and a new branch name. Merging the old redesign branch again would not work, because Git already counts it as merged.

## How this was tested

On 2026-12-30 the restore was rehearsed in throwaway copies of this repository. A stand-in redesign edited, moved, deleted and added files, then was merged into `main`, once as a merge commit and once squashed. Each time, the steps above produced the exact archived file tree, the previous `main` stayed in the history, and the same method brought the redesign back.
