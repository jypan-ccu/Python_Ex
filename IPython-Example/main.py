import pandas as pd
from IPython.display import display
from matplotlib import pyplot as plt
data = {'Name': ["John", "Anna", "Peter", "Linda"],
            'Location' : ["New York", "Paris", "Berlin", "London"],
            'Age' : [24, 13, 53, 33]
        }
data_pandas = pd.DataFrame(data)
#IPython.display allows "pretty printing" of dataframes # in the Jupyter notebook
display(data_pandas)
