def calculate_pipeline_health(artifacts, log_file=None):

    required_artifacts = [".bin", ".map", ".log"]

    total_required = len(required_artifacts)

    detected_count = 0

    for artifact in artifacts:
        if any(artifact.endswith(ext) for ext in required_artifacts):
            detected_count += 1

    coverage_score = (detected_count / total_required) * 100 if total_required else 0

    error_penalty = 0

    if log_file:
        try:
            with open(log_file) as file:
                content = file.read()

                if "ERROR" in content:
                    error_penalty += 5

                if "WARNING" in content:
                    error_penalty += 2

        except FileNotFoundError:
            print("Log file not found")

    health_score = max(0, coverage_score - error_penalty)

    print("\nPipeline Reliability Report")
    print("----------------------------")
    print(f"Artifact Coverage Score : {coverage_score:.2f}%")
    print(f"Risk Penalty            : {error_penalty}%")
    print(f"Pipeline Health Score   : {health_score:.2f}%")

    return health_score