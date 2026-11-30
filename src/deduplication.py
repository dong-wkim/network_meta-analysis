def deduplication(df, columns):
    if isinstance(columns, str):
        columns = [columns]
    nulls_mask = df[columns].isnull().any(axis=1)

    df_nulls = df[nulls_mask]
    df_non_nulls = df[~nulls_mask]

    duplicates_mask = df_non_nulls.duplicated(
        subset=columns,
        keep=False,
    )

    df_duplicates = df_non_nulls[duplicates_mask]
    df_non_duplicates = df_non_nulls[~duplicates_mask]

    df_kept = df_duplicates.drop_duplicates(
        subset=columns,
        keep="first",
    )

    df_removed = df_duplicates.loc[
        ~df_duplicates.index.isin(df_kept.index)
    ]

    df_unique = df_non_nulls.drop_duplicates(subset=columns)

    df_deduplicated = pd.concat(
        [df_non_duplicates, df_kept, df_nulls],
        ignore_index=True,
    )

    return df_deduplicated
