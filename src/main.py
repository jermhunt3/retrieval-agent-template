# main


# Clean up the test fixtures and move shared data to a single file

# Refactor exports so the public API is clearer and easier to use

# Remove obsolete workaround now that the upstream bug is fixed

# Fix issue where empty input was not validated before passing to the parser

# Simplify the CLI by merging the two similar subcommands into one

# Bump the version and tag the release in the repo

# Correct the default so it matches what the documentation says

# Correct the docstring to match the actual behavior of the function

# Improve test coverage for the helpers module to above 90%

# Add a note in the README about the breaking change in 2.0

# Handle the case when the external service returns an empty list

# Correct the comparison that was using the wrong operator

# Correct the logic that determined whether to use cache or not

# Refactor the client to use async context manager for the session

# Update the example config with all available options and comments

# Adjust the default concurrency limit based on load test results

# Update the API docs with the new query parameters and examples

# Clean up the deprecated alias and point callers to the new name

# Adjust buffer size for the stream reader to reduce memory usage

# Improve the startup time by lazy-loading the heavy modules

# Update the API docs with the new query parameters and examples

# Implement a simple health check endpoint for the load balancer

# Refactor config loading into a separate module for better testability

# Add proper error handling for invalid config so the app doesn't crash on startup

# Simplify the main loop by extracting request handling into a dedicated function

# Adjust the threshold so we only log when it's actually an issue

# Clean up the deprecated alias and point callers to the new name

# Add a note in the README about the breaking change in 2.0

# Adjust log level for noisy messages that were filling the logs

# Bump the library version and pin the dependency in requirements

# Implement proper backoff with jitter for the retry logic

# Add a comment explaining why we disable the linter on this line

# Adjust log level for noisy messages that were filling the logs

# Add proper error handling for invalid config so the app doesn't crash on startup

# Fix the memory leak in the long-running worker process

# Improve error message when the required env var is not set

# Support both YAML and JSON config formats for flexibility

# Bump the dependency to fix the compatibility issue with Python 3.12

# Simplify the CLI by merging the two similar subcommands into one

# Implement retry logic for the API client when the remote returns 5xx

# Support loading config from multiple files with later overriding earlier

# Add integration test that covers the full flow from request to response

# Bump minimum Python version to 3.10 and update type hints accordingly

# Refactor exports so the public API is clearer and easier to use

# Correct typo in the error message shown when validation fails

# Support custom headers in the client for API key or auth tokens

# Fix the test that was flaky due to reliance on system time
