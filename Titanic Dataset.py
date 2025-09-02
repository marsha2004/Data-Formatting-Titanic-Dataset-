#!/usr/bin/env python
# coding: utf-8

# In[10]:


#Load the dataset and display the first five rows.
import pandas as pd
dataset=pd.read_csv(r"C:\Users\HASAN ENTERPRISES\Desktop\Coding\Titanic-Dataset.csv.csv")
dataset.head(5)


# In[11]:


#Check the number of rows and columns in the dataset.
num_of_rxc=dataset.shape
print(num_of_rxc)


# In[12]:


#Get the data types of each column.
types=dataset.dtypes
print(types)


# In[21]:


#Select only passengers who are males and above 30 years old.
filtered=dataset[(dataset['Age']>30) & (dataset['Sex']=='male')]
filtered.head()


# In[20]:


#Check for missing values and count them.
dataset.isna().sum()


# In[34]:


#Drop the "cabin" column (since it has many missing values).
dataset.drop('Cabin', axis=1, inplace=True)
dataset.head()


# In[40]:


#Fill missing values in the "age" column with the median age.
median_age=dataset['Age'].median()
dataset['Age'].fillna(median_age)
dataset.head()


# In[44]:


#Replace missing values in "embark_town" with the most frequent value.
frequent_value=dataset['Embarked'].mode()[0]
dataset['Embarked'].fillna(frequent_value)
dataset['Embarked'].isna()


# In[25]:


#Display only "name", "age", and "fare" columns for passengers who survived.
# Display only "Name", "Age", and "Fare" columns for passengers who survived
survived = dataset[dataset['Survived'] == 1][['Name', 'Age', 'Fare']]
survived.head()


# In[30]:


#Find all passengers who paid a fare greater than 100.
greaterfare=dataset[dataset['Fare']>100]
greaterfare.head()


# In[32]:


#Find the average fare paid by each class.
dataset.groupby('Pclass')['Fare'].mean()


# In[36]:


#Count the number of passengers based on their embarkation town.
dataset.groupby('Embarked')['PassengerId'].count()


# In[37]:


#Find the maximum age of passengers in each gender category.
dataset.groupby('Sex')['Age'].max()


# In[41]:


#Sort the dataset based on "age" in descending order.
sorted_dataset = dataset.sort_values(by='Age', ascending=False)
sorted_dataset.head()


# In[46]:


#Sort based on "fare" first (descending) and then by "age" (ascending).
sortedset= dataset.sort_values(by=['Fare','Age'], ascending=[False,True])
sortedset.head()


# In[50]:


#Plot a bar chart showing the number of survivors by gender.

import pandas as pd
import matplotlib.pyplot as plt

survivors = dataset.groupby(['Sex', 'Survived']).size().unstack()

survivors.plot(kind='bar', stacked=True, figsize=(6, 4), color=['red', 'green'])
plt.title('Number of Survivors by Gender')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.xticks(rotation=0)  
plt.show()


# In[51]:


#Create a histogram of the age distribution.

import pandas as pd
import matplotlib.pyplot as plt

dataset['Age'].plot(kind='hist', bins=30, color='blue', edgecolor='black', alpha=0.7, figsize=(6, 4))
plt.title('Age Distribution of Passengers')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()


# In[55]:


#Generate a box plot to see the distribution of fare by passenger class
import pandas as pd
import matplotlib.pyplot as plt

dataset.boxplot(column='Fare', by='Pclass', figsize=(8, 6))
plt.title('Fare Distribution by Passenger Class')
plt.xlabel('Passenger Class')
plt.ylabel('Fare')
plt.show()


# In[ ]:




