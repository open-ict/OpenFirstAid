def audit_log(action: str, entity: str):
    return {"logged": True, "action": action, "entity": entity}
