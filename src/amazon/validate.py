
from pathlib import Path
from src.amazon.load import loader
from src.amazon.clean import cleaner
import pandas as pd
from src.amazon.result import merge_and_save_result


base_path = Path(__file__).resolve().parent.parent.parent
folder = Path(base_path / "data" / "amazon")
validation_path = Path(base_path / "output_validation" / "validation_raw_summary.csv")


for file_path in folder.glob("*.csv"):

    add_field = [Path(file_path).name, "amazon"]

    # loaded raw data
    data_loader = loader(file_path)
    raw_df = data_loader.load()

    # cleaned data
    data_cleaner = cleaner(raw_df, add_field)
    standard_field_name_df = data_cleaner.standard_field_name()
    cleaned_df = data_cleaner.clean()

    # consolidated cleanded data
    processed_df_list.append(cleaned_df)

result = merge_and_save_result(processed_df_list)
result.update_result_and_validation_summary()

