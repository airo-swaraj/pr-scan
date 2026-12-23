# PR scan example

This repository contains Python and HTML examples and a FortiCNAPP Code
Security workflow for pull requests.

## Intentionally vulnerable scan fixtures

`scan-fixtures/` contains test data for the PR scanner. It is intentionally
insecure: **do not install its dependencies or deploy its Terraform**.

- `scan-fixtures/requirements.txt` pins vulnerable Python packages for SCA.
- `scan-fixtures/terraform/` exposes SSH, RDP, MySQL, and PostgreSQL to the
  internet, configures public S3 access, and defines an unencrypted EBS volume
  and a publicly accessible, unencrypted database for IaC scanning.

Open a pull request containing these fixtures against a base branch without
them to test new-finding reports. Actual findings depend on the enabled scan
types, scanner rules, and vulnerability database.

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
3. Open the PR conversation to review the FortiCNAPP comment when new findings
   are reported. In **Actions**, open the workflow run and its **Review
   summary** for job status and a link to the PR. Download `results-new` and
   `results-old` from the run's **Artifacts** section for the available raw
   SCA and IaC reports. IaC output may be absent if the scanner skips it.
   Developers and reviewers need access to the repository and Actions run.
4. The reviewer can approve or request changes after inspecting the reports.
   A successful workflow does not mean no findings were detected. A missing
   comment is not proof of a clean scan. If analysis or comparison fails, check
   the job logs and credentials before approving.
5. Merge the workflow into the base branch so subsequent PRs can use it.

The workflow checks that the action reports analysis and comparison completion,
but findings alone do not fail it. It does not configure branch protection or
approve/reject PRs. An administrator can configure a GitHub branch protection
rule or ruleset to require the **Run analysis** and **Display results** checks
and pull request reviews before merging. Verify the available check names and
your policy with a test PR; administrators may be able to bypass these rules
depending on repository settings.

GitHub normally withholds repository secrets and write permissions from PRs
opened from forks, so those scans and comments may not work. Do not switch to
`pull_request_target` while checking out and scanning untrusted PR code: that
can expose credentials.

This workflow runs on pull requests only; it does not configure push or
scheduled scans.

## References

- [FortiCNAPP GitHub integration instructions](https://docs.fortinet.com/document/forticnapp/latest/administration-guide/825096/github#running-github-actions-on-pull-requests)
- [FortiCNAPP Code Security for GitHub Actions](https://github.com/lacework/code-security-action)
