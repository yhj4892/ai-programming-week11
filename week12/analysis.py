"""Helpers for cleaning and summarizing the week 12 score datasets."""

import pandas as pd


def 정제(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of a score table and report each row count."""
    cleaned = df.copy()
    print("시작        ", len(cleaned))

    cleaned = cleaned.dropna(subset=["점수"])
    print("빈 칸 제거  ", len(cleaned))

    cleaned = cleaned.drop_duplicates()
    print("중복 제거   ", len(cleaned))

    cleaned["반"] = cleaned["반"].str.strip()
    cleaned["과목"] = cleaned["과목"].str.strip()
    cleaned = cleaned[cleaned["점수"].between(0, 100)]
    print("범위 밖 제거", len(cleaned))
    return cleaned


def 과목필터(df: pd.DataFrame, 과목: str = "수학") -> pd.DataFrame:
    """Return rows for one subject and print the number retained."""
    filtered = df[df["과목"] == 과목].copy()
    print(f"{과목} 행 수", len(filtered))
    return filtered


def 반별평균(df: pd.DataFrame) -> pd.Series:
    """Return each class's mean score, rounded to two decimal places."""
    return df.groupby("반")["점수"].mean().round(2)


def 과목반별평균(df: pd.DataFrame) -> pd.DataFrame:
    """Return mean score and student count for each subject/class pair."""
    return (
        df.groupby(["과목", "반"])["점수"]
        .agg(["mean", "count"])
        .assign(mean=lambda result: result["mean"].round(2))
    )


def 반별통계(df: pd.DataFrame) -> pd.DataFrame:
    """Return class count, mean, median, and maximum score."""
    return df.groupby("반")["점수"].agg(
        ["count", "mean", "median", "max"]
    ).round(2)
