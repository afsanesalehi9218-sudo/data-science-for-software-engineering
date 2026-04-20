import os
from pydriller import Repository


def analyze_camel_dmm():
    url = "https://github.com"
    os.system('git config --global core.longpaths true')

    versions = ["camel-1.8.0", "camel-1.8.18", "camel-3.2.1", "camel-3.2.14"]

    print(f"--- DMM Metrics for {url} ---")

    for i in range(len(versions) - 1):
        tag_from, tag_to = versions[i], versions[i + 1]
        total_dmm_sum = 0.0
        analyzed_commits = 0

        print(f"Range: {tag_from} to {tag_to}")

        try:
            for commit in Repository(url, from_tag=tag_from, to_tag=tag_to).traverse_commits():
                # DMM properties: unit size, complexity, and interfacing
                metrics = [commit.dmm_unit_size, commit.dmm_unit_complexity, commit.dmm_unit_interfacing]
                valid_metrics = [m for m in metrics if m is not None]

                if valid_metrics:
                    # A commit's overall DMM score is the average of its valid properties
                    commit_avg = sum(valid_metrics) / len(valid_metrics)
                    total_dmm_sum += commit_avg
                    analyzed_commits += 1

            if analyzed_commits > 0:
                print(f"  Commits with DMM data: {analyzed_commits}")
                print(f"  Average DMM Score: {total_dmm_sum / analyzed_commits:.4f}")
            else:
                print("  No valid DMM data (e.g., non-source code changes) in this range.")
        except Exception as e:
            print(f"  Error: {e}")
        print("-" * 40)


if __name__ == "__main__":
    analyze_camel_dmm()
