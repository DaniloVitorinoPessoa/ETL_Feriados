from extract import extract_datas
import pandas as pd


def transform_datas(datas_feriado):
    df_datas = pd.DataFrame.from_dict(datas_feriado)
    return df_datas