import json

good = '{"is_ade": true, "pairs": [{"drug": "aspirin", "effect": "rash"}]}'
broken = '{"is_ade": true, "pairs": [ '
missing = '{"pairs": []}'
tricky = '{"note": "is_ade was not decided", "pairs": []}'

def parse_llm_output(text):
    try:
        output = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"This json is not valid\nError:\n{e}")

    if 'is_ade' not in output:
        raise ValueError("Missing key: 'is_ade'")
    if 'pairs' not in output:
        raise ValueError("Missing key: 'pairs'")
    if not isinstance(output['is_ade'],bool):
        raise ValueError("'is_ade' must be a bool")
    if not isinstance(output['pairs'],list):
        raise ValueError("'pairs' must be list")
     
    return output

def print_output(text):
    try:
        print(parse_llm_output(text))
    except ValueError as e:
        print(e)

print_output(good)
print_output(broken)
print_output(missing)
print_output(tricky)
