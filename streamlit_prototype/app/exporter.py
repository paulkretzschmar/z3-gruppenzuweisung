import pandas as pd
from io import BytesIO

def to_excel_bytes(dataframe):
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        dataframe.to_excel(writer, index=False, sheet_name="Zuteilung")
    return output.getvalue()
