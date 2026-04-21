from amazoniax_common.migration.rules_crud import RulesCRUD

rc = RulesCRUD()

channel_ids = set([
    141351,
    157393,
    163836,
    163839,
    163834,
    163840,
    163838,
    167542,
    170664,
    177720
])

rule_path = "genre_rule.json"

with open(rule_path, "r") as f:
    import json
    rule = json.load(f)


for channel_id in channel_ids:
    channel_id = str(channel_id)
    cur_rules = rc.get_service_rules(channel_id, "PARSER") or []
    new_rules = cur_rules + [rule]
    res = rc.update_service_rules(channel_id, "PARSER", new_rules)
    print(res)
    

# current_rules = self.get_all_rules(source_id, component_type) or []
# updated_rules = current_rules + [rule]
# result = self.crud.update_service_rules(source_id, component_type, updated_rules)