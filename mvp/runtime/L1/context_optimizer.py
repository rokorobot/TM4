import logging
from typing import List, Dict, Any
from ..types import Message

# Default Limit: 32k chars (~8k tokens)
MAX_CONTEXT_CHARS = 32000 

class ContextOptimizer:
    """
    L1 Infrastructure: Manages the context window.
    Ensures that the total size of messages sent to the LLM does not exceed limits.
    Strategy: Preserve System Prompt (Head) + Latest Messages (Tail).
    """
    
    @staticmethod
    def prune_messages(messages: List[Message], max_chars: int = MAX_CONTEXT_CHARS) -> List[Message]:
        if not messages:
            return []
            
        total_chars = sum(len(m.content) for m in messages)
        if total_chars <= max_chars:
            return messages
            
        # Strategy: Keep Index 0 (System), Trim Middle
        system_msg = messages[0]
        remaining_budget = max_chars - len(system_msg.content)
        
        pruned_history = []
        current_chars = 0
        
        # Walk backwards from the end
        for msg in reversed(messages[1:]):
            msg_len = len(msg.content)
            if current_chars + msg_len > remaining_budget:
                logging.warning(f"Context Limit Reached: Dropping message ({msg_len} chars)")
                break
            pruned_history.insert(0, msg)
            current_chars += msg_len
            
        # Reassemble: [System] + [...Recent History]
        return [system_msg] + pruned_history

    @staticmethod
    def estimate_tokens(text: str) -> int:
        # Rough heuristic for English text
        return len(text) // 4
