---
name: pipeline-check
description: Run before committing changes to app code, tests, Docker or CI files.
---

1. Run lint and pytest. Stop if anything fails.
2. Build the Docker image and run the smoke tests against it.
3. Check that no secrets or keys are in the diff.
4. Report what passed, what failed, and the likely cause.
Never skip or weaken a test to make the build pass.
