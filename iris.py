from sklearn.datasets import load_iris
import pandas as pd

iris = load_iris()
df = pd.DataFrame(iris.data, columns=[
    "sepal_length", "sepal_width", 
    "petal_length", "petal_width"
])
df["class"] = iris.target
df.to_csv("iris.csv", index=False)

print("iris.csv created successfully")