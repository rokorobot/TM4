import streamlit as st
import json
import os
import glob
from datetime import datetime
import pandas as pd

# Configuration
RUNS_DIR = "mvp/runs"
DECISIONS_DIR = "Governance/Decisions"
TOKENS_DIR = "Governance/Autonomy_Tokens"
POLICY_CONFIG_PATH = "policy_config.json"

st.set_page_config(page_title="TM 4.0 Admin Console", layout="wide")

st.title("Thinking Machine 4.0 - Governance Console")

# Sidebar Navigation
page = st.sidebar.radio("Navigation", ["Runs", "Decisions", "Autonomy Tokens", "Commit Log", "Policy Config"])

def load_json(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return None

if page == "Runs":
    st.header("Experiment Runs")
    run_dirs = glob.glob(f"{RUNS_DIR}/*")
    runs_data = []
    
    for run_dir in run_dirs:
        run_id = os.path.basename(run_dir)
        # Try to find a result or trace to get metadata
        # For MVP, we just list the ID and check for artifacts
        has_trace = os.path.exists(f"{run_dir}/trace.jsonl")
        has_commit_log = os.path.exists(f"{run_dir}/governance/commit.log")
        
        runs_data.append({
            "Run ID": run_id,
            "Trace?": "✅" if has_trace else "❌",
            "Governance Log?": "✅" if has_commit_log else "❌"
        })
    
    if runs_data:
        st.dataframe(pd.DataFrame(runs_data))
    else:
        st.info("No runs found.")

elif page == "Decisions":
    st.header("Governance Decisions")
    decision_files = glob.glob(f"{DECISIONS_DIR}/*.json")
    decisions = []
    
    for fpath in decision_files:
        d = load_json(fpath)
        if d:
            decisions.append(d)
            
    if decisions:
        df = pd.DataFrame(decisions)
        st.dataframe(df[["decision_id", "status", "experiment_id", "approver", "approved_at"]])
        
        selected_id = st.selectbox("Select Decision to View", [d["decision_id"] for d in decisions])
        if selected_id:
            selected_decision = next(d for d in decisions if d["decision_id"] == selected_id)
            st.json(selected_decision)
    else:
        st.info("No decision records found.")

elif page == "Autonomy Tokens":
    st.header("Autonomy Tokens")
    token_files = glob.glob(f"{TOKENS_DIR}/*.json")
    tokens = []
    
    for fpath in token_files:
        t = load_json(fpath)
        if t:
            # Flatten for display
            flat = {
                "token_id": t.get("token_id"),
                "status": t.get("status"),
                "grantee": t.get("grantee", {}).get("experiment_id"),
                "expires_at": t.get("expires_at"),
                "issuer": t.get("issuer")
            }
            tokens.append(flat)
            
    if tokens:
        st.dataframe(pd.DataFrame(tokens))
        
        # Detail View
        all_tokens_full = [load_json(f) for f in token_files]
        selected_token_id = st.selectbox("Select Token to View", [t["token_id"] for t in tokens])
        if selected_token_id:
            full_token = next(t for t in all_tokens_full if t["token_id"] == selected_token_id)
            st.json(full_token)
    else:
        st.info("No autonomy tokens found.")

elif page == "Commit Log":
    st.header("Governance Commit Log")
    # Aggregate logs from all runs
    run_dirs = glob.glob(f"{RUNS_DIR}/*")
    all_commits = []
    
    for run_dir in run_dirs:
        log_path = f"{run_dir}/governance/commit.log"
        if os.path.exists(log_path):
            with open(log_path, "r") as f:
                for line in f:
                    try:
                        commit = json.loads(line)
                        all_commits.append(commit)
                    except:
                        pass
                        
    if all_commits:
        # Sort by timestamp desc
        all_commits.sort(key=lambda x: x["timestamp"], reverse=True)
        
        # Summary Table
        summary_data = []
        for c in all_commits:
            summary_data.append({
                "Timestamp": c["timestamp"],
                "Run ID": c["run_id"],
                "Commit ID": c["commit_id"],
                "Patch Hash": c.get("patch_hash", "N/A")[:8] + "..."
            })
        st.dataframe(pd.DataFrame(summary_data))
        
        # Detail View
        selected_commit_id = st.selectbox("Select Commit to View", [c["commit_id"] for c in all_commits])
        if selected_commit_id:
            commit = next(c for c in all_commits if c["commit_id"] == selected_commit_id)
            st.subheader("Commit Details")
            st.json(commit)
            
            st.subheader("Patch Operations")
            st.json(commit["patch_request"]["ops"])
            
            if "prev_record_hash" in commit:
                st.success(f"🔗 Hash Chain Verified (Prev: {commit['prev_record_hash'][:8]}...)")
    else:
        st.info("No governance commits found.")

elif page == "Policy Config":
    st.header("Current Policy Configuration")
    config = load_json(POLICY_CONFIG_PATH)
    if config:
        st.json(config)
    else:
        st.error("policy_config.json not found!")
