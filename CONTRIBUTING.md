# Contributing to MsgFinder

Thanks for helping build MsgFinder. This project is local-first and privacy-first, so contributions should keep personal message data, model files, and secrets out of git.

## Getting Started

1. Create a virtual environment.
2. Install Python dependencies from `requirements.txt`.
3. Install frontend dependencies from `frontend/package.json` when working on the UI.
4. Copy `.env.example` to `.env` for local settings.

## First-Time GitHub Contributors

If you are new to GitHub, this is the basic flow:

1. Create a GitHub account.
2. Open the MsgFinder repository on GitHub.
3. Click **Fork** to make your own copy of the project.
4. Clone your fork to your computer:

```sh
git clone https://github.com/YOUR-USERNAME/msgfinder.git
cd msgfinder
```

5. Create a new branch for your change:

```sh
git checkout -b fix-short-description
```

6. Make your changes in the project files.
7. Check which files changed:

```sh
git status
```

8. Add and commit your changes:

```sh
git add .
git commit -m "Add short description of your change"
```

9. Push your branch to GitHub:

```sh
git push origin fix-short-description
```

10. Open your fork on GitHub and click **Compare & pull request**.
11. Fill out the pull request template and submit it.

Feel free to contact if you need any help!

### Good First Contributions

- Fix typos or unclear wording.
- Improve setup notes.
- Add small tests.
- Improve placeholder code without adding private data.
- Pick an issue labeled `good first issue`, if one is available.

### If You Get Stuck

- Open an issue using the general issue template.
- Explain what you tried and what happened.
- Include error messages if you saw any.

## Development Guidelines

- Keep changes focused and small.
- Do not commit private chat exports, Obsidian vault contents, local databases, trained models, or `.env` files.
- Add or update tests when behavior changes.
- Prefer local/offline tools and data paths.
- Keep placeholders honest: mark unfinished integrations clearly instead of pretending they are production-ready.

## Before Opening a Pull Request

- Run the relevant tests.
- Check that no private data or generated model artifacts are included.
- Update documentation when setup or behavior changes.
- Fill out the pull request checklist.

## Reporting Issues

Use the issue templates in `.github/ISSUE_TEMPLATE/` and include enough detail for someone else to reproduce or understand the request.
