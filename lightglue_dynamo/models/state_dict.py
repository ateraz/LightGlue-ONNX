def filter_state_dict(
    state_dict: dict, 
    remove_prefixes: list[str], 
    rename_mappings: dict[str, str]
) -> dict:
    """
    Filter and transform state dictionary keys.
    
    Args:
        state_dict: The state dictionary to process
        remove_prefixes: List of prefixes to remove (keys with these prefixes are removed)
        rename_mappings: Dictionary of prefix replacements {old_prefix: new_prefix}
        
    Returns:
        Processed state dictionary
    """
    # Remove keys with specified prefixes
    for prefix in remove_prefixes:
        for k in list(state_dict.keys()):
            if k.startswith(prefix):
                state_dict.pop(k)
    
    # Rename keys according to mappings
    for old_prefix, new_prefix in rename_mappings.items():
        for k in list(state_dict.keys()):
            if k.startswith(old_prefix):
                new_key = k.replace(old_prefix, new_prefix, 1)
                state_dict[new_key] = state_dict.pop(k)
    
    return state_dict