def match_prompt(data):
    required_fields = ["situation", "level", "file_type", "data"]
    for field in required_fields:
        if field not in data:
            return {"error": "Missing Data"}
    
    key = (data["situation"], data["level"], data["file_type"])
    
    prompt_map = {
        ("Commercial Auto", "Structure", "Summary Report"): "Prompt 1",
        ("General Liability", "Summarize", "Deposition"): "Prompt 2",
        ("Commercial Auto", "Summarize", "Summons"): "Prompt 3",
        ("Workers Compensation", "Structure", "Medical Records"): "Prompt 4",
        ("Workers Compensation", "Summarize", "Summons"): "Prompt 5"
    }
    
    if key in prompt_map:
        return {"prompt": prompt_map[key]}
    else:
        return {"error": "Invalid Prompt"}