def compute_yearly_features(data):
    features = []
    for row in data:
        features.append({
            "year": row["year"],
            "patents": row["patents"],
            "citations": row["citations"],
            "assignees": row["assignees"]
        })
    return features
