# Release updates

The workflow checks every project row in `README.md` every six hours. You can also
run **Update release versions** from the Actions tab. It finds the projects by
reading the repository link in each row, so a new row needs no extra setup.

For each repository with a published stable release, it:

- adds or updates the release link at the start of the State cell
- moves document links in that row from the old release tag to the new one

It ignores drafts, prereleases and tags without a GitHub release. Rows without a
repository link are skipped. It does not change descriptions, status words, the
"Updated" date or the product overview pages.

If a lookup fails, a linked repository is not public, or a document is missing from
the new release, that row stays as it was and the run fails with the reason. Other
rows still update.

Preview with `python3 scripts/update_releases.py --check`. Set `GITHUB_TOKEN` to
avoid the low limit for requests without a token.
