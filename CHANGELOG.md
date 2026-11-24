# Changelog


## 2026-02-05
- Refactor the data layer to separate read and write paths

## 2026-02-09
- Implement proper backoff with jitter for the retry logic

## 2026-02-13
- Handle the case when the config file exists but is not readable

## 2026-02-13
- Refactor the data layer to separate read and write paths

## 2026-02-17
- Handle connection reset by the peer without crashing the worker

## 2026-02-17
- Handle the case when the config file exists but is not readable

## 2026-02-17
- Fix the encoding issue when reading config files with non-ASCII

## 2026-03-05
- Implement basic rate limiting to avoid overwhelming the downstream service

## 2026-03-13
- Remove the experimental feature that didn't make it into the release

## 2026-03-17
- Implement proper cleanup of resources when the process receives SIGTERM

## 2026-03-17
- Fix the off-by-one error in the date range iterator

## 2026-03-17
- Support optional config file path via env var for easier deployment

## 2026-04-02
- Refactor utils to use a single source of truth for default values

## 2026-04-02
- Remove deprecated CLI flag and update docs to use the new option

## 2026-04-02
- Implement fallback to default value when config key is missing

## 2026-04-10
- Simplify the dependency injection so it's easier to mock in tests

## 2026-04-30
- Improve the default config so it works out of the box for dev

## 2026-04-30
- Handle the redirect response and follow it to get the final resource

## 2026-05-08
- Simplify the main loop by extracting request handling into a dedicated function

## 2026-05-12
- Improve the error recovery when the database connection is lost

## 2026-05-12
- Simplify error messages so they are actionable for the end user

## 2026-05-28
- Improve the error recovery when the database connection is lost

## 2026-06-17
- Adjust timeout and retry settings based on production observations

## 2026-06-25
- Clean up the TODO comments that were already addressed

## 2026-06-29
- Correct the formula used for calculating the backoff delay

## 2026-07-03
- Fix the memory leak in the long-running worker process

## 2026-07-07
- Adjust the pool size to match the actual concurrency we need

## 2026-07-31
- Fix bug where the parser would hang on malformed input

## 2026-08-04
- Refactor the helper to accept an optional callback for progress

## 2026-08-04
- Support custom headers in the client for API key or auth tokens

## 2026-08-04
- Implement proper cleanup of resources when the process receives SIGTERM

## 2026-08-12
- Implement basic rate limiting to avoid overwhelming the downstream service

## 2026-08-16
- Improve the CLI help text so it's clear how to use each option

## 2026-08-20
- Clean up the commented-out code that was left from debugging

## 2026-08-28
- Add validation for the config schema before applying settings

## 2026-09-09
- Remove the experimental feature that didn't make it into the release

## 2026-09-25
- Add a smoke test that runs in CI to catch obvious regressions

## 2026-09-29
- Simplify the dependency injection so it's easier to mock in tests

## 2026-10-11
- Remove hardcoded credentials and move to env-based configuration

## 2026-10-11
- Support both relative and absolute paths for the config file

## 2026-10-15
- Adjust the default concurrency limit based on load test results

## 2026-10-15
- Refactor the helper to accept an optional callback for progress

## 2026-10-19
- Update the API docs with the new query parameters and examples

## 2026-10-19
- Fix bug where the parser would hang on malformed input

## 2026-10-23
- Clean up unused imports and fix formatting to match the project style guide

## 2026-10-23
- Handle connection reset by the peer without crashing the worker

## 2026-10-27
- Handle edge case when the response body is empty but status is 200

## 2026-11-20
- Improve the startup time by lazy-loading the heavy modules

## 2026-11-20
- Simplify the auth flow by using a single token source

## 2026-11-24
- Simplify the dependency injection so it's easier to mock in tests
