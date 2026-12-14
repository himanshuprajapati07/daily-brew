MODES = ("baseline", "optimized")


def ask(question, mode="optimized"):
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")
    # Imported here so the two modes stay in their own top-level files.
    if mode == "baseline":
        import baseline
        return baseline.answer(question)
    import optimized
    return optimized.answer(question)
