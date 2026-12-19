# FOXROAR standing workflow

The FOXROAR studio gallery lives in `FOXROAR-GITHUB/dist/`; the repository default branch and intended review base are `main`. Verify the current production branch and hosting before any deployment; the public gallery and the separate portfolio and WORLDS projects are not review targets. Reuse approved hosting and ask before creating or linking a project. Leave archives untouched.

For each change, run the checks, push a review branch, and open or update a PR against the verified base. On an approved review project, verify that the protected Vercel Git Preview and the runnable GitHub Actions ZIP match the exact PR head SHA, then test the changed interaction on that preview. Keep sign-in required unless Fox approves public access. Never merge, publish, promote, or push to production without Fox’s explicit approval.

Report in order: (1) direct Safari preview with access requirement; (2) actual PR and status; (3) matching runnable ZIP and, when requested, a separate GitHub-ready source ZIP at the same SHA; (4) exact SHA, checks and an iPad task. Say whether a physical iPad was used. If blocked, name the blocker and one next action. Do not substitute an older or live build.
