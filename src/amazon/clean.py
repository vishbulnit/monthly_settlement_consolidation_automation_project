
import pandas as pd
import numpy as np
from src.utilities.column_mapping import column_mapping
from src.utilities.settlement_format import settlement_fields, settlement_numeric_fields

class cleaner:

    def __init__(self, df: pd.DataFrame, add_field: list):
        
        self.df = df
        self.df["source_name"] = add_field[0]
        self.df["marketplace_name"] = add_field[1]

    def standard_field_name(self):

        self.df = self.df.rename(columns=column_mapping)
        return self.df

    def standard_format(self):

        output_dict = {}
        for field in settlement_fields:
            output_dict[field] = self.df.get(field, np.nan)

        self.df = pd.DataFrame(output_dict)
        return self.df


    def clean(self):

        def clean_dot(value):
            if isinstance(value, str):
                if "." in value and "," in value:
                    value = value.replace(",", "")
                    return value
            else:
                pass
            return value

        def clean_comma(value):
            if isinstance(value, str):
                if '.' not in value and "," in value: 
                    value = value.replace(',', '.')    
                    return value
            else:
                pass

            return value

        def clean_special_char(value): 
            if isinstance(value, str):        
                value = value.replace(" ", "")
                value = value.replace("*", "")
                value = value.replace('"', '')
                value = value.replace("'", "")
                return value
            else:
                pass

            return value

        try: 
            # clean numeric field
            for num_field  in settlement_numeric_fields:

                self.df[num_field] = self.df[num_field].apply(clean_dot)\
                                                        .apply(clean_comma)\
                                                        .apply(clean_special_char)\
                                                        .astype(float)\
                                                        .round(2)\
                                                        .fillna(0)
                
        except Exception as e:
            print(e)
            
        return self.df
            
