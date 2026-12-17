def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    deps = {p: {d for d in ds if d in packages} for p, ds in packages.items()}
    order = []
    while deps:
        ready = sorted(p for p, d in deps.items() if not d)
        if not ready:
            return []
        order += ready
        for p in ready:
            del deps[p]
        for d in deps.values():
            d.difference_update(ready)
    return order

# print(package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []}))  # Expected: ["driver", "database", "app"]
# print(package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}))  # Expected: ["A", "B", "C"]
# print(package_dependency_resolver({}))  # Expected: []
# print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))  # Expected: []
# print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))  # Expected: ["api", "web", "backend", "frontend"]