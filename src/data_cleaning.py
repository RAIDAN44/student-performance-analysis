import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df


def clean_data(df):

    # remove duplicates
    df = df.drop_duplicates()

    # check missing values
    df = df.dropna()

    # standardize text columns
    text_columns = ['gender','nationality','parent_education','lunch','test_preparation_course']

    for col in text_columns:
        df[col] = df[col].str.strip().str.lower()

    return df


if __name__ == "__main__":

    df = load_data("data/StudentsPerformance.csv")

    df_clean = clean_data(df)

    df_clean.to_csv("data/clean_students.csv", index=False)

    print("Data cleaned successfully")