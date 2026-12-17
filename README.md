# PR scan example

This repository contains Python and HTML examples and a FortiCNAPP Code
Security workflow for pull requests.

## Prerequisites

- A FortiCNAPP account with Code Security enabled and an API access key.
- GitHub Actions enabled for the repository and permission to add repository
  secrets. The GitHub-hosted Ubuntu runner provides Docker, which the scan
  requires.

## Configure the scan

1. In FortiCNAPP, create an API access key and download its credentials.
2. In GitHub, open **Settings > Secrets and variables > Actions > Secrets**.
   Add these repository secrets using the values from the credentials:
   - `LW_ACCOUNT`: the FortiCNAPP account name or domain.
   - `LW_API_KEY`: the API key.
   - `LW_API_SECRET`: the API secret.
   - `LW_SUBACCOUNT`: the subaccount name, if using a subaccount.
3. Ensure repository Actions settings allow the workflow to create and update
   pull request comments. GitHub supplies `GITHUB_TOKEN` automatically; do not
   create or commit it yourself.

## Run and review a pull request scan

1. Push the workflow to the branch used for your pull request and open a PR
   against the intended base branch, such as `main`.
2. GitHub runs `Lacework Code Security (PR)`. Parallel jobs scan the PR merge
   result (`new`) and its base parent (`old`). A subsequent job compares the
   analyses and posts results on the PR.
3. Review the workflow run under **Actions** and its comment on the PR. A
   failed analysis prevents the results job from running; check the job logs
   and credentials if this happens.
4. Merge the workflow into the base branch so subsequent PRs can use it.

This workflow reports findings; it does not itself configure branch protection
or guarantee that findings block a merge. Configure required checks in a
GitHub branch protection rule or ruleset if merge gating is needed, and verify
the action's check behavior against your policy.

GitHub normally withholds repository secrets and write permissions from PRs
opened from forks, so those scans and comments may not work. Do not switch to
`pull_request_target` while checking out and scanning untrusted PR code: that
can expose credentials.

This workflow runs on pull requests only; it does not configure push or
scheduled scans.

## References

- [FortiCNAPP GitHub integration instructions](https://docs.fortinet.com/document/forticnapp/latest/administration-guide/825096/github#running-github-actions-on-pull-requests)
- [FortiCNAPP Code Security for GitHub Actions](https://github.com/lacework/code-security-action)
