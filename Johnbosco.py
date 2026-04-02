#!/usr/bin/env python
# coding: utf-8

# In[7]:


pip install numpy


# In[8]:


import numpy as np
import pandas as pd


# In[9]:


np.random.seed(101)
data_set = np.random.randint(0,101,(4,3))


# In[10]:


data_set


# In[11]:


index_set = ['Aba', 'Umuahia', 'Adamawa', 'Yola']
column_set =['Jan', 'Feb', 'March']


# In[12]:


pd_series = pd.DataFrame(data=data_set,index= index_set, columns= column_set)


# In[13]:


pd_series


# In[14]:


pd


# In[15]:


pd_series.info()


# In[16]:


pwd


# In[17]:


ls


# In[18]:


file_read =pd.read_csv("tips.csv")


# In[19]:


file_read


# In[20]:


file_read.columns


# In[21]:


file_read.index


# In[22]:


file_read.describe()


# In[23]:


file_read.head(2)


# In[24]:


file_read.tail(1).transpose()


# In[25]:


file_read[['total_bill']]


# In[26]:


file_read


# In[27]:


file_read= file_read.set_index('Payment ID')


# In[28]:


file_read


# In[29]:


file_read.iloc[0]


# In[30]:


file_read.loc['Sun2959']


# In[31]:


# to pick collumns


# In[32]:


file_read [['total_bill']]


# In[33]:


file_read.head(0)


# In[34]:


file_read['total price']= file_read['size']*file_read['price_per_person']


# In[35]:


file_read.head(0)


# In[36]:


file_read.head(5)


# In[37]:


file_read['total_bill'] > 30


# In[38]:


file_read[(file_read['total_bill'] > 45) | (file_read['smoker']== 'No')]


# 

# In[42]:


str(123456789) [-10:]


# In[64]:


def tip_good(tip):
    if tip > 1.5:
        return "good tip"
    else:
      return "bad tip"




# In[65]:


import numpy as np
file_read['Tip_ Comment'] = np.vectorize(tip_good)(file_read['tip'])
file_read.head()


# In[ ]:




