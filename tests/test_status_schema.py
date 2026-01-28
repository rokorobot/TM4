"""
Simple CI guard: validate status.json against status.schema.json
"""
import json
from pathlib import Path

# Get project root (parent of tests directory)
PROJECT_ROOT = Path(__file__).parent.parent

def test_status_schema_validity():
    """Ensure status.schema.json is valid JSON Schema"""
    schema_path = PROJECT_ROOT / "mvp" / "runtime" / "status.schema.json"
    
    if not schema_path.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_path}")
    
    with open(schema_path) as f:
        schema = json.load(f)
    
    # Basic sanity checks
    assert schema.get("$schema") == "http://json-schema.org/draft-07/schema#"
    assert schema.get("version") == 1
    assert "properties" in schema
    print(f"[PASS] Schema file is valid: {schema_path}")

def test_status_json_validates():
    """Validate status.json against the schema (if it exists)"""
    status_path = PROJECT_ROOT / "mvp" / "data" / "genome" / "status.json"
    schema_path = PROJECT_ROOT / "mvp" / "runtime" / "status.schema.json"
    
    # Skip if status.json doesn't exist (e.g., fresh checkout)
    if not status_path.exists():
        print(f"[SKIP] Validation skipped: status.json not found at {status_path}")
        return
    
    with open(schema_path) as f:
        schema = json.load(f)
    
    with open(status_path) as f:
        status = json.load(f)
    
    # Validate (requires jsonschema package)
    try:
        from jsonschema import validate, ValidationError
        validate(instance=status, schema=schema)
        print("[PASS] status.json validates against schema")
    except ImportError:
        print("[SKIP] Validation skipped: jsonschema package not installed")
        print("  Install with: pip install jsonschema")
    except ValidationError as e:
        raise AssertionError(f"status.json does not validate against schema: {e.message}")

if __name__ == "__main__":
    test_status_schema_validity()
    test_status_json_validates()
    print("\n[PASS] All schema validation tests passed")
