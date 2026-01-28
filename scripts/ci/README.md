# OPS Freeze - Pre-commit Hook

To install this pre-commit hook:

```bash
# Copy to git hooks directory
cp scripts/ci/check_ops_frozen.py .git/hooks/pre-commit-ops-check.py

# Make executable (Unix/Mac)
chmod +x .git/hooks/pre-commit-ops-check.py

# Add to your pre-commit hook
# Edit .git/hooks/pre-commit and add:
python .git/hooks/pre-commit-ops-check.py || exit 1
```

Or use a pre-commit framework like `pre-commit`:

```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: ops-freeze-check
        name: OPS Freeze Gate
        entry: python scripts/ci/check_ops_frozen.py
        language: system
        pass_filenames: false
```

## What It Does

- Prevents committing changes to OPS files without unfreeze log entry
- Runs automatically before each commit
- Can be bypassed with `git commit --no-verify` (but CI will still catch it)

## CI Integration

For GitHub Actions, add to `.github/workflows/ci.yml`:

```yaml
jobs:
  ops-freeze-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Check OPS Freeze
        run: python scripts/ci/check_ops_frozen.py
```

For other CI systems, run:
```bash
python scripts/ci/check_ops_frozen.py
```
