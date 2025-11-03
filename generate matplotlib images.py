
import cv2
import numpy as np
import os
import shutil
import pandas as pd
import math

import matplotlib.pyplot as plt


from datetime import datetime

now1 = datetime.now()

# ===========================================================================================================


table1_path = '/Users/tonygrant/Downloads/Tony-selected/TH model/my_generated_test_hours_method1.xlsx'
table2_path = '/Users/tonygrant/Downloads/Tony-selected/TH model/my_generated_test_hours_method2.xlsx'


table3_path = '/Users/tonygrant/Downloads/Tony-selected/TH model/my_generated_test_hours_use_two_table_method1.xlsx'
table4_path = '/Users/tonygrant/Downloads/Tony-selected/TH model/my_generated_test_hours_use_two_table_method2.xlsx'


tbl1 = pd.read_excel(table1_path,index_col=0)
tbl2 = pd.read_excel(table2_path,index_col=0)
tbl3 = pd.read_excel(table3_path,index_col=0)
tbl4 = pd.read_excel(table4_path,index_col=0)


print('tbl1:\n',tbl1)
print('tbl2:\n',tbl2)





df_sorted1 = tbl1.sort_values(by=0)
df_sorted1['cdf'] = df_sorted1[0].rank(method='average',pct=True)
max_value1 = max(df_sorted1[0])
min_value1 = min(df_sorted1[0])



df_sorted2 = tbl2.sort_values(by=0)
df_sorted2['cdf'] = df_sorted2[0].rank(method='average',pct=True)
max_value2 = max(df_sorted2[0])
min_value2 = min(df_sorted2[0])



df_sorted3 = tbl3.sort_values(by=0)
df_sorted3['cdf'] = df_sorted3[0].rank(method='average',pct=True)
max_value3 = max(df_sorted3[0])
min_value3 = min(df_sorted3[0])



df_sorted4 = tbl4.sort_values(by=0)
df_sorted4['cdf'] = df_sorted4[0].rank(method='average',pct=True)
max_value4 = max(df_sorted4[0])
min_value4 = min(df_sorted4[0])






# plt.subplot(2,2,1)
# plt.plot(df_sorted1[0],df_sorted1['cdf'])
# plt.xlim(0,math.ceil(max_value1))
# plt.xticks(np.arange(min_value1,max_value1,40))
# plt.title('CDF test hours one table without 365 round')

# plt.subplot(2,2,2)
# plt.plot(df_sorted2[0],df_sorted2['cdf'])
# plt.xlim(0,math.ceil(max_value2))
# plt.xticks(np.arange(min_value2,max_value2,10))
# plt.title('CDF test hours one table with 365 round')


# plt.subplot(2,2,3)
# plt.plot(df_sorted3[0],df_sorted3['cdf'])
# plt.xlim(0,math.ceil(max_value3))
# plt.xticks(np.arange(min_value3,max_value3,20))
# plt.title('CDF test hours two tables without 365 round')


# plt.subplot(2,2,4)
# plt.plot(df_sorted4[0],df_sorted4['cdf'])
# plt.xlim(0,math.ceil(max_value4))
# plt.xticks(np.arange(min_value4,max_value4,10))
# plt.title('CDF test hours two tables with 365 round')


# plt.show()



max_xlim = np.max([math.ceil(max_value1),math.ceil(max_value2),math.ceil(max_value3),math.ceil(max_value4)])


print('max_xlim:\n',max_xlim)



plt.plot(df_sorted1[0],df_sorted1['cdf'],label = "one table without 365 round")
plt.plot(df_sorted2[0],df_sorted2['cdf'],label = "one table with 365 round")
plt.plot(df_sorted3[0],df_sorted3['cdf'],label = "two tables without 365 round")
plt.plot(df_sorted4[0],df_sorted4['cdf'],label = "two tables with 365 round")

plt.xlim(0,max_xlim)
plt.xticks(np.arange(0,max_xlim,15))

plt.legend()
plt.title('CDF test hours')


plt.show()



# ===========================================================================================================

now2 = datetime.now()

print('running interval:\n',now2-now1)


