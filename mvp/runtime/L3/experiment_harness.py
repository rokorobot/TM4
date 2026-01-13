"""
Experiment Harness (L3).
Provides the governed mechanism for applying patches to the system configuration.
"""
import json
import os
import shutil
import hashlib
import re
from datetime import datetime
from typing import Dict, Any, List, Optional
import uuid

# Import the authoritative governance tool
from tools.governance.commit_patch import commit_patch

class ExperimentHarness:
    def __init__(self, run_id: str, config_path: str = "policy_config.json"):
        self.run_id = run_id
        self.config_path = config_path
        self.run_dir = f"mvp/runs/{run_id}"
        self.governance_dir = f"{self.run_dir}/governance"
        os.makedirs(self.governance_dir, exist_ok=True)

    def commit_patch(self, patch_request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Applies a governed patch to policy_config.json using the L4 governance tool.
        """
        # Delegate to the authoritative tool
        return commit_patch(self.run_id, patch_request)

    def rollback_commit(self, backup_path: str):
        """
        Restores a previous config from backup.
        """
        if not os.path.exists(backup_path):
            raise FileNotFoundError(f"Backup not found: {backup_path}")
        
        shutil.copy2(backup_path, self.config_path)
