# Windows File Locking & Atomic Writes

Severity: MUST

## Problem Statement

On Windows, `os.replace()` can fail with `PermissionError` (WinError 5) even when the target file is not explicitly locked by the application. This occurs because:

1. **Windows Defender / Antivirus**: Real-time scanning briefly locks files during content inspection
2. **File System Caching**: Windows may delay releasing file handles even after `close()`
3. **Indexing Services**: Background indexers can hold transient read locks

This is **not a bug** — it's a platform-specific operational constraint.

## Impact on Governance

When `status.json` writes fail:
- Dashboard displays stale state → operator decisions based on wrong information
- Control state (`PAUSED`, `HALTED`) not reflected → autonomy safety breaks
- Audit trail gaps → compliance/debugging issues

**Therefore**: Atomic write reliability is a governance-correctness requirement, not just an infrastructure detail.

## Solution: Retry Wrapper

### Implementation

Located in [`checkpoint_runner.py`](file:///c:/Projects/Thinking%20Machine%204.0/ThinkingMachine-4.0-main/Governance/checkpoint_runner.py):

```python
def atomic_replace_with_retry(tmp_path: str, final_path: str, retries: int = 15, delay_s: float = 0.05):
    """Atomically replace final_path with tmp_path, with retry logic for Windows file locking."""
    last_err = None
    for i in range(retries):
        try:
            os.replace(tmp_path, final_path)  # atomic when it succeeds
            return
        except PermissionError as e:
            last_err = e
            time.sleep(delay_s * (i + 1))  # linear backoff: 50ms → 750ms
    raise last_err
```

### Rationale

- **15 retries**: Covers typical AV scan duration (< 1 second total)
- **Linear backoff**: Simple, predictable, sufficient for transient locks
- **PermissionError only**: Other exceptions (disk full, etc.) fail fast
- **Atomic guarantee preserved**: `os.replace()` is still atomic when it succeeds

### Usage

Replace all instances of:
```python
os.replace(temp_file, final_file)
```

With:
```python
atomic_replace_with_retry(temp_file, final_file)
```

## Verification

### Test for Transient Locks
```powershell
# Run runner + dashboard concurrently
python Governance/checkpoint_runner.py &
python server/dashboard.py &

# Monitor for PermissionError in logs
# Should see: zero failures with retry wrapper
```

### Identify Lock Holder (Diagnostic)
```powershell
# Download Sysinternals Handle
handle.exe status.json

# Common culprits:
# - MsMpEng.exe (Windows Defender)
# - SearchIndexer.exe (Windows Search)
# - python.exe (if dashboard holds file open - bug!)
```

## Alternative Mitigations

### Option 1: Defender Exclusion (Pragmatic)
```
Windows Security → Virus & threat protection → Exclusions
Add folder: <repo>\mvp\data\genome
```

**Trade-off**: Reduces security scanning, but eliminates 99% of lock contention.

### Option 2: Increase Retry Count
If locks persist > 750ms, increase `retries` parameter:
```python
atomic_replace_with_retry(temp_file, final_file, retries=30)  # ~1.5s max
```

## Dashboard File Handling

The dashboard **must never** hold `status.json` open. Verified pattern in [`dashboard.py`](file:///c:/Projects/Thinking%20Machine%204.0/ThinkingMachine-4.0-main/server/dashboard.py):

```python
def _read_status():
    with open(STATUS_FILE, "r") as f:
        return json.load(f)  # ✅ Opens, reads, closes immediately
```

**Anti-patterns to avoid**:
- ❌ Global file handles
- ❌ Streaming/tailing status.json
- ❌ File watchers with persistent locks

## Platform Differences

| Platform | Behavior | Notes |
|----------|----------|-------|
| **Windows** | `os.replace()` can fail with `PermissionError` | Retry required |
| **Linux** | `os.replace()` is atomic, rarely fails | Retry harmless |
| **macOS** | Similar to Linux, but `fsync()` may not flush to disk | Use `fcntl.F_FULLFSYNC` if critical |

## Operational Invariants

1. **Atomic writes may transiently fail on Windows** → Always use retry wrapper
2. **Dashboard must never hold file handles open** → Use context managers
3. **Audit logging failures are non-fatal** → Wrap in `try/except`, don't fail command
4. **Status writes are idempotent** → Safe to retry without side effects

## Incident Memory

### 2026-01-28: Initial Discovery
- **Symptom**: Intermittent `PermissionError` during `checkpoint_runner.py` execution
- **Root Cause**: Windows Defender real-time scanning
- **Fix**: Added `atomic_replace_with_retry()` wrapper
- **Result**: Zero failures in subsequent testing

## References

- [Python os.replace() docs](https://docs.python.org/3/library/os.html#os.replace)
- [Windows file locking behavior](https://learn.microsoft.com/en-us/windows/win32/fileio/file-access-rights-constants)
- [Sysinternals Handle utility](https://learn.microsoft.com/en-us/sysinternals/downloads/handle)
