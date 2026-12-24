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
