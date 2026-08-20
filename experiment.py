
from pathlib import Path

Base_path = Path(__file__).resolve().parent
folder = Path(Base_path / "data" / "amazon")

header_row = 0

for file in folder.glob("*.csv"):

    print("Reading:", file)

    with open(file, "r", encoding='utf-8') as file:

        for _ in range(20):

            line = file.readline()

            if "date" in line and "time" in line and "settlement" in line and "type" in line and "order" in line and "sku" in line and "description" in line:

                print("Yes")

            else:

                print("No")
        
            
