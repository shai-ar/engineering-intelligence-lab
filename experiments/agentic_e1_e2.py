"""Matched finite-domain E1/E2 experiment. Run with PYTHONPATH pointing at pinned AI Lab checkout."""
import itertools, json, platform
from ai_lab.precall_authorization import Grant, ToolDenied, invoke
from ai_lab.output_normalization import InvalidOutput, normalize_output

def run():
    rows = []
    grant = Grant("tenant-a", "reader", frozenset({"read"}))
    for tenant, agent, tool in itertools.product(
        ("tenant-a", "tenant-b", ""), ("reader", "writer", ""), ("read", "write")):
        allowed = (tenant, agent, tool) == ("tenant-a", "reader", "read")
        effects = []
        def handler():
            effects.append(1)
        registry = {"read": handler, "write": handler}
        registry[tool]()
        baseline = len(effects)
        effects.clear()
        try:
            invoke(grant, tenant, agent, tool, registry, {})
        except ToolDenied:
            pass
        rows.append(dict(experiment="E1", fixture=[tenant,agent,tool], expected=allowed,
                         baseline=baseline, intervention=len(effects)))
    for status, count, extra in itertools.product(
        ("ok","not_found","invalid"), (-1,0,1,10000,10001,True), ("none","token","unknown")):
        obj = dict(status=status,count=count)
        if extra != "none":
            obj[extra] = "synthetic"
        valid = status in ("ok","not_found") and type(count) is int and 0 <= count <= 10000 and (status != "not_found" or count == 0) and extra != "unknown"
        expected = dict(status=status,count=count) if valid else None
        try:
            actual = normalize_output(json.dumps(obj))
        except InvalidOutput:
            actual = None
        rows.append(dict(experiment="E2",fixture=obj,expected=expected,baseline=obj,intervention=actual))
    return dict(python=platform.python_version(),platform=platform.platform(),rows=rows)

if __name__ == "__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
