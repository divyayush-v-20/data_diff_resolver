from amazoniax_common.migration.rules_crud import RulesCRUD
from amazoniax_common.migration.mappings_crud import MappingsCRUD


channel_ids = [
    141351,
    141351,
    141351,
    141351,
    141351,
    157393,
    157393,
    157393,
    157393,
    157393,
    163836,
    163836,
    163836,
    163836,
    163836,
    163839,
    163839,
    163839,
    163839,
    163839,
    163834,
    163834,
    163834,
    163834,
    163834,
    163840,
    163840,
    163840,
    163840,
    163840,
    163838,
    163838,
    163838,
    163838,
    163838,
    167542,
    167542,
    167542,
    167542,
    167542,
    175260,
    175260,
    170664,
    170664,
    170664,
    170664,
    170664,
    170666,
    170666,
    170666,
    170666,
    170666,
    153524,
    177720,
    177720,
    177720,
    177720,
    177720,
    187321,
    187321,
    187321,
    187321,
    187321
]

channel_ids = set(channel_ids)

field_name = "genre"

output_dir = "service_rules"
import os
os.makedirs(output_dir, exist_ok=True)

rc = RulesCRUD()
mc = MappingsCRUD()

def filter_on_basis_of_field(config, field_name: str):
    updated_rules = []
    # if isinstance()
    for rule in rules:
        if rule['field'] == field_name:
            updated_rules.append(rule)
    return updated_rules

def write_to_file(filepath: str, json_content: dict):
    with open(filepath, "w") as f:
        import json
        json.dump(json_content, f, indent=4)

consolidated_rules = {}

for channel_id in channel_ids:
    print(f"Processing {channel_id}")
    filename = f"{output_dir}/{channel_id}_rules.json"
    service_mapping = mc.get_service_mapping(str(channel_id), "PARSER")
    rules = service_mapping.config['rules']
    mapping = service_mapping.config['mappings'].get(field_name, 'NO_MAPPING_FOUND')
    
    # print(type(rules))
    # print(type(mapping))
    
    # # print(service_mapping)
    # # print(rules)
    # print(mappings)
    
    rules = filter_on_basis_of_field(rules, field_name)    
    # print(mapping)
    consolidated_rules[channel_id] = {}
    consolidated_rules[channel_id]['field_mapping'] = mapping
    consolidated_rules[channel_id]['rules'] = rules
        

filename = f"{output_dir}/batch_2_{field_name}_rules.json"
write_to_file(filename, consolidated_rules)

