

import pandas as pd
import numpy as np
from pathlib import Path 
from src.utilities.settlement_format import settlement_fields


class loader:

    def __init__(self, file_path: Path):
        self.file_path = file_path


    def load(self) -> pd.DataFrame:
            
        with open(self.file_path, "r", encoding="utf-8", errors="ignore") as file:

            for i in range(30):
                line = file.readline().lower()
                header_row = i
                if "date" in line and "order" in line and "sku" in line and "description" in line:
                    break   
    
        try: 
            df = pd.read_csv(self.file_path, skiprows= header_row, encoding="utf-8", encoding_errors="ignore")
        except:
            raise ValueError(f"Could not find header in {self.file_path}")

        return df
    