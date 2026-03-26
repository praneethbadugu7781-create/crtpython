import pandas as pd
data = { 
    "name": ["wasim","praneeth","nandini","praveen","abu"],
    "age":[21, 20 , 19, 18, 12],
    "city": ["hyd","mumbai","ahmedabad","vij","guntur"]
}
df = pd.DataFrame(data)
print(df.tail(2))