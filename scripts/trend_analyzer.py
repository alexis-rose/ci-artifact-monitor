import os

def analyze_trend(build_logs_folder):

    trend_data = []

    log_files = sorted(os.listdir(build_logs_folder))

    for log_file in log_files:

        if not log_file.endswith(".log"):
            continue

        error_count = 0

        path = os.path.join(build_logs_folder, log_file)

        try:
            with open(path) as file:
                content = file.read()

                error_count = content.count("ERROR")

        except FileNotFoundError:
            continue

        trend_data.append((log_file, error_count))

    print("\nPipeline Trend Report")
    print("---------------------")

    previous = None

    for build, errors in trend_data:
        print(f"{build} → Errors: {errors}")

        if previous is not None:
            if errors < previous:
                print("Trend: Improving")

        previous = errors

    return trend_data