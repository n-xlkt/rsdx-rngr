<!--
The title must follow Conventional Commits: <type>(<scope>): <subject>
The squash merge uses it as the commit message. The pr-title job enforces it.

Do not delete a heading. The pr-body job fails when a required section is empty.
See CONTRIBUTING.md.
-->

## What changed

<!-- Required. One or two sentences, in the imperative. -->

## Why

<!-- Required. The problem this solves. Link an issue if one exists. -->

## Evidence

<!--
Required. Paste the command and its result. A claim without output is not
evidence. "Tests pass" is not evidence; the output is.
-->

```text
```

## Contract impact

<!--
Required. Pick one and delete the rest.

- No change to CONTRACT.md.
- Changes a "Not stable" item: <which>
- BREAKING: changes a "Stable" item: <which>. The title carries `!` and the body
  carries a BREAKING CHANGE footer.
-->

## Checklist

- [ ] The branch name is `<type>/<slug>`.
- [ ] Every check in CONTRIBUTING.md passes locally.
- [ ] A fact I documented appears in exactly one document.
- [ ] No new test asserts an individual hex value.
- [ ] `dist/` is regenerated if the rules changed.
- [ ] I did not edit `CHANGELOG.md` by hand.
