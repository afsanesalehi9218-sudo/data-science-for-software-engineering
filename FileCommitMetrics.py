import os
from pydriller import Repository
from pydriller.domain.commit import ModificationType


def analyze_camel_files():
    url = "https://github.com"
    # Note: If running on Windows, first run: !git config --global core.longpaths true
    os.system('git config --global core.longpaths true')

    # Corrected tags for Apache Camel
    versions = ["camel-1.8.0", "camel-1.8.18", "camel-3.2.1", "camel-3.2.14"]

    # Define target changes: Added, Modified, and Deleted
    target_changes = {ModificationType.ADD, ModificationType.MODIFY, ModificationType.DELETE}

    print(f"--- File & Commit Metrics for {url} ---")

    for i in range(len(versions) - 1):
        tag_from, tag_to = versions[i], versions[i + 1]
        unique_files = set()
        total_modifications = 0
        commit_count = 0

        print(f"Range: {tag_from} to {tag_to}")

        try:
            for commit in Repository(url, from_tag=tag_from, to_tag=tag_to).traverse_commits():
                commit_count += 1
                # Filter for Added, Modified, and Deleted only
                valid_mods = [m for m in commit.modified_files if m.change_type in target_changes]

                total_modifications += len(valid_mods)
                for mod in valid_mods:
                    unique_files.add(mod.new_path or mod.old_path)

            if commit_count > 0:
                print(f"  Total Commits: {commit_count}")
                print(f"  Unique Files / Total Commits: {len(unique_files) / commit_count:.4f}")
                print(f"  Avg File Changes (A/M/D): {total_modifications / commit_count:.4f}")
            else:
                print("  No commits found in this range.")
        except Exception as e:
            print(f"  Error: {e}")
        print("-" * 40)


if __name__ == "__main__":
    analyze_camel_files()
