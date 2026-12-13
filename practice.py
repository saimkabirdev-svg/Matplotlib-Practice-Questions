import matplotlib.pyplot as plt
import pandas as pd

x = [1,2,3]
y = [4,5,6]

#plt.plot(x,y)
#plt.grid()
#plt.show()

#We are going to discuss PyPlot API

#Univirate -- means 1 variable at a time

data = {
    "salary" : [25000,30000,25800,69000,58000,48000,47000,59000,58000,12000,15000,26000,25800,25900,35690,36000]
}

df = pd.DataFrame(data)

print(df.head())
print(df.shape)

#plt.plot(df["salary"], color = "red", marker = "s", linestyle = ":", linewidth = "2")
#plt.grid()
#plt.show()

#plt.hist(df["salary"], bins = 10, color = "green")
#plt.show() 

#Univariate -- Categorical Values

df["dept"] = ["HR","IT","Finance","Tech","Sales","Operations","Management","IT","Tech","HR","Finance","CMO","Sales","IT","HR","IT",]
print(df.head())

count = df["dept"].value_counts()
print(count)

#plt.pie(count, labels = count.index, autopct = "%1.1f" ,explode = [0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1])
#print(plt.show())

#plt.bar(count.index, count)
#print(plt.show())

# Bivariate

df["Age"] = ["20","25","24","24","26","25","20","19","18","36","27","36","31","32","35","29"]
print(df.head())

#plt.scatter(df["Age"], df["salary"], color = "orange")
#print(plt.show())

sort_age = df.sort_values("Age")

plt.plot(sort_age["Age"],df["salary"], color = "red")
plt.grid()
print(plt.show())