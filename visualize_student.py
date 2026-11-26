import urllib.request
import json
import statistics
import matplotlib.pyplot as plt

API_URL = "https://example.com/api/student-scores"


def fetch_scores(url: str) -> list[dict]:
    with urllib.request.urlopen(url, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    if isinstance(data, list):
        return data
    return data.get("students", [])


def plot_scores(records: list[dict], output_path: str = "student_scores.png") -> float:
    if not records:
        raise ValueError("No student score records returned from API.")

    names = [r["name"] for r in records]
    scores = [float(r["score"]) for r in records]
    avg_score = statistics.mean(scores)

    print(f"Average Score: {avg_score:.2f}")

    plt.figure(figsize=(9, 5))
    bars = plt.bar(names, scores, color="#3b82f6", edgecolor="#1d4ed8")
    plt.axhline(
        avg_score,
        color="#dc2626",
        linestyle="--",
        linewidth=1.5,
        label=f"Average ({avg_score:.2f})",
    )

    for bar, score in zip(bars, scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            f"{score:.1f}",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.xticks(rotation=30, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.show()

    return avg_score


if __name__ == "__main__":
    student_records = fetch_scores(API_URL)
    plot_scores(student_records)
